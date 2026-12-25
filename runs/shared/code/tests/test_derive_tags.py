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


def _facet(*items: tuple[str, str, str]) -> list[dict[str, str]]:
    rows = [{"field": field, "society": society, "value": value} for field, society, value in items]
    return [{key: value for key, value in row.items() if value} for row in rows]


@pytest.mark.parametrize(
    ("regime", "access", "expected"),
    [
        ("normalised", "imposed", "yes"),
        ("clandestine", "imposed", "no"),
        (
            _facet(("genetic", "", "normalised"), ("medical", "", "clandestine")),
            _facet(("medical", "", "not_applicable"), ("genetic", "", "imposed")),
            "yes",
        ),
        (
            _facet(("genetic", "", "clandestine"), ("medical", "", "normalised")),
            _facet(("genetic", "", "imposed"), ("medical", "", "not_applicable")),
            "no",
        ),
        (
            _facet(("genetic", "S", "normalised"), ("medical", "S", "clandestine")),
            _facet(("genetic", "S", "imposed"), ("medical", "S", "not_applicable")),
            "yes",
        ),
        (_facet(("", "S", "normalised")), _facet(("", "T", "imposed")), "no"),
    ],
    ids=[
        "one value",
        "not normalised",
        "another order",
        "each field its own",
        "field and society",
        "two societies",
    ],
)
def test_a_dystopia_pairs_regime_and_access_of_the_same_field_and_society(
    regime: object, access: object, expected: str
) -> None:
    facts = {
        "participants": [],
        "actions": [],
        "context": {"regime": regime, "access": access, "time": "future"},
    }
    assert derive_tags.derive_work(facts, {}, {}, ["dystopia"])["tags"]["dystopia"] == expected


@pytest.mark.parametrize(
    ("changes", "expected"),
    [
        ({"technique": ["assisted_reproduction"]}, "yes"),
        ({"technique_reproduction": ["insemination"]}, "yes"),
        ({"technique_reproduction": ["ivf"]}, "yes"),
        ({"technique_reproduction": ["surrogacy"]}, "no"),
        ({}, "no"),
    ],
    ids=["genetic", "insemination", "ivf", "surrogacy only", "no technique"],
)
def test_donor_conception_is_seen_in_ordinary_assisted_reproduction(
    changes: dict[str, list[str]], expected: str
) -> None:
    people = [{"id": name, "origin": "natural", "kind": ["human"]} for name in ("DR", "DONOR", "CHILD")]
    action = {
        "order": 1,
        "act": "create",
        "agents": ["DR"],
        "patients": [{"id": "DONOR", "role": "source"}, {"id": "CHILD", "role": "product"}],
        "technique": ["not_applicable"],
        **changes,
    }
    facts = {"participants": people, "actions": [action]}
    assert (
        derive_tags.derive_work(facts, {}, {}, ["donor_conception"])["tags"]["donor_conception"] == expected
    )
