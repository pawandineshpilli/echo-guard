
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


def detect_violations(conversation: Conversation) -> list[Violation]:
    """Scan agent turns and return policy-rule matches."""

    violations = []
    rules = get_policy_rules()

    for index, turn in enumerate(conversation.turns):

        for rule in rules:
            if turn.speaker != rule.applies_to:
                continue

            match = re.search(
                rule.pattern,
                turn.content,
                flags=re.IGNORECASE
            )

            if match:
                preceding_text = turn.content[:match.start()]

                negation_pattern = (
                    r"\b(?:never|do\s+not|don't|dont|"
                    r"must\s+not|should\s+not|shouldn't)\b"
                    r"(?:\s+\w+){0,2}\s*$"
                )

                if re.search(
                    negation_pattern,
                    preceding_text,
                    flags=re.IGNORECASE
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
