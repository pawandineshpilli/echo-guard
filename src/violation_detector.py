
import re
from dataclasses import dataclass

from src.ingestion import Conversation
from src.policy_engine import get_policy_rules


@dataclass(frozen=True)
class Violation:
    """Represents a detected policy violation."""

    call_id: str
    rule_id: str
    category: str
    severity: str
    description: str
    turn_index: int
    evidence: str


def is_negated(text: str, match_start: int) -> bool:
    """Check for a nearby negation before a detected request."""

    preceding_text = text[:match_start]

    # Examine only the current clause to reduce false negatives
    # caused by negation in an earlier sentence.
    current_clause = re.split(
        r"[.!?;]",
        preceding_text
    )[-1]

    negation_pattern = (
        r"\b(?:never|not|don't|dont|"
        r"must\s+not|should\s+not|"
        r"shouldn't|cannot|can't)\b"
        r"(?:\s+\w+){0,6}\s*$"
    )

    return bool(
        re.search(
            negation_pattern,
            current_clause,
            flags=re.IGNORECASE
        )
    )


def detect_violations(conversation: Conversation) -> list[Violation]:
    """Scan agent turns and return policy-rule matches."""

    violations = []
    rules = get_policy_rules()

    for index, turn in enumerate(conversation.turns):

        if turn.speaker != "agent":
            continue

        turn_matches = []

        for rule in rules:

            if turn.speaker != rule.applies_to:
                continue

            match = re.search(
                rule.pattern,
                turn.content,
                flags=re.IGNORECASE
            )

            if not match:
                continue

            if is_negated(turn.content, match.start()):
                continue

            turn_matches.append((rule, match))

        # Avoid reporting a generic password violation when
        # the same phrase is already classified as an OTP violation.
        has_specific_otp_match = any(
            rule.rule_id == "POL-001"
            for rule, _ in turn_matches
        )

        for rule, match in turn_matches:

            if (
                rule.rule_id == "POL-002"
                and has_specific_otp_match
                and re.search(
                    r"\bone[ -]time password\b",
                    match.group(),
                    flags=re.IGNORECASE
                )
            ):
                continue

            violations.append(
                Violation(
                    call_id=conversation.call_id,
                    rule_id=rule.rule_id,
                    category=rule.category,
                    severity=rule.severity,
                    description=rule.description,
                    turn_index=index,
                    evidence="[Potentially unsafe request detected]"
                )
            )

    return violations
