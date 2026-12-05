
from src.violation_detector import Violation


SEVERITY_WEIGHTS = {
    "critical": 50,
    "high": 30,
    "medium": 15,
    "low": 5,
}


def calculate_risk(violations: list[Violation]) -> dict:
    """Calculate a capped risk score and risk level."""

    score = sum(
        SEVERITY_WEIGHTS.get(item.severity, 0)
        for item in violations
    )

    score = min(score, 100)

    if score >= 70:
        level = "CRITICAL"
    elif score >= 40:
        level = "HIGH"
    elif score >= 15:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "risk_score": score,
        "risk_level": level,
        "violation_count": len(violations),
    }
