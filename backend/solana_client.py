import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()


class MockSolanaClient:
    '''
    Hackathon scaffold.

    Replace these methods with real Anchor / Solana RPC calls later.
    For demo speed, this mock keeps an in-memory state so frontend and backend are fully testable
    without spending extra SOL on every click.

    This is exactly what you asked for: testable on unreal money and without burning SOL repeatedly.
    '''

    def __init__(self):
        self.program_id = os.getenv("PROGRAM_ID", "")
        self.vault_pubkey = os.getenv("VAULT_PUBKEY", "MOCK_VAULT")
        self.policy_pubkey = os.getenv("POLICY_PUBKEY", "MOCK_POLICY")

        self._vault = {
            "authority": "MOCK_AUTHORITY",
            "current_mode": 1,
            "paused": False,
            "last_switch_ts": int(datetime.utcnow().timestamp()) - 999,
            "target_sol_pct": 50,
            "target_usdc_pct": 50,
            "pending_rebalance": False,
        }

        self._policy = {
            "authority": "MOCK_AUTHORITY",
            "min_confidence": 70,
            "cooldown_secs": 60,
        }

        self._history = []

    def get_vault(self) -> dict:
        return dict(self._vault)

    def get_policy(self) -> dict:
        return dict(self._policy)

    def get_history(self) -> list:
        return list(self._history)

    def record_decision(self, old_mode: int, new_mode: int, confidence: int, risk_score: int, verdict: str) -> str:
        tx = f"mock_record_{len(self._history)+1}"
        self._history.append(
            {
                "tx": tx,
                "old_mode": old_mode,
                "new_mode": new_mode,
                "confidence": confidence,
                "risk_score": risk_score,
                "verdict": verdict,
                "timestamp": int(datetime.utcnow().timestamp()),
            }
        )
        return tx

    def switch_mode(self, new_mode: int) -> str:
        tx = f"mock_switch_{len(self._history)}"
        self._vault["current_mode"] = new_mode
        self._vault["last_switch_ts"] = int(datetime.utcnow().timestamp())
        self._vault["pending_rebalance"] = True

        if new_mode == 0:
            self._vault["target_sol_pct"] = 70
            self._vault["target_usdc_pct"] = 30
        elif new_mode == 1:
            self._vault["target_sol_pct"] = 50
            self._vault["target_usdc_pct"] = 50
        else:
            self._vault["target_sol_pct"] = 30
            self._vault["target_usdc_pct"] = 70

        return tx

    def set_pause(self, paused: bool) -> str:
        self._vault["paused"] = paused
        return f"mock_pause_{int(paused)}"
