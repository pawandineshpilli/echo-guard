
from dataclasses import FrozenInstanceError

import pytest

from src.policy_engine import PolicyRule, get_policy_rules


def test_default_policy_rules_are_available():
    rules = get_policy_rules()

    assert len(rules) >= 3


def test_policy_rule_ids_are_unique():
    rules = get_policy_rules()
    rule_ids = [rule.rule_id for rule in rules]

    assert len(rule_ids) == len(set(rule_ids))


def test_critical_credential_rules_exist():
    rules = get_policy_rules()

    critical_rules = [
        rule for rule in rules
        if rule.severity == "critical"
    ]

    assert len(critical_rules) >= 2


def test_all_rules_have_required_fields():
    for rule in get_policy_rules():
        assert rule.rule_id
        assert rule.description
        assert rule.category
        assert rule.severity
        assert rule.pattern
        assert rule.applies_to


def test_policy_rules_are_immutable():
    rule = get_policy_rules()[0]

    with pytest.raises(FrozenInstanceError):
        rule.severity = "low"
