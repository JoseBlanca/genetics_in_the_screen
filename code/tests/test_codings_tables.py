"""Tests of codings_tables: origin_change (the origin at the end of the story and where it changes) and the
what_makes_us of works not rated."""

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


@pytest.mark.parametrize(
    ("entries", "expected"),
    [
        ([{"code": "AC-H1", "borne_out": "nature", "centrality": "central"}], "nature"),
        ([{"code": "MT-A1", "borne_out": "pole_1"}], "none"),
        ([], "none"),
    ],
    ids=["an AC-H1 entry", "no AC-H1 entry", "no entries"],
)
def test_a_work_not_rated_takes_what_makes_us_from_its_ac_h1_entries(
    entries: list[dict[str, str]], expected: str
) -> None:
    # The curator, 2026-12-22: the nature-nurture works not rated count in the nature analysis.
    assert ct.what_makes_us_not_rated(entries) == expected
