from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from engine import evaluate_engine
from policy import evaluate_policy
from scenarios import load_scenario
from solana_client import MockSolanaClient

app = FastAPI(title="Aegis Protocol Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

solana = MockSolanaClient()


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/state")
def state():
    return {
        "vault": solana.get_vault(),
        "policy": solana.get_policy(),
        "history": solana.get_history(),
    }


@app.get("/scenario/{name}")
def scenario(name: str):
    return load_scenario(name)


@app.post("/evaluate")
async def evaluate(req: Request):
    body = await req.json()
    signals = body["signals"]

    decision = evaluate_engine(signals)
    vault = solana.get_vault()
    policy = solana.get_policy()
    verdict = evaluate_policy(vault, policy, decision["proposed_mode"], decision["confidence"])

    return {
        "signals": signals,
        "decision": decision,
        "policy": verdict,
        "vault": vault,
    }


@app.post("/execute")
async def execute(req: Request):
    body = await req.json()
    signals = body["signals"]

    decision = evaluate_engine(signals)
    vault_before = solana.get_vault()
    policy = solana.get_policy()
    verdict = evaluate_policy(vault_before, policy, decision["proposed_mode"], decision["confidence"])

    tx_record = solana.record_decision(
        old_mode=vault_before["current_mode"],
        new_mode=decision["proposed_mode"],
        confidence=decision["confidence"],
        risk_score=int(round(decision["risk_score"])),
        verdict=verdict["verdict"],
    )

    tx_switch = None
    note = "Decision recorded only."

    if verdict["verdict"] == "ALLOW":
        tx_switch = solana.switch_mode(decision["proposed_mode"])
        note = "Decision recorded and mode switched."
    elif verdict["verdict"] == "SUGGEST_ONLY":
        note = "Suggestion generated, but no on-chain switch due to policy."
    else:
        note = "Blocked by policy. State unchanged."

    vault_after = solana.get_vault()

    return {
        "signals": signals,
        "decision": decision,
        "policy": verdict,
        "tx_record_decision": tx_record,
        "tx_switch_mode": tx_switch,
        "vault_before": vault_before,
        "vault_after": vault_after,
        "note": note,
    }


@app.post("/pause/{value}")
def pause(value: bool):
    tx = solana.set_pause(value)
    return {"paused": value, "tx": tx, "vault": solana.get_vault()}