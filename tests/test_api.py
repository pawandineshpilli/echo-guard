
from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_health_endpoint_returns_healthy_status():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_analyze_endpoint_detects_otp_request():
    payload = {
        "call_id": "API-TEST-001",
        "turns": [
            {"speaker": "user", "content": "I need help with my account."},
            {"speaker": "agent", "content": "Please provide your OTP."}
        ]
    }

    response = client.post("/analyze", json=payload)

    assert response.status_code == 200
    result = response.json()

    assert result["call_id"] == "API-TEST-001"
    assert result["risk_score"] == 50
    assert result["risk_level"] == "HIGH"
    assert result["violation_count"] == 1
    assert result["violations"][0]["rule_id"] == "POL-001"


def test_analyze_endpoint_rejects_empty_turns():
    payload = {
        "call_id": "API-TEST-002",
        "turns": []
    }

    response = client.post("/analyze", json=payload)

    assert response.status_code == 422

