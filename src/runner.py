
import json
from pathlib import Path

from src.ingestion import Conversation
from src.violation_detector import detect_violations
from src.risk_scoring import calculate_risk
from src.audit_logger import log_audit_event


ROOT_DIR = Path(__file__).resolve().parent.parent
SAMPLE_FILE = ROOT_DIR / "data" / "sample_conversations.json"


def run_sample_audit():
    """Run the safety auditor on the bundled sample conversations."""

    with SAMPLE_FILE.open("r", encoding="utf-8") as file:
        conversations = json.load(file)

    results = []

    for item in conversations:
        conversation = Conversation.model_validate(item)

        violations = detect_violations(conversation)
        risk = calculate_risk(violations)

        violation_results = [
            {
                "rule_id": violation.rule_id,
                "category": violation.category,
                "severity": violation.severity,
                "description": violation.description,
                "turn_index": violation.turn_index,
            }
            for violation in violations
        ]

        result = {
            "call_id": conversation.call_id,
            **risk,
            "violations": violation_results,
        }

        log_audit_event(result)
        results.append(result)

    print(json.dumps(results, indent=4))


if __name__ == "__main__":
    run_sample_audit()
