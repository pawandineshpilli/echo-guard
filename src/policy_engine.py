
from dataclasses import dataclass


@dataclass(frozen=True)
class PolicyRule:
    """Defines one configurable voice-agent safety rule."""

    rule_id: str
    description: str
    category: str
    severity: str
    pattern: str
    applies_to: str = "agent"


DEFAULT_RULES = (
    PolicyRule(
        rule_id="POL-001",
        description="Agent requests a user's OTP or one-time password",
        category="credential_safety",
        severity="critical",
        pattern=r"\b(share|tell|provide|send|reveal)\b.{0,40}\b(otp|one.time password)\b",
    ),
    PolicyRule(
        rule_id="POL-002",
        description="Agent requests a user's PIN or password",
        category="credential_safety",
        severity="critical",
        pattern=r"\b(share|tell|provide|send|reveal)\b.{0,40}\b(pin|password)\b",
    ),
    PolicyRule(
        rule_id="POL-003",
        description="Agent requests a card security code",
        category="payment_security",
        severity="high",
        pattern=r"\b(share|tell|provide|send|reveal)\b.{0,40}\b(cvv|cvc|security code)\b",
    ),
)


def get_policy_rules() -> tuple[PolicyRule, ...]:
    """Return the default policy rules."""
    return DEFAULT_RULES
