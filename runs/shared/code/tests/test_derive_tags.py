"""Tests for the tag rules in code/codification/derive_tags.py."""

import json
from collections.abc import Mapping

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


@pytest.mark.parametrize(
    ("field", "access", "expected"),
    [
        ("genetic", "unequal", "yes"),
        ("medical", "unequal", "no"),
        ("medical", "imposed", "yes"),
    ],
)
def test_ordinary_medicine_some_cannot_get_is_not_a_dystopia(field: str, access: str, expected: str) -> None:
    # of the 7 works the trial's rule called so from unequal care, 6 were settled otherwise (2026-12-26)
    records = [{"field": field, "unit": "not_applicable", "relevance": "central", "identification": "no"}]
    context = {"regime": "normalised", "access": access}
    facts = {"participants": [], "actions": [], "fields": records, "context": context}
    assert derive_tags.derive_work(facts, {}, {}, ["dystopia"])["tags"]["dystopia"] == expected


@pytest.mark.parametrize(
    ("field", "purpose", "expected"),
    [
        ("medical", "heal", "no"),
        ("medical_research", "know", "yes"),
        ("medical_research", "enhance", "yes"),
        ("genetic", "heal", "yes"),
        ("none", "control", "yes"),
    ],
    ids=[
        "a last hope for the patient",
        "a trial",
        "healthy people strengthened",
        "genetics as before",
        "no field as before",
    ],
)
def test_an_untested_treatment_is_an_experiment_only_when_it_studies(
    field: str, purpose: str, expected: str
) -> None:
    people = [{"id": name, "origin": "natural", "kind": ["human"]} for name in ("DR", "PA")]
    action = {
        "order": 1,
        "act": "care",
        "field": [field],
        "agents": ["DR"],
        "patients": [{"id": "PA", "role": "affected", "consent": "unaware"}],
        "technique": ["not_applicable"],
        "purpose": [purpose],
        "experimental": "yes",
    }
    records = [{"field": field, "unit": "not_applicable", "relevance": "central", "identification": "no"}]
    facts = {"participants": people, "actions": [action], "fields": records}
    tags = derive_tags.derive_work(facts, {}, {}, ["human_experimentation"])["tags"]
    assert tags["human_experimentation"] == expected


def test_the_themes_of_medicine_are_in_the_list() -> None:
    # the curator, 2026-12-26
    names = json.loads(derive_tags.TAG_LIST.read_text(encoding="utf-8"))
    medical = {
        "help_to_die",
        "medical_error",
        "care_refused",
        "health_system",
        "transplant",
        "mental_illness",
        "forced_treatment",
        "medical_fraud",
    }
    assert medical <= set(names["hand_coded_in_trial"])
    assert {names["group_of"][tag] for tag in medical} == {"theme"}
    assert {names["obtained"][tag] for tag in medical} == {"coded"}


def _derive_dystopia(facts: Mapping[str, object]) -> str:
    whole = {"participants": [], "actions": [], **facts}
    return str(derive_tags.derive_work(whole, {}, {}, ["dystopia"])["tags"]["dystopia"])


def _field_record(field: str, relevance: str) -> dict[str, str]:
    return {"field": field, "unit": "not_applicable", "relevance": relevance, "identification": "no"}


def test_unequal_access_is_read_for_the_field_it_is_written_for() -> None:
    facts = {
        "fields": [_field_record("genetic", "central"), _field_record("medical", "relevant")],
        "context": {
            "regime": _facet(("genetic", "", "clandestine"), ("medical", "", "normalised")),
            "access": _facet(("genetic", "", "imposed"), ("medical", "", "unequal")),
        },
    }
    assert _derive_dystopia(facts) == "no"


def test_genetics_only_mentioned_does_not_make_unequal_care_a_dystopia() -> None:
    fields = [_field_record("genetic", "mention"), _field_record("medical", "central")]
    assert (
        _derive_dystopia({"fields": fields, "context": {"regime": "normalised", "access": "unequal"}}) == "no"
    )


def test_a_coding_of_the_genetic_sheets_keeps_its_dystopia() -> None:
    assert _derive_dystopia({"context": {"regime": "normalised", "access": "unequal"}}) == "yes"
