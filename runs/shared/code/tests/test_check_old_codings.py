"""Tests for check_old_codings.py: the comparison of an old derivation with the one of the copies."""

from typing import Any

import check_old_codings

STORED: dict[str, Any] = {
    "imdb_id": "tt1",
    "overall_portrayal": "mixed",
    "practitioners": [{"participant": "DR", "role": "creator"}],
    "scientist_ethics": [{"participant": "DR", "value": "scrupulous"}],
    "by_unit": [
        {"unit": "A", "practitioners": [{"participant": "DR", "role": "creator"}], "scientist_ethics": []}
    ],
}
NEW: dict[str, Any] = {
    "imdb_id": "tt1",
    "by_field": [{"field": "genetic"}],
    "overall_portrayal": "mixed",
    "practitioners": [{"participant": "DR", "field": "genetic", "role": "creator"}],
    "scientist_ethics": [{"participant": "DR", "fields": ["genetic"], "value": "scrupulous"}],
    "by_unit": [
        {
            "unit": "A",
            "by_field": [],
            "practitioners": [{"participant": "DR", "field": "genetic", "role": "creator"}],
            "scientist_ethics": [],
        }
    ],
}


def test_the_new_keys_are_no_difference() -> None:
    assert check_old_codings.list_differences(STORED, NEW) == ()


def test_a_value_that_changed_is_a_difference() -> None:
    assert check_old_codings.list_differences(STORED, NEW | {"overall_portrayal": "negative"}) == (
        "overall_portrayal",
    )


def test_a_value_lost_or_added_is_a_difference() -> None:
    lost = {key: value for key, value in NEW.items() if key != "overall_portrayal"}
    assert check_old_codings.list_differences(STORED, lost) == ("overall_portrayal",)
    assert check_old_codings.list_differences(STORED, NEW | {"mood": "sad"}) == ("mood",)


def test_a_difference_inside_a_unit_is_found() -> None:
    changed = NEW | {"by_unit": [{**NEW["by_unit"][0], "unit": "B"}]}
    assert check_old_codings.list_differences(STORED, changed) == ("by_unit",)
