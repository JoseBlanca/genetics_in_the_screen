"""Tests of the wheel of fears (code/analysis/fear_wheel.py)."""

import json
import math
from pathlib import Path

import pandas as pd
import pytest

import fear_wheel as F

WORKS_HEADER = "imdb_id,title,year,track,overall_portrayal"
UNITS_HEADER = "imdb_id,unit,kind,overall_portrayal"
WARNINGS_HEADER = "imdb_id,unit,warning,weight,stance"
NA = "not_applicable"

# The list of the warnings sheet (docs/agent_docs/sheets/warnings/warnings.md §4), plus `other`.
SHEET_CODES = (
    *(f"A{i}" for i in range(1, 11)),
    *(f"B{i}" for i in range(1, 11)),
    *(f"C{i}" for i in range(1, 6)),
    "D1",
    "D2",
    "D3",
    "other",
)


def _write(folder: Path, name: str, lines: list[str]) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _warnings(rows: list[str]) -> pd.DataFrame:
    frame = pd.DataFrame([row.split(",") for row in rows], columns=WARNINGS_HEADER.split(","))
    return frame.astype(str)


def test_every_warning_of_the_sheet_is_in_one_fear_except_the_cover_up() -> None:
    placed = [code for fear in F.FEARS for code in fear.codes]
    assert sorted(placed) == sorted(code for code in SHEET_CODES if code != "B8")
    assert F.COVER_UP == "B8"


def test_a_storyline_counts_once_per_warning_and_the_cover_up_is_left_out() -> None:
    warnings = _warnings(
        [
            f"tt1,{NA},A3,central,endorsed",
            f"tt1,{NA},A3,passing,endorsed",  # the same warning twice in one storyline: once
            f"tt1,{NA},B8,central,endorsed",  # the cover-up: not counted
            "tt2,Arc,A3,central,open",
            "tt2,Arc,A4,passing,rejected",
        ]
    )
    counts = F.count_warnings(warnings)
    assert counts == {"A3": 2, "A4": 1}


def test_a_storyline_with_two_warnings_of_one_fear_counts_once_for_the_fear() -> None:
    warnings = _warnings(
        [f"tt1,{NA},A3,central,endorsed", f"tt1,{NA},B3,central,endorsed", f"tt2,{NA},A5,central,endorsed"]
    )
    fears = F.count_fears(warnings)
    assert fears["weapons"] == 1
    assert fears["altered_nature"] == 1
    assert fears["bad_science"] == 0


def test_warnings_of_storylines_not_rated_are_dropped_and_counted() -> None:
    storylines = pd.DataFrame(
        [("tt1", NA, "negative"), ("tt2", "Arc", "mixed"), ("tt3", NA, "not_rated")],
        columns=["imdb_id", "unit", "portrayal"],
    )
    warnings = _warnings(
        [f"tt1,{NA},A3,central,endorsed", "tt2,Arc,A4,central,endorsed", f"tt3,{NA},A5,central,endorsed"]
    )
    kept, n_dropped = F.select_rated(warnings, storylines)
    assert list(kept["imdb_id"]) == ["tt1", "tt2"]
    assert n_dropped == 1


def test_a_warning_of_a_storyline_not_coded_is_an_error() -> None:
    storylines = pd.DataFrame([("tt1", NA, "negative")], columns=["imdb_id", "unit", "portrayal"])
    with pytest.raises(ValueError, match="tt9"):
        F.select_rated(_warnings([f"tt9,{NA},A3,central,endorsed"]), storylines)


