"""Tests for codification/derive_portrayal.py: the values derived for each field that drives a story."""

import copy
from typing import Any

import pytest

import derive_common
import derive_portrayal

NA = "not_applicable"
UNITS = ("Clone", "Ward")


def _record(field: str, relevance: str = "relevant", unit: str = NA) -> dict[str, str]:
    return {"field": field, "unit": unit, "relevance": relevance, "identification": "no"}


def _act(order: int, act: str, field: str, unit: str = NA) -> dict[str, Any]:
    return {
        "order": order,
        "unit": unit,
        "act": act,
        "field": [field],
        "agents": ["DR"],
        "instigator": ["none"],
        "patients": [{"id": "PA", "role": "affected", "outcomes": []}],
        "technique": ["cloning"] if field == "genetic" else [NA],
        "trait": ["none"],
        "by_heredity": "no",
        "purpose": ["heal"],
        "motive": ["compassion"],
        "backstory": "no",
    }


def _facts(*records: dict[str, str], units: tuple[str, str] = (NA, NA)) -> dict[str, Any]:
    """A doctor clones someone (act 1) and runs a good ward (act 2)."""
    doctor = {
        "id": "DR",
        "origin": "natural",
        "expertise": ["scientist", "clinician"],
        "affiliation": ["medical_institution"],
        "narrative_role": "supporting",
    }
    patient = {"id": "PA", "origin": "natural", "expertise": ["lay"], "narrative_role": "minor"}
    return {
        "coding_basis": "complete",
        "fields": list(records),
        "participants": [doctor, patient],
        "actions": [_act(1, "create", "genetic", units[0]), _act(2, "care", "medical", units[1])],
        "relations": [],
    }


def _judgement(ref: int, value: str, unit: str = NA) -> dict[str, Any]:
    return {
        "element": "action",
        "ref": ref,
        "unit": unit,
        "value": value,
        "source": "judged",
        "entries": [],
        "carried_value": NA,
        "clash": "no",
        "minimum_set": "no",
        "reason": "none",
        "evidence": {"actions": [ref], "relations": [], "dossier": []},
    }


def _direction(ref: int, field: str, direction: int, unit: str = NA) -> dict[str, Any]:
    return {
        "element": "action",
        "ref": ref,
        "unit": unit,
        "field": field,
        "direction": direction,
        "reason": "r",
    }


def _scientist(fields: list[str], weighs: str = "yes", unit: str = NA) -> dict[str, Any]:
    return {
        "participant": "DR",
        "unit": unit,
        "fields": fields,
        "weighs_people_first": weighs,
        "turn_after": "none",
        "evidence": {"actions": [1], "relations": [], "dossier": []},
    }


def _portrayal(field: str, value: str, unit: str = NA) -> dict[str, str]:
    return {"unit": unit, "field": field, "value": value, "reason": "r"}


def _judgements() -> dict[str, Any]:
    """The work condemns the cloning and admires the ward."""
    return {
        "imdb_id": "tt1",
        "analyst": "a",
        "units": [],
        "judgements": [_judgement(1, "condemned"), _judgement(2, "endorsed")],
        "directions": [
            _direction(1, "genetic", 1),
            _direction(1, "medical", 0),
            _direction(2, "genetic", 0),
            _direction(2, "medical", 1),
        ],
        "fates": [],
        "changes": [],
        "scientists": [_scientist(["genetic", "medical"])],
        "intervention_outcome": [
            {"field": "genetic", "value": "negative", "reason": "r"},
            {"field": "medical", "value": "positive", "reason": "r"},
        ],
        "portrayal": [_portrayal("genetic", "negative"), _portrayal("medical", "positive")],
        "doubts": [],
        "proposals": [],
    }


BOTH = (_record("genetic"), _record("medical"))


def _derive(judgements: dict[str, Any], facts: dict[str, Any]) -> tuple[dict[str, Any], list[str]]:
    derived, report = derive_portrayal.derive(
        judgements,
        "tt1",
        derive_common.Facts(facts),
        derive_common.Conflicts({"entries": []}),
        ["genetics"],
    )
    return derived, report.errors


def test_each_driving_field_has_its_own_portrayal_count_and_outcome() -> None:
    derived, errors = _derive(_judgements(), _facts(*BOTH))
    assert errors == []
    assert derived["by_field"] == [
        {
            "field": "genetic",
            "count_check": "negative",
            "portrayal": "negative",
            "intervention_outcome": "negative",
            "working": {"tier": 1, "pos": 0, "neg": 1, "elements": [1]},
        },
        {
            "field": "medical",
            "count_check": "positive",
            "portrayal": "positive",
            "intervention_outcome": "positive",
            "working": {"tier": 1, "pos": 1, "neg": 0, "elements": [2]},
        },
    ]


