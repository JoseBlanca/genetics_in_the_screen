"""Tests of codings_tables.origin_change: the origin at the end of the story and where it changes."""

from collections.abc import Mapping

import pytest

import codings_tables as ct


@pytest.mark.parametrize(
    ("participant", "expected"),
    [
        ({"origin": "natural", "changes": []}, ("natural", "none")),
        (
            {"origin": "natural", "changes": [{"trait": "origin", "value": "altered", "after": 36}]},
            ("altered", "36"),
        ),
        (
            {
                "origin": "natural",
                "changes": [
                    {"trait": "origin", "value": "engineered", "after": 140},
                    {"trait": "kind", "value": ["animal"], "after": 50},
                    {"trait": "origin", "value": "altered", "after": 36},
                ],
            },
            ("engineered", "36|140"),
        ),
    ],
    ids=["no_change", "one_change", "two_changes_out_of_order_and_another_trait"],
)
def test_the_origin_at_the_end_follows_the_last_origin_change(
    participant: Mapping[str, object], expected: tuple[str, str]
) -> None:
    assert ct.origin_change(participant) == expected