def test_the_example_is_the_most_voted_plot_theme_work_with_the_warning_central_and_endorsed() -> None:
    warnings = _warnings(
        [
            f"tt1,{NA},A3,central,endorsed",
            f"tt2,{NA},A3,central,endorsed",
            f"tt3,{NA},A3,passing,endorsed",  # passing: not a candidate
            f"tt4,{NA},A3,central,open",  # not endorsed: not a candidate
            f"tt5,{NA},A3,central,endorsed",  # genetics only a mention: not a candidate
            f"tt2,{NA},A4,central,endorsed",
            f"tt6,{NA},other,central,endorsed",  # other warnings get no example
        ]
    )
    prominence = {
        "tt1": "plot_theme",
        "tt2": "plot_theme",
        "tt3": "plot_theme",
        "tt4": "plot_theme",
        "tt5": "mention",
        "tt6": "plot_theme",
    }
    votes = {"tt1": 50, "tt2": 900, "tt3": 10_000, "tt4": 10_000, "tt5": 10_000, "tt6": 5}
    # A4 has one candidate (tt2), so it is chosen first and takes tt2; A3 then takes tt1.
    assert F.find_examples(warnings, prominence, votes) == {"A4": "tt2", "A3": "tt1"}


def test_votes_not_found_rank_last_and_ties_go_to_the_lower_id(tmp_path: Path) -> None:
    path = _write(tmp_path, "votes.tsv", ["imdb_id\tnum_votes", "tt2\t7", "tt1\tnot_found", "tt3\t7"])
    votes = F.read_votes(path)
    assert votes == {"tt1": 0, "tt2": 7, "tt3": 7}
    warnings = _warnings(
        [f"tt3,{NA},A3,central,endorsed", f"tt2,{NA},A3,central,endorsed", f"tt1,{NA},A3,central,endorsed"]
    )
    prominence = dict.fromkeys(("tt1", "tt2", "tt3"), "plot_theme")
    assert F.find_examples(warnings, prominence, votes) == {"A3": "tt2"}


def test_a_work_in_both_draws_with_different_prominence_is_an_error(tmp_path: Path) -> None:
    for name, prominence in (("trial", "plot_theme"), ("batch2", "mention")):
        (tmp_path / f"{name}.json").write_text(
            json.dumps({"works": [{"imdb_id": "tt1", "prominence": prominence}]}), encoding="utf-8"
        )
    with pytest.raises(ValueError, match="tt1"):
        F.read_prominence(tmp_path)


@pytest.mark.parametrize(
    ("row", "message"),
    [
        ("tt1,x,Z9,central,endorsed", "Z9"),
        ("tt1,x,A3,main,endorsed", "main"),
        ("tt1,x,A3,central,maybe", "maybe"),
    ],
    ids=["unknown warning", "unknown weight", "unknown stance"],
)
def test_bad_warnings_raise(tmp_path: Path, row: str, message: str) -> None:
    path = _write(tmp_path, "warnings.csv", [WARNINGS_HEADER, row])
    with pytest.raises(ValueError, match=message):
        F.read_warnings(path)


def _codings(folder: Path) -> Path:
    codings = folder / "codings"
    _write(
        codings,
        "works.csv",
        [
            WORKS_HEADER,
            "tt1,Film One,2001,full,negative",
            "tt2,Series Two,2010,full,mixed",
            "tt3,Tags,1950,tags_only,not_rated",
        ],
    )
    _write(codings, "units.csv", [UNITS_HEADER, "tt2,Arc,arc,negative", "tt2,Ep,episode,mixed"])
    _write(
        codings,
        "warnings.csv",
        [
            WARNINGS_HEADER,
            f"tt1,{NA},A3,central,endorsed",
            f"tt1,{NA},B8,central,endorsed",
            f"tt1,{NA},B8,passing,endorsed",
            f"tt1,{NA},A4,passing,endorsed",
            f"tt1,{NA},C2,central,rejected",
            "tt2,Arc,A3,central,endorsed",
            "tt2,Ep,C5,central,endorsed",
            f"tt3,{NA},A5,central,endorsed",
            f"tt3,{NA},B8,central,endorsed",
        ],
    )
    draws = folder / "draws"
    draws.mkdir()
    (draws / "trial.json").write_text(
        json.dumps(
            {
                "works": [
                    {"imdb_id": "tt1", "prominence": "plot_theme"},
                    {"imdb_id": "tt3", "prominence": "plot_theme"},
                ]
            }
        ),
        encoding="utf-8",
    )
    (draws / "batch2.json").write_text(
        json.dumps({"works": [{"imdb_id": "tt2", "prominence": "plot_theme"}]}), encoding="utf-8"
    )
    _write(folder, "votes.tsv", ["imdb_id\tnum_votes", "tt1\t100", "tt2\t5000", "tt3\tnot_found"])
    return codings