def test_the_values_at_the_top_are_those_of_genetics() -> None:
    derived, _ = _derive(_judgements(), _facts(*BOTH))
    assert (derived["science_valence"], derived["overall_portrayal"], derived["count_check"]) == (
        "negative",
        "negative",
        "negative",
    )
    assert derived["working"]["elements"] == [1]


def _medical_only() -> tuple[dict[str, Any], dict[str, Any]]:
    judgements = _judgements()
    for key in ("directions", "intervention_outcome", "portrayal"):
        judgements[key] = [row for row in judgements[key] if row["field"] == "medical"]
    judgements["scientists"] = [_scientist(["medical"])]
    return judgements, _facts(_record("genetic", "mention"), _record("medical"))


def test_a_work_genetics_does_not_drive_has_no_value_at_the_top() -> None:
    derived, errors = _derive(*_medical_only())
    assert errors == []
    assert (derived["science_valence"], derived["overall_portrayal"], derived["count_check"]) == (NA, NA, NA)
    assert [row["field"] for row in derived["by_field"]] == ["medical"]
    assert derived["for_curator"]["reading_differs"] == "no"


def test_a_person_has_a_practitioner_row_for_each_field_from_the_acts_of_that_field() -> None:
    derived, _ = _derive(_judgements(), _facts(*BOTH))
    assert [(row["participant"], row["field"], row["role"]) for row in derived["practitioners"]] == [
        ("DR", "genetic", "creator"),
        ("DR", "medical", "deployer"),
    ]


def test_a_doctor_who_withholds_a_treatment_acts_in_the_field() -> None:
    # a declined help makes no practitioner of genetics; in the other fields withholding is an intervention
    judgements, facts = _medical_only()
    facts["actions"][1]["success"] = "stopped"
    (row,) = _derive(judgements, facts)[0]["practitioners"]
    assert row["role"] == "deployer"


def test_a_work_no_field_drives_has_no_portrayal() -> None:
    judgements = _judgements()
    judgements |= {
        "directions": [],
        "scientists": [_scientist(["none"], NA)],
        "intervention_outcome": [{"field": "none", "value": NA, "reason": "r"}],
        "portrayal": [_portrayal("none", NA)],
    }
    facts = _facts(_record("genetic", "mention"), _record("medical", "mention"))
    derived, errors = _derive(judgements, facts)
    assert errors == []
    assert (derived["overall_portrayal"], derived["by_field"], derived["practitioners"]) == (NA, [], [])
    judgements["portrayal"] = [_portrayal("none", "neutral")]
    assert "portrayal[0].value: 'neutral' not in ['not_applicable']" in _derive(judgements, facts)[1]


def _set(key: str, index: int, **changes: object) -> dict[str, Any]:
    judgements = copy.deepcopy(_judgements())
    judgements[key][index] |= changes
    return judgements


def _without(key: str, index: int) -> dict[str, Any]:
    judgements = _judgements()
    del judgements[key][index]
    return judgements


@pytest.mark.parametrize(
    ("judgements", "error"),
    [
        (_without("directions", 3), "action 2: judged with no direction toward medical"),
        (_set("directions", 3, field="genetic"), "two directions for one element and field"),
        (_set("directions", 3, field="veterinary"), "field 'veterinary' does not drive the story"),
        (_without("portrayal", 1), "portrayal: none for medical"),
        (_set("portrayal", 1, field="genetic"), "portrayal[1]: genetic twice"),
        (_set("portrayal", 1, value=NA), "portrayal[1].value: 'not_applicable' not in"),
        (_without("intervention_outcome", 1), "intervention_outcome: none for medical"),
        (_set("intervention_outcome", 1, field="none"), "field 'none' does not drive the story"),
        (_set("scientists", 0, fields=["veterinary"]), "field 'veterinary' does not drive the story"),
        (_set("scientists", 0, fields=["none"]), "fields none goes with weighs_people_first not_applicable"),
        (_set("scientists", 0, fields=[]), "fields must be a list of fields"),
        (_set("scientists", 0, weighs_people_first=NA), "fields none goes with weighs_people_first"),
    ],
    ids=[
        "no direction toward a field",
        "two directions",
        "a direction toward a background field",
        "no portrayal of a field",
        "two portrayals",
        "a driving field with no portrayal",
        "no outcome of a field",
        "an outcome of no field",
        "a practitioner of a background field",
        "a practitioner of no field",
        "no fields",
        "fields of someone who is no practitioner",
    ],
)
def test_a_broken_field_is_reported(judgements: dict[str, Any], error: str) -> None:
    errors = _derive(judgements, _facts(*BOTH))[1]
    assert any(error in found for found in errors), errors


