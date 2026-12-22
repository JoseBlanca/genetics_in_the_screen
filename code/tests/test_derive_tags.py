"""Tests for the tag rules in code/codification/derive_tags.py."""

import pytest

import derive_tags


@pytest.mark.parametrize(
    ("trait", "expected"),
    [("disease", "yes"), ("origin", "no"), ("identity", "no")],
    ids=["disease_is_predictive", "origin_is_not", "identity_is_not"],
)
def test_a_molecular_test_is_predictive_only_for_a_feature(trait: str, expected: str) -> None:
    # a DNA test showing a virus was made in a lab is not predictive testing (trait origin, curator 2026-12-22)
    action = {
        "order": 1,
        "act": "discover",
        "agents": ["DR"],
        "patients": [],
        "technique": ["molecular_test"],
        "trait": [trait],
    }
    facts = {"participants": [{"id": "DR", "origin": "natural"}], "actions": [action]}
    tags = derive_tags.derive_work(facts, {}, {}, ["predictive_testing"])["tags"]
    assert tags["predictive_testing"] == expected