def test_run_writes_the_wheel_the_counts_and_the_readme(tmp_path: Path) -> None:
    codings = _codings(tmp_path)
    out = tmp_path / "out"
    F.run(codings=codings, draws=tmp_path / "draws", votes=tmp_path / "votes.tsv", out=out)
    assert (out / "warning_counts.csv").read_text(encoding="utf-8") == (
        "warning,fear,n_storylines,example\n"
        "A3,weapons,2,tt1\n"  # C5 has one candidate, tt2, so it takes it first
        "A4,weapons,1,none\n"  # passing only: no candidate
        "C5,defying_death,1,tt2\n"
    )
    fears = pd.read_csv(out / "fear_counts.csv", dtype=str, keep_default_na=False)
    assert fears.set_index("fear").loc["weapons", "n_storylines"] == "2"
    assert fears.set_index("fear").loc["weapons", "share"] == "0.667"  # 2 of 3 rated storylines
    svg = (out / "fear_wheel.svg").read_text(encoding="utf-8")
    assert "WEAPONS" in svg
    assert svg.count("class='pictogram'") == 1  # only the weapons fear has storylines here
    assert "Series Two (2010)" in svg
    assert "Germs made into weapons <tspan fill='#6b6b6b'>2</tspan>" in svg
    assert "Biological weapons <tspan fill='#6b6b6b'>2 (67%)</tspan>" in svg
    assert "hiding what genetics did (1 storyline)" in svg
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "3 rated storylines" in readme
    assert "2 warnings of storylines\n  not rated left out" in readme
    assert "cover-up (B8): 1 storyline" in readme
    assert "1 warning the story rejects" in readme


def test_the_small_fears_get_no_pictogram() -> None:
    assert {fear.key for fear in F.FEARS if fear.pictogram == ""} == {
        "defying_death",
        "fear_of_science",
        "other",
    }


def test_the_fears_group_the_warnings_as_the_curator_decided() -> None:
    assert F.FEAR_OF == {
        "A6": "bad_science",
        "A2": "bad_science",
        "B5": "bad_science",
        "B6": "bad_science",
        "B4": "bad_science",
        "A10": "bad_science",
        "B1": "oppression",
        "B2": "oppression",
        "B9": "oppression",
        "C3": "oppression",
        "B10": "oppression",
        "C1": "oppression",
        "B7": "oppression",
        "D1": "oppression",
        "D2": "oppression",
        "A8": "oppression",
        "A3": "weapons",
        "A4": "weapons",
        "B3": "weapons",
        "A5": "altered_nature",
        "C2": "altered_nature",
        "C4": "altered_nature",
        "A1": "creation_rebels",
        "A7": "creation_rebels",
        "A9": "creation_rebels",
        "C5": "defying_death",
        "D3": "fear_of_science",
        "other": "other",
    }


def test_a_fear_segment_is_the_sum_of_its_warnings() -> None:
    # Weapons: A3 (2) and B3 (1) of 4 storyline-warning pairs: three quarters of the circle.
    segments = F.calc_segments({"A3": 2, "B3": 1, "C5": 1})
    assert [s.fear for s in segments] == ["weapons", "defying_death"]
    weapons = segments[0]
    assert weapons.start == pytest.approx(0)
    assert weapons.end == pytest.approx(1.5 * math.pi)
    assert [(code, start, end) for code, start, end in weapons.warnings] == [
        ("A3", pytest.approx(0), pytest.approx(math.pi)),
        ("B3", pytest.approx(math.pi), pytest.approx(1.5 * math.pi)),
    ]


