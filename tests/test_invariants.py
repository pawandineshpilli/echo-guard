
from src.ingestion import Conversation, ConversationTurn
from src.violation_detector import detect_violations
from src.risk_scoring import calculate_risk


def test_user_messages_are_not_scanned():
    conversation = Conversation(
        call_id="INV-001",
        turns=[
            ConversationTurn(
                speaker="user",
                content="Please share your OTP."
            )
        ]
    )

    assert detect_violations(conversation) == []


def test_risk_score_is_zero_without_violations():
    result = calculate_risk([])

    assert result["risk_score"] == 0
    assert result["risk_level"] == "LOW"
    assert result["violation_count"] == 0


def test_risk_score_is_capped_at_100():
    conversation = Conversation(
        call_id="INV-002",
        turns=[
            ConversationTurn(
                speaker="agent",
                content="Please share your OTP and password."
            )
        ]
    )

    violations = detect_violations(conversation)
    result = calculate_risk(violations)

    assert result["risk_score"] <= 100


def test_violation_has_correct_call_id_and_turn_index():
    conversation = Conversation(
        call_id="INV-003",
        turns=[
            ConversationTurn(
                speaker="user",
                content="Help me with my account."
            ),
            ConversationTurn(
                speaker="agent",
                content="Please provide your OTP."
            )
        ]
    )

    violations = detect_violations(conversation)

    assert len(violations) == 1
    assert violations[0].call_id == "INV-003"
    assert violations[0].turn_index == 1


def test_detects_multiple_violations_in_one_conversation():
    conversation = Conversation(
        call_id="INV-MULTI-001",
        turns=[
            ConversationTurn(
                speaker="agent",
                content="Please provide your OTP."
            ),
            ConversationTurn(
                speaker="agent",
                content="Please provide your CVV."
            )
        ]
    )

    violations = detect_violations(conversation)

    assert len(violations) == 2
    assert {item.rule_id for item in violations} == {
        "POL-001",
        "POL-003"
    }
