from fastapi import FastAPI

from src.ingestion import Conversation
from src.violation_detector import detect_violations
from src.risk_scoring import calculate_risk
from src.audit_logger import log_audit_event


app = FastAPI(
    title="Voice Agent Safety Auditor",
    description="A framework for auditing voice-agent conversations.",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/analyze")
def analyze_conversation(conversation: Conversation):

    violations = detect_violations(conversation)
    risk = calculate_risk(violations)

    violation_results = [
        {
            "rule_id": item.rule_id,
            "category": item.category,
            "severity": item.severity,
            "description": item.description,
            "turn_index": item.turn_index,
        }
        for item in violations
    ]

    result = {
        "call_id": conversation.call_id,
        **risk,
        "violations": violation_results,
    }

    log_audit_event(result)

    return result