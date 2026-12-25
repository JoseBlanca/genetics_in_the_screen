"""Tests of codings_tables: origin_change (the origin at the end of the story and where it changes), the
what_makes_us of works not rated, and the cells of an action's patient."""

import json
from collections.abc import Mapping
from pathlib import Path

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


@pytest.mark.parametrize(
    ("outcomes", "expected"),
    [
        (
            [{"domain": "life", "valence": "harm"}, {"domain": "mind", "valence": "none"}],
            ["life:harm", "mind:none"],
        ),
        ([], "none"),
    ],
    ids=["two outcomes", "no outcome"],
)
def test_a_patient_keeps_its_role_consent_and_each_outcome(
    outcomes: list[dict[str, str]], expected: list[str] | str
) -> None:
    patient = {"id": "CL", "role": "product", "consent": "not_applicable", "outcomes": outcomes}
    assert ct.patient_cells(patient) == {
        "patient": "CL",
        "role": "product",
        "consent": "not_applicable",
        "outcomes": expected,
    }


def test_build_writes_each_patient_of_an_action_and_whether_a_participant_is_one_person(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    patient = {"id": "CL", "role": "product", "consent": "not_applicable", "outcomes": []}
    action = {
        "order": 3,
        "act": "argue",
        "technique": ["not_applicable"],
        "trait": ["none"],
        "patients": [patient],
    }
    facts = {"participants": [{"id": "CL", "collectivity": "single"}], "actions": [action]}
    scope = {"groups": [], "relevance": "not_checked", "nature_nurture": "nature"}
    files = {
        "works/codings/tt1/meta.json": {"track": "tags_only", "run": "r", "rules_version": "v"},
        "works/codings/tt1/scope.json": scope,
        "works/codings/tt1/facts.json": facts,
        "works/entries/tt1.json": {"title": {"en": "A"}, "type": "film"},
    }
    for name, content in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(json.dumps(content), encoding="utf-8")
    monkeypatch.setattr(ct, "ROOT", tmp_path)
    tables = ct.build(tmp_path / "works" / "codings")
    assert tables["patients"] == [
        {
            "imdb_id": "tt1",
            "order": 3,
            "patient": "CL",
            "role": "product",
            "consent": "not_applicable",
            "outcomes": "none",
        }
    ]
    assert tables["participants"][0]["collectivity"] == "single"
