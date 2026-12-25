"""Tests of codings_tables: origin_change (the origin at the end of the story and where it changes), the
what_makes_us of works not rated, and the cells of an action's patient."""

import json
from collections.abc import Mapping
from pathlib import Path

import pytest

import codings_tables as ct

NA = "not_applicable"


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


def test_traits_have_one_row_per_record_with_its_changes_in_order() -> None:
    changes = [
        {"trait": "organisation", "to": "coerced", "when": "w", "evidence": "e"},
        {"trait": "organisation", "to": "against", "when": "w", "evidence": "e"},
    ]
    coding = {
        "imdb_id": "tt1",
        "records": [
            {"participant": "DR", "unit": "Arc A", "traits": {"organisation": "aligned"}, "changes": changes},
            {"participant": "DR", "unit": "Arc B", "traits": {"organisation": "heads"}, "changes": []},
        ],
    }
    assert ct.trait_rows(coding) == [
        {
            "imdb_id": "tt1",
            "unit": "Arc A",
            "participant": "DR",
            "organisation": "aligned",
            "changes": ["organisation:coerced", "organisation:against"],
        },
        {"imdb_id": "tt1", "unit": "Arc B", "participant": "DR", "organisation": "heads", "changes": "none"},
    ]


def test_the_traits_come_from_the_codings_folder_before_the_pilots(tmp_path: Path) -> None:
    folder, pilot = tmp_path / "tt1", tmp_path / "pilot"
    folder.mkdir()
    pilot.mkdir()
    assert ct.find_traits(folder, pilot) == []
    (pilot / "tt1.practitioners.json").write_text("{}", encoding="utf-8")
    assert ct.find_traits(folder, pilot) == [pilot / "tt1.practitioners.json"]
    (folder / "practitioners.json").write_text("{}", encoding="utf-8")
    assert ct.find_traits(folder, pilot) == [folder / "practitioners.json"]


def _sheet(imdb_id: str) -> dict[str, object]:
    record = {"participant": "DR", "unit": NA, "traits": {"organisation": "heads"}, "changes": []}
    return {"imdb_id": imdb_id, "records": [record]}


def test_build_writes_the_traits_of_both_folders(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    files = {
        "pilot/tt2.practitioners.json": _sheet("tt2"),
        "works/codings/tt1/practitioners.json": _sheet("tt1"),
    }
    for imdb_id in ("tt1", "tt2", "tt3"):  # tt3 has no sheet
        files[f"works/codings/{imdb_id}/meta.json"] = {"track": "tags_only", "run": "r", "rules_version": "v"}
        files[f"works/codings/{imdb_id}/scope.json"] = {
            "groups": [],
            "relevance": "not_checked",
            "nature_nurture": "nature",
        }
        files[f"works/entries/{imdb_id}.json"] = {"title": {"en": "A"}, "type": "film"}
    for name, content in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(json.dumps(content), encoding="utf-8")
    monkeypatch.setattr(ct, "ROOT", tmp_path)
    monkeypatch.setattr(ct, "PILOT_TRAITS", tmp_path / "pilot")
    codings = tmp_path / "works" / "codings"
    assert [row["imdb_id"] for row in ct.build(codings)["traits"]] == ["tt1", "tt2"]
    monkeypatch.setattr(ct, "PILOT_TRAITS", tmp_path / "moved")
    with pytest.raises(FileNotFoundError, match="moved"):
        ct.build(codings)


def test_the_pilots_sheets_are_where_the_tables_look_for_them() -> None:
    assert len(list(ct.PILOT_TRAITS.glob("*.practitioners.json"))) == 93


@pytest.mark.parametrize(
    ("participant", "unit", "framing", "expected"),
    [
        ("DR", "Arc A", "villain", "hero"),  # changes twice: the last
        ("DR", "Arc B", "villain", "ambivalent"),
        ("DR", "Arc C", "villain", "villain"),
        ("MO", "Arc A", "neutral", "neutral"),
        ("DR", "Arc A", NA, NA),  # not judged
    ],
)
def test_the_last_framing_is_of_the_persons_last_judgement_in_the_unit(
    participant: str, unit: str, framing: str, expected: str
) -> None:
    changes = [
        {"participant": "DR", "unit": "Arc A", "value": "contested"},
        {"participant": "DR", "unit": "Arc A", "value": "endorsed"},
        {"participant": "DR", "unit": "Arc B", "value": "contested"},
    ]
    assert ct.framing_end({"changes": changes}, participant, unit, framing) == expected


def test_build_writes_the_last_framing_beside_the_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    files = {
        "works/codings/tt1/meta.json": {"track": "full", "run": "r", "rules_version": "v"},
        "works/codings/tt1/scope.json": {"groups": [], "relevance": "central", "nature_nurture": "nature"},
        "works/codings/tt1/derived.json": {"practitioners": [{"participant": "DR", "framing": "villain"}]},
        "works/codings/tt1/judgements.json": {
            "changes": [{"participant": "DR", "unit": NA, "value": "endorsed"}],
        },
        "works/entries/tt1.json": {"title": {"en": "A"}, "type": "film"},
    }
    for name, content in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(json.dumps(content), encoding="utf-8")
    monkeypatch.setattr(ct, "ROOT", tmp_path)
    (row,) = ct.build(tmp_path / "works" / "codings")["practitioners"]
    assert (row["framing"], row["framing_end"]) == ("villain", "hero")
