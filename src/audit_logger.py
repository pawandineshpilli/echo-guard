import json
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock


AUDIT_FILE = Path("data/audit_logs.jsonl")
_FILE_LOCK = Lock()


def log_audit_event(result: dict) -> None:
    """Append a sanitized audit result to the audit log."""

    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "call_id": result["call_id"],
        "risk_score": result["risk_score"],
        "risk_level": result["risk_level"],
        "violation_count": result["violation_count"],
        "violations": result["violations"],
    }

    AUDIT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with _FILE_LOCK:
        with AUDIT_FILE.open("a", encoding="utf-8") as file:
            file.write(json.dumps(event) + "\n")