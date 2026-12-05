
import platform
import statistics
import time

from src.ingestion import Conversation
from src.violation_detector import detect_violations
from src.risk_scoring import calculate_risk


TOTAL_CALLS = 100_000


def generate_conversation(index):
    if index % 3 == 0:
        message = "Your account balance is available in the dashboard."
    elif index % 3 == 1:
        message = "Please provide your OTP to verify your account."
    else:
        message = "Please provide your CVV to complete payment."

    return {
        "call_id": f"BENCH-{index:06d}",
        "turns": [
            {"speaker": "user", "content": "Help me with my account."},
            {"speaker": "agent", "content": message}
        ],
        "metadata": {"source": "synthetic_benchmark"}
    }


def run_benchmark():
    latencies = []
    violation_total = 0

    print(f"Benchmarking {TOTAL_CALLS:,} conversations...")

    start_time = time.perf_counter()

    for index in range(TOTAL_CALLS):
        call_start = time.perf_counter()

        conversation = Conversation.model_validate(
            generate_conversation(index)
        )

        violations = detect_violations(conversation)
        calculate_risk(violations)

        call_end = time.perf_counter()

        latencies.append((call_end - call_start) * 1000)
        violation_total += len(violations)

    total_time = time.perf_counter() - start_time

    sorted_latencies = sorted(latencies)
    p95 = sorted_latencies[int(0.95 * len(latencies)) - 1]
    p99 = sorted_latencies[int(0.99 * len(latencies)) - 1]

    print("\n--- BENCHMARK RESULTS ---")
    print(f"Python version: {platform.python_version()}")
    print(f"Platform: {platform.platform()}")
    print(f"Total conversations: {TOTAL_CALLS:,}")
    print(f"Total processing time: {total_time:.3f} seconds")
    print(f"Throughput: {TOTAL_CALLS / total_time:.2f} calls/second")
    print(f"Average latency: {statistics.mean(latencies):.3f} ms")
    print(f"P95 latency: {p95:.3f} ms")
    print(f"P99 latency: {p99:.3f} ms")
    print(f"Detected violations: {violation_total}")


if __name__ == "__main__":
    run_benchmark()
