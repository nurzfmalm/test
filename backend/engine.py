MODE_NAMES = {
    0: "Growth",
    1: "Neutral",
    2: "Defensive",
}


def compute_risk_score(signals: dict) -> float:
    score = (
        0.35 * signals["volatility"]
        + 0.30 * signals["drawdown"]
        + 0.20 * signals["liquidity_stress"]
        + 0.15 * signals["trend_fragility"]
    )
    return round(score, 2)


def choose_mode(risk_score: float) -> int:
    if risk_score < 35:
        return 0
    if risk_score < 65:
        return 1
    return 2


def compute_confidence(signals: dict, risk_score: float, proposed_mode: int) -> int:
    center = {0: 20, 1: 50, 2: 80}[proposed_mode]
    distance = abs(risk_score - center)
    confidence = max(55, min(95, int(95 - distance)))

    if max(
        signals["volatility"],
        signals["drawdown"],
        signals["liquidity_stress"],
        signals["trend_fragility"],
    ) > 85:
        confidence = min(98, confidence + 3)

    return confidence


def explain(signals: dict, risk_score: float, proposed_mode: int) -> str:
    mode_name = MODE_NAMES[proposed_mode]
    strongest = max(
        [
            ("volatility", signals["volatility"]),
            ("drawdown", signals["drawdown"]),
            ("liquidity_stress", signals["liquidity_stress"]),
            ("trend_fragility", signals["trend_fragility"]),
        ],
        key=lambda x: x[1],
    )
    return f"Risk score {risk_score}. Proposed mode: {mode_name}. Strongest signal: {strongest[0]} = {strongest[1]}."


def evaluate_engine(signals: dict) -> dict:
    risk_score = compute_risk_score(signals)
    proposed_mode = choose_mode(risk_score)
    confidence = compute_confidence(signals, risk_score, proposed_mode)

    return {
        "risk_score": risk_score,
        "proposed_mode": proposed_mode,
        "proposed_mode_name": MODE_NAMES[proposed_mode],
        "confidence": confidence,
        "explanation": explain(signals, risk_score, proposed_mode),
    }