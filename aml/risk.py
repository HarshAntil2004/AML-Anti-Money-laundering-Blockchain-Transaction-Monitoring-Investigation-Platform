from typing import Dict, List
from statistics import mean


def compute_wallet_risk(
    tx_count: int,
    total_volume: float,
    counterparties: int,
    flagged_blocks: int,
    max_aml_score: float,
):
    score = 0

    score += min(tx_count / 50, 1) * 2
    score += min(total_volume / 100_000, 1) * 3
    score += min(counterparties / 20, 1) * 2
    score += flagged_blocks * 3
    score += max_aml_score * 10

    if score > 15:
        tier = "HIGH"
    elif score > 8:
        tier = "MEDIUM"
    else:
        tier = "LOW"

    return {
        "score": round(score, 2),
        "tier": tier,
    }

