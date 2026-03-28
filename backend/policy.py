from datetime import datetime


def evaluate_policy(vault: dict, policy: dict, proposed_mode: int, confidence: int) -> dict:
    reasons = []

    if vault.get("paused", False):
        reasons.append("Vault is paused.")
        return {"verdict": "BLOCK", "reasons": reasons}

    min_confidence = int(policy.get("min_confidence", 70))
    if confidence < min_confidence:
        reasons.append(f"Confidence {confidence} below threshold {min_confidence}.")
        return {"verdict": "SUGGEST_ONLY", "reasons": reasons}

    last_switch_ts = int(vault.get("last_switch_ts", 0))
    cooldown_secs = int(policy.get("cooldown_secs", 60))
    now_ts = int(datetime.utcnow().timestamp())
    elapsed = now_ts - last_switch_ts

    if elapsed < cooldown_secs:
        reasons.append(f"Cooldown active. {cooldown_secs - elapsed}s remaining.")
        return {"verdict": "BLOCK", "reasons": reasons}

    current_mode = int(vault.get("current_mode", 1))
    if current_mode == proposed_mode:
        reasons.append("Mode already matches proposed mode.")
        return {"verdict": "SUGGEST_ONLY", "reasons": reasons}

    reasons.append("Policy checks passed.")
    return {"verdict": "ALLOW", "reasons": reasons}