"""Tests of the storyline split step (code/storylines.py)."""

from pathlib import Path

import pytest

import storylines as sl


def _split(basis: str = "units", *storylines: dict[str, object], **fields: object) -> dict[str, object]:
    base: dict[str, object] = {
        "imdb_id": "tt9",
        "agent": "split-b01-c1",
        "basis": basis,
        "storylines": list(storylines),
        "left_out": [],
        "doubts": [],
    }
    return base | fields


def _arc(label: str, *episodes: str) -> dict[str, object]:
    return {"label": label, "kind": "arc", "episodes": list(episodes), "conflict": f"{label} conflict"}


def _episode(label: str, episode: str) -> dict[str, object]:
    return {"label": label, "kind": "episode", "episodes": [episode], "conflict": f"{label} conflict"}


TWO_UNITS = _split("units", _arc("Egghead", "tt1", "tt2"), _episode("Ep 5", "tt5"))
DOSSIERS = frozenset({"tt1", "tt2", "tt3", "tt5"})


def test_a_correct_split_has_no_errors() -> None:
    assert sl.check_split(TWO_UNITS, "tt9", DOSSIERS) == ()
    assert sl.check_split(_split("whole"), "tt9", DOSSIERS) == ()


@pytest.mark.parametrize(
    ("split", "message"),
    [
        ({**TWO_UNITS, "imdb_id": "tt8"}, "tt8"),
        ({**TWO_UNITS, "basis": "season"}, "basis 'season' is not one of"),
        (_split("season"), "basis 'season' is not one of"),
        (_split("units", _arc("Egghead", "tt1", "tt2")), "more than one storyline"),
        (
            _split("units", _arc("A", "tt1"), {"label": "B", "kind": "arc", "episodes": ["tt2"]}),
            "missing ['conflict']",
        ),
        (_split("units", _arc("A", "tt1"), _arc("", "tt2")), "label must be a text"),
        (_split("units", _arc("A", "tt1"), _arc("B")), "episodes must be a list"),
        ({**TWO_UNITS, "left_out": "none"}, "left_out must be a list"),
        (_split("units", _arc("A", "tt1"), _arc("A", "tt2")), "label A twice"),
        (_split("units", _arc("A", "tt1", "tt2", "tt2"), _episode("B", "tt5")), "tt2 twice in A"),
        (
            _split("units", _episode("A", "tt1"), {**_episode("B", "tt2"), "episodes": ["tt2", "tt3"]}),
            "one episode",
        ),
        (_split("units", _arc("A", "tt7")), "no episode dossier"),
        (_split("units", {**_arc("A", "tt1"), "kind": "season"}), "kind"),
        (_split("units"), "more than one storyline"),
        (_split("whole", _arc("A", "tt1")), "storylines must be empty"),
        ({k: v for k, v in TWO_UNITS.items() if k != "left_out"}, "left_out"),
        (_split("units", {**_arc("A", "tt1"), "conflict": ""}), "conflict"),
    ],
    ids=[
        "wrong_work",
        "unknown_basis",
        "unknown_basis_no_storylines",
        "units_with_one_storyline",
        "storyline_missing_key",
        "empty_label",
        "no_episodes",
        "left_out_not_a_list",
        "label_twice",
        "episode_twice_in_one_storyline",
        "episode_kind_with_two",
        "missing_dossier",
        "unknown_kind",
        "units_without_storylines",
        "whole_with_storylines",
        "missing_key",
        "empty_conflict",
    ],
)
def test_a_wrong_split_is_reported(split: dict[str, object], message: str) -> None:
    assert message in " | ".join(sl.check_split(split, "tt9", DOSSIERS))


def test_an_episode_may_be_in_two_storylines() -> None:
    # an episode carrying scenes of two arcs is listed in both (curator, 2026-12-22)
    shared = _split("units", _arc("A", "tt1", "tt2"), _arc("B", "tt2", "tt5"))
    assert sl.check_split(shared, "tt9", DOSSIERS) == ()


def test_two_splits_agree_when_they_group_the_same_episodes_whatever_the_labels() -> None:
    relabelled = _split("units", _episode("The fifth", "tt5"), _arc("The egg", "tt2", "tt1"))
    assert sl.compare_splits(sl.parse_split(TWO_UNITS), sl.parse_split(relabelled)) == ()


@pytest.mark.parametrize(
    ("other", "difference"),
    [
        (_split("whole"), "basis: units / whole"),
        (_split("units", _arc("Egghead", "tt1", "tt2", "tt5")), "storylines"),
        (_split("units", _arc("Egghead", "tt1", "tt2"), _arc("Ep 5", "tt5")), "storylines"),
    ],
    ids=["basis", "merged", "kind"],
)
def test_splits_that_group_differently_are_a_question(other: dict[str, object], difference: str) -> None:
    differences = sl.compare_splits(sl.parse_split(TWO_UNITS), sl.parse_split(other))
    assert difference in " | ".join(differences)


def test_the_prompt_lines_list_the_settled_storylines() -> None:
    assert sl.format_storylines(sl.parse_split(TWO_UNITS)) == (
        "settled storylines (units): Egghead (arc: tt1, tt2); Ep 5 (episode: tt5)"
    )
    assert sl.format_storylines(sl.parse_split(_split("whole"))) == (
        "settled storylines: the whole series is one storyline (units: [])"
    )
    assert sl.format_storylines(sl.parse_split(_split("anthology"))) == (
        "settled storylines: none; the series is coded as anthology (facts sheet §2)"
    )


FACTS_UNITS = [
    {"label": "Egghead", "kind": "arc", "central_conflict": "c"},
    {"label": "Ep 5", "kind": "episode", "central_conflict": "c"},
]


@pytest.mark.parametrize(
    ("split", "units", "coding_basis", "message"),
    [
        (TWO_UNITS, FACTS_UNITS, "complete", ""),
        (TWO_UNITS, FACTS_UNITS[:1], "complete", "Ep 5 (episode) is not a unit"),
        (
            TWO_UNITS,
            [*FACTS_UNITS, {"label": "Extra", "kind": "arc"}],
            "complete",
            "Extra (arc) is not a settled",
        ),
        (TWO_UNITS, [FACTS_UNITS[0], {**FACTS_UNITS[1], "kind": "arc"}], "complete", "Ep 5 (episode)"),
        (_split("whole"), [], "complete", ""),
        (_split("whole"), FACTS_UNITS, "complete", "units must be []"),
        (_split("anthology"), [], "anthology", ""),
        (_split("thin"), [], "complete", "coding_basis thin"),
    ],
    ids=["same", "missing", "extra", "kind_changed", "whole", "whole_split", "anthology", "thin_not_marked"],
)
def test_the_facts_units_follow_the_settled_split(
    split: dict[str, object], units: list[dict[str, str]], coding_basis: str, message: str
) -> None:
    errors = " | ".join(sl.check_units(sl.parse_split(split), units, coding_basis))
    assert (message in errors) if message else errors == ""


def test_the_episode_dossiers_are_read_from_the_folder(tmp_path: Path) -> None:
    (tmp_path / "tt1.md").write_text("x", encoding="utf-8")
    (tmp_path / "tt2.md").write_text("x", encoding="utf-8")
    (tmp_path / "tt3.enrichment.md").write_text("x", encoding="utf-8")
    assert sl.read_episode_ids(tmp_path) == frozenset({"tt1", "tt2"})
