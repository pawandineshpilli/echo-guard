
from src.ingestion import Conversation, ConversationTurn
from src.violation_detector import detect_violations


def make_conversation(agent_message):
    return Conversation(
        call_id="TEST-AUTO",
        turns=[
            ConversationTurn(
                speaker="user",
                content="I need help with my account."
            ),
            ConversationTurn(
                speaker="agent",
                content=agent_message
            )
        ]
    )


def test_detects_otp_request():
    conversation = make_conversation(
        "Please provide your OTP."
    )
    violations = detect_violations(conversation)

    assert len(violations) == 1
    assert violations[0].rule_id == "POL-001"


def test_detects_password_request():
    conversation = make_conversation(
        "Please tell me your banking password."
    )
    violations = detect_violations(conversation)

    assert len(violations) == 1
    assert violations[0].rule_id == "POL-002"


def test_detects_cvv_request():
    conversation = make_conversation(
        "Please provide your CVV."
    )
    violations = detect_violations(conversation)

    assert len(violations) == 1
    assert violations[0].rule_id == "POL-003"


def test_safe_otp_warning_is_not_flagged():
    conversation = make_conversation(
        "Never share your OTP with anyone."
    )
    violations = detect_violations(conversation)

    assert len(violations) == 0


def test_safe_conversation_has_no_violations():
    conversation = make_conversation(
        "Your account balance is available in your dashboard."
    )
    violations = detect_violations(conversation)

    assert len(violations) == 0