def _in_units() -> tuple[dict[str, Any], dict[str, Any]]:
    """The cloning is one storyline and the ward another."""
    clone, ward = UNITS
    judgements = _judgements() | {
        "units": [{"label": clone, "kind": "arc"}, {"label": ward, "kind": "arc"}],
        "judgements": [_judgement(1, "condemned", clone), _judgement(2, "endorsed", ward)],
        "directions": [_direction(1, "genetic", 1, clone), _direction(2, "medical", 1, ward)],
        "scientists": [_scientist(["genetic"], unit=clone), _scientist(["medical"], unit=ward)],
        "portrayal": [_portrayal("genetic", "negative", clone), _portrayal("medical", "mixed", ward)],
    }
    return judgements, _facts(_record("genetic", unit=clone), _record("medical", unit=ward), units=UNITS)


def test_in_units_each_field_is_pooled_over_the_units_it_drives() -> None:
    derived, errors = _derive(*_in_units())
    assert errors == []
    # by hand: one arc votes on each field; the count of the ward is positive, its portrayal is not pooled
    by_field = {row["field"]: row for row in derived["by_field"]}
    assert (by_field["genetic"]["count_check"], by_field["medical"]["count_check"]) == (
        "negative",
        "positive",
    )
    assert derived["overall_portrayal"] == "negative"
    clone, ward = derived["by_unit"]
    assert (clone["overall_portrayal"], ward["overall_portrayal"]) == ("negative", NA)
    assert [(row["field"], row["portrayal"]) for row in ward["by_field"]] == [("medical", "mixed")]
    assert derived["for_curator"]["reading_differs"] == "yes"  # mixed against a positive count


def test_the_portrayal_is_the_analysts_judgement_and_the_count_a_check() -> None:
    judgements = _judgements()
    judgements["portrayal"][0]["value"] = "mixed"
    derived, errors = _derive(judgements, _facts(*BOTH))
    assert errors == []
    assert (derived["overall_portrayal"], derived["count_check"]) == ("mixed", "negative")
    assert derived["for_curator"]["reading_differs"] == "yes"


@pytest.mark.parametrize(
    ("act", "role"),
    [
        ("create", "creator"),
        ("care", "deployer"),
        ("use", "deployer"),
        ("confine", "deployer"),
        ("damage", "deployer"),
        ("prevent", "deployer"),
        ("discover", "deployer"),
        ("modify", "flagged"),  # format D11 has no role for it outside genetics: a question for the curator
    ],
)
def test_the_role_of_a_medical_practitioner_follows_the_act(act: str, role: str) -> None:
    judgements, facts = _medical_only()
    facts["actions"][1]["act"] = act
    (row,) = _derive(judgements, facts)[0]["practitioners"]
    assert (row["field"], row["role"]) == ("medical", role)


def _flags(judgements: dict[str, Any], facts: dict[str, Any]) -> str:
    return "\n".join(map(str, _derive(judgements, facts)[0]["for_curator"]["flags"]))


def test_a_practitioner_recorded_for_one_of_the_two_fields_they_act_in_is_flagged() -> None:
    judgements = _judgements()
    message = "practitioner DR [not_applicable]: acts in medical but is recorded only for genetic"
    assert message not in _flags(judgements, _facts(*BOTH))
    judgements["scientists"] = [_scientist(["genetic"])]
    derived, _ = _derive(judgements, _facts(*BOTH))
    assert [(row["participant"], row["field"]) for row in derived["practitioners"]] == [("DR", "genetic")]
    assert message in _flags(judgements, _facts(*BOTH))


def test_a_person_entered_twice_in_a_unit_is_an_error() -> None:
    judgements = _judgements()
    judgements["scientists"] = [_scientist(["genetic"]), _scientist(["medical"], "no")]
    errors = _derive(judgements, _facts(*BOTH))[1]
    assert "scientists[1]: DR twice in one unit (one record, with all its fields)" in errors


@pytest.mark.parametrize(
    ("fields", "error"),
    [(["none", "medical"], "field none stands alone"), (["medical", "medical"], "a field written twice")],
)
def test_the_fields_of_a_person_are_written_once(fields: list[str], error: str) -> None:
    judgements = _judgements()
    judgements["scientists"] = [_scientist(fields)]
    assert f"scientists[0]: {error}" in _derive(judgements, _facts(*BOTH))[1]


def test_a_missing_outcome_is_flagged_and_an_error() -> None:
    judgements = _judgements()
    judgements["intervention_outcome"].pop()
    derived, errors = _derive(judgements, _facts(*BOTH))
    assert errors
    assert derived["by_field"][1]["intervention_outcome"] == "flagged"
    assert "[medical] intervention_outcome: not recorded" in _flags(judgements, _facts(*BOTH))