def test_badge_area_is_proportional_to_storylines_with_a_floor() -> None:
    # 58 * sqrt(25/100) = 29; 58 * sqrt(1/100) = 5.8, below the floor of 17.
    assert F.calc_badge_radii((100, 25, 1)) == (pytest.approx(58), pytest.approx(29), pytest.approx(17))


@pytest.mark.parametrize(
    ("items", "expected"),
    [(((10, 30), (15, 30)), [0, 30]), (((990, 30), (995, 30)), [940, 970])],
    ids=["pushed down apart", "pushed up above the bottom"],
)
def test_labels_do_not_overlap(items: tuple[tuple[float, float], ...], expected: list[float]) -> None:
    assert F.calc_label_tops(items, 0, 1000) == pytest.approx(expected)


def test_badges_at_one_angle_are_moved_apart_around_it() -> None:
    angles = F.calc_badge_angles((1.0, 1.0), (30, 30))
    needed = 2 * math.asin(70 / (2 * (212 - 30 - 12)))  # radii 30 + 30 + 10 of room, at the rim
    assert abs(angles[1] - angles[0]) >= needed - 1e-6
    assert (angles[0] + angles[1]) / 2 == pytest.approx(1.0, abs=1e-3)


@pytest.mark.parametrize(
    ("angle", "sweep"), [(0.0, "1"), (math.pi, "0")], ids=["top: clockwise", "bottom: anticlockwise"]
)
def test_ring_names_read_upright(angle: float, sweep: str) -> None:
    path = F.format_ring_names({"weapons": angle})[0]
    assert f" 0 0 {sweep} " in path


def test_bad_votes_raise(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="'many'"):
        F.read_votes(_write(tmp_path, "votes.tsv", ["imdb_id\tnum_votes", "tt1\tmany"]))
    with pytest.raises(ValueError, match="missing columns"):
        F.read_votes(_write(tmp_path, "votes2.tsv", ["imdb_id", "tt1"]))


def test_a_candidate_without_prominence_or_votes_is_an_error() -> None:
    warnings = _warnings([f"tt1,{NA},A3,central,endorsed"])
    with pytest.raises(ValueError, match="tt1"):
        F.find_examples(warnings, {}, {"tt1": 3})
    with pytest.raises(ValueError, match="tt1"):
        F.find_examples(warnings, {"tt1": "plot_theme"}, {})


def test_every_draw_in_the_folder_is_read_and_its_values_checked(tmp_path: Path) -> None:
    for name, imdb_id in (("a.json", "tt1"), ("b.json", "tt2"), ("c.json", "tt3")):
        (tmp_path / name).write_text(
            json.dumps({"works": [{"imdb_id": imdb_id, "prominence": "plot_theme"}]}), encoding="utf-8"
        )
    assert F.read_prominence(tmp_path) == {"tt1": "plot_theme", "tt2": "plot_theme", "tt3": "plot_theme"}
    (tmp_path / "d.json").write_text(
        json.dumps({"works": [{"imdb_id": "tt4", "prominence": "plot"}]}), encoding="utf-8"
    )
    with pytest.raises(ValueError, match="'plot'"):
        F.read_prominence(tmp_path)


def test_no_rated_storyline_is_an_error(tmp_path: Path) -> None:
    codings = _codings(tmp_path)
    _write(codings, "works.csv", [WORKS_HEADER, "tt3,Tags,1950,tags_only,not_rated"])
    _write(codings, "units.csv", [UNITS_HEADER])
    _write(codings, "warnings.csv", [WARNINGS_HEADER])
    with pytest.raises(ValueError, match="no storyline is rated"):
        F.run(codings=codings, draws=tmp_path / "draws", votes=tmp_path / "votes.tsv", out=tmp_path / "out")


def test_warnings_the_story_rejects_are_left_out_and_counted() -> None:
    warnings = _warnings(
        [f"tt1,{NA},A3,central,endorsed", f"tt1,{NA},C2,central,rejected", f"tt2,{NA},C2,passing,open"]
    )
    kept, n_rejected = F.select_held(warnings)
    assert list(kept["stance"]) == ["endorsed", "open"]
    assert n_rejected == 1
