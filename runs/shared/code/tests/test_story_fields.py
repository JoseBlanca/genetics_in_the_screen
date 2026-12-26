"""Tests for story_fields.py: the fields and which of them drive a story."""

from typing import Any

import pytest

import story_fields

NA = "not_applicable"


def _record(
    field: str, relevance: str = "relevant", unit: str = NA, identification: str = "no"
) -> dict[str, str]:
    return {"field": field, "unit": unit, "relevance": relevance, "identification": identification}


def test_the_driving_fields_of_a_unit_leave_out_the_background_and_the_other_units() -> None:
    facts: dict[str, Any] = {
        "fields": [
            _record("medical", unit="A"),
            _record("genetic", unit="A"),
            _record("veterinary", "mention", unit="A"),
            _record("psychiatric", unit="B"),
        ]
    }
    assert story_fields.list_driving_fields(facts, "A") == ("genetic", "medical")
    assert story_fields.list_driving_fields(facts, "B") == ("psychiatric",)
    assert story_fields.list_driving_fields(facts, "C") == ()


def test_the_fields_are_written_with_their_relevance_and_the_identification_of_the_genetic_one() -> None:
    records = [_record("medical", "mention"), _record("genetic", identification="yes")]
    assert story_fields.format_fields(records) == (
        "genetic (relevant; identification: yes), medical (mention)"
    )
    assert story_fields.format_fields([]) == "none"


@pytest.mark.parametrize(
    ("record", "error"),
    [
        (_record("genetics"), "w: field 'genetics' is not a field"),
        (_record("genetic", "drives"), "w: relevance 'drives' is not central, relevant or mention"),
        (_record("medical", identification="yes"), "w: identification yes is only for genetic"),
        (_record("genetic", identification="maybe"), "w: identification 'maybe' is not yes or no"),
        ({"field": "genetic", "relevance": "central"}, "w: missing identification"),
        ("genetic", "w: not an object"),
    ],
    ids=["field", "relevance", "identification of another field", "identification", "missing", "a text"],
)
def test_a_broken_field_record_is_reported(record: object, error: str) -> None:
    assert error in story_fields.check_field_record(record, "w")


def test_a_right_field_record_has_no_errors() -> None:
    assert story_fields.check_field_record(_record("genetic", identification="yes"), "w") == ()


def test_medical_research_is_a_field_beside_medicine() -> None:
    # the curator, 2026-12-26: treating and research get one judgement each
    records = [_record("medical_research"), _record("medical", "central")]
    assert story_fields.format_fields(records) == "medical (central), medical_research (relevant)"
