# Yubi Engineering Campus Challenge Submission

## Candidate Details

* Candidate Name: Pawan Dinesh Pilli
* Institution: VIT-AP University
* College Roll Number: 23BCE20156
* Selected Problem: Problem Statement 4 – AI Voice Agent Safety \& Invariant Verification
* GitHub Repository: https://github.com/pawandineshpilli/echo-guard
* Target Commit SHA: Final frozen SHA provided separately with the submission.

## 1\. Problem Definition

The project addresses the challenge of auditing autonomous voice-agent conversations for safety and policy violations at scale. It focuses on identifying unsafe agent requests involving sensitive credentials and payment information.

## 2\. Approach and Use Case

The system accepts structured conversation transcripts, validates their schema, scans agent messages against policy rules, calculates a severity-based risk score, and records audit events.

The current use case is auditing banking and payment-support conversations. The implementation uses Python, Pydantic, regular expressions, and FastAPI.

Trade-off: The rule-based detector is lightweight, deterministic, and explainable. However, regular expressions and the limited negation heuristic do not provide full semantic understanding. Context-dependent requests, quoted text, and indirect attempts may result in false positives or false negatives.

## 3\. Architecture and Technical Approach

The application follows a modular pipeline:

1. Ingestion: Pydantic validates conversation structure and input limits.
2. Policy Engine: Defines policy identifiers, categories, severity levels, and matching patterns.
3. Violation Detector: Scans agent messages and identifies potential violations.
4. Risk Scoring: Assigns severity weights and calculates a capped score.
5. Audit Logger: Stores sanitized audit results in JSONL format.
6. API: FastAPI exposes health-check and conversation-analysis endpoints.

A sample runner demonstrates the complete workflow without requiring an external service.

## 4\. Invariants and Edge Conditions

* Only agent messages are scanned for agent policy violations.
* User messages must not independently trigger agent violations.
* Safe conversations must produce zero violations and a LOW risk score.
* Risk scores must never exceed 100.
* Every detected violation must retain its call identifier and turn index.
* Empty or malformed conversation inputs are rejected through schema validation.
* Safe OTP warnings should not be flagged by the implemented negation heuristic.

## 5\. Empirical Benchmarks

Environment: Python 3.12.4, Windows 11.



Synthetic benchmark results:

\- Conversations processed: 100,000

\- Total processing time: 1.897 seconds

\- Throughput: 52,704.69 conversations/second

\- Average latency: 0.019 ms

\- P95 latency: 0.031 ms

\- P99 latency: 0.053 ms

\- Detected violations: 66,666

Automated tests: 21 passed, 0 failed (0.69 seconds).



The benchmark measures in-process validation, policy detection, and risk scoring on synthetic conversations. It excludes HTTP overhead, audit-file writes, speech recognition, and concurrent distributed traffic. These are local measurements, not a production capacity guarantee.

# 6\. Scalability Limits and Trade-offs

The current implementation is suitable as a lightweight prototype. At 10x workload, likely bottlenecks include synchronous processing, regex scanning, and local file-based audit storage.

An average of 100,000 calls per day represents approximately 1.16 calls per second. Actual production sizing must account for peak traffic, concurrent requests, transcript length, and end-to-end processing overhead.

Potential improvements include asynchronous ingestion, centralized persistent storage, distributed workers, configurable policy management, and concurrent load testing.

The current file lock only coordinates threads within one process; it does not provide distributed multi-process coordination.

## 7\. UI

The current project provides a REST API with interactive API documentation through FastAPI Swagger UI. No separate frontend interface is implemented.

## 8\. AI Assistance Audit Log

* AI tool used: ChatGPT (GPT-6).
* Assistance: Project planning, code generation, debugging guidance, test design, documentation, and benchmark development.
* Flawed assumption/logic: An initial policy-detection implementation flagged a safe warning containing the phrase "Never share your OTP" as a violation.
* Diagnosis and correction: The original pattern matched the sensitive-action phrase without considering preceding negation. A limited negation heuristic was added, and a regression test was introduced to verify the safe warning case.
* Human verification: The candidate executed the application, reviewed terminal outputs, and ran the automated test suite.

