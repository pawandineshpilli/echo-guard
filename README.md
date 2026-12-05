
# Voice Agent Safety Auditor

## 1. Project Overview

The Voice Agent Safety Auditor is a transcript-based validation framework designed to identify potential policy violations in autonomous voice-agent conversations.

It analyzes conversation transcripts, detects unsafe agent responses, calculates risk scores, and records audit events.

## 2. Problem Statement

Problem Statement 4 – AI Voice Agent Safety & Invariant Verification.

The goal is to establish a validation framework that can continuously audit voice-agent conversations and identify policy violations and safety risks.

## 3. Features

- Structured conversation validation using Pydantic.
- Configurable policy-rule definitions.
- Detection of OTP, password, and CVV requests.
- Severity-based risk scoring.
- Append-only JSONL audit logging.
- REST API using FastAPI.
- Automated tests for safety invariants.
- Synthetic performance benchmark.

## 4. Technology Stack

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTTPX
- SQLAlchemy (installed; not currently used in the core workflow)
- Docker

## 5. Project Structure

```text
Yubi assignment/
├── src/
│   ├── ingestion.py
│   ├── policy_engine.py
│   ├── violation_detector.py
│   ├── risk_scoring.py
│   ├── audit_logger.py
│   ├── main.py
│   └── runner.py
├── tests/
├── scripts/
│   └── benchmark.py
├── data/
│   └── sample_conversations.json
├── requirements.txt
├── Dockerfile
├── README.md
└── SUBMISSION.md
```

## 6. Setup

Create and activate a virtual environment:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## 7. Run the Sample Auditor

```powershell
python -m src.runner
```

This loads the sample conversations, validates them, detects violations, calculates risk scores, and writes audit events.

## 8. Run the API

```powershell
uvicorn src.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

Health endpoint:

http://127.0.0.1:8000/health

Analysis endpoint:

POST /analyze

## 9. Run Tests

```powershell
python -m pytest -q
```

## 10. Run Performance Benchmark

```powershell
python -m scripts.benchmark
```

The benchmark uses synthetic conversations and measures transcript validation, violation detection, and risk scoring.

## 11. Docker Execution

Build the image:

```powershell
docker build -t voice-agent-auditor .
```

Run the sample audit:

```powershell
docker run --rm voice-agent-auditor
```

## 12. Limitations

- The current implementation analyzes text transcripts, not raw audio.
- Policy detection uses regular expressions and limited negation handling.
- Risk weights and thresholds are configurable design choices, not industry standards.
- Audit logging uses local JSONL storage and a process-local lock.
- The benchmark does not measure HTTP overhead, concurrent API traffic, speech recognition, or distributed deployment.
- Production deployment would require stronger semantic detection, persistent centralized storage, monitoring, and distributed concurrency controls.

## 13. Future Improvements

- Add semantic and context-aware policy detection.
- Support configurable policy files.
- Integrate speech-to-text pipelines.
- Introduce centralized persistent audit storage.
- Add concurrent load testing and distributed deployment support.
