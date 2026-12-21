"""Tests of the weighted shares (code/analysis/weighted_shares.py)."""

import json
from pathlib import Path

import pytest

import weighted_shares as W


def _make_draw(**chances: float) -> str:
    return json.dumps(
        {"works": [{"imdb_id": imdb_id, "inclusion_probability": p} for imdb_id, p in chances.items()]}
    )


def test_the_chances_are_read_from_the_draw() -> None:
    assert W.parse_chances(_make_draw(tt1=1.0, tt2=0.0452)) == {"tt1": 1.0, "tt2": 0.0452}


@pytest.mark.parametrize("chance", [0.0, 1.5])
def test_a_chance_outside_zero_to_one_is_an_error(chance: float) -> None:
    with pytest.raises(ValueError, match="tt2"):
        W.parse_chances(_make_draw(tt1=1.0, tt2=chance))


def test_a_work_drawn_twice_is_an_error() -> None:
    with pytest.raises(ValueError, match="twice.*tt1"):
        W.parse_chances(_make_draw(tt1=1.0, tt2=0.5).replace("tt2", "tt1"))


def test_a_work_drawn_with_a_small_chance_weighs_more() -> None:
    values = {"tt1": frozenset({"negative"}), "tt2": frozenset({"positive"}), "tt3": frozenset({"negative"})}
    rows = W.calc_shares("portrayal", values, {"tt1": 1.0, "tt2": 0.25, "tt3": 0.5, "tt9": 0.1})
    # weights 1, 4 and 2: negative 3 of 7, positive 4 of 7
    assert [(row.value, row.n_works, row.n_asked) for row in rows] == [("negative", 2, 3), ("positive", 1, 3)]
    assert [row.share for row in rows] == pytest.approx([2 / 3, 1 / 3])
    assert [row.weighted_share for row in rows] == pytest.approx([3 / 7, 4 / 7])


def test_a_work_with_no_value_counts_among_those_asked() -> None:
    (row,) = W.calc_shares("w", {"tt1": frozenset({"B8"}), "tt2": frozenset()}, {"tt1": 1.0, "tt2": 0.25})
    assert (row.n_works, row.n_asked, row.weighted_share) == (1, 2, pytest.approx(0.2))


def test_a_work_not_in_the_draw_is_an_error() -> None:
    with pytest.raises(ValueError, match="tt7"):
        W.calc_shares("w", {"tt7": frozenset({"B8"})}, {"tt1": 1.0})


def test_works_not_asked_are_left_out() -> None:
    rows = [{"imdb_id": "tt1", "portrayal": "mixed"}, {"imdb_id": "tt2", "portrayal": "not_rated"}]
    assert W.select_asked(rows, "portrayal", {"mixed", "not_rated"}, {"not_rated"}) == {"tt1": {"mixed"}}


def test_an_unknown_value_or_a_work_twice_is_an_error() -> None:
    row = {"imdb_id": "tt1", "portrayal": "mixd"}
    with pytest.raises(ValueError, match="tt1.*mixd"):
        W.select_asked([row], "portrayal", {"mixed"}, set())
    with pytest.raises(ValueError, match="twice.*tt1"):
        W.select_asked([row, row], "portrayal", {"mixd"}, set())


@pytest.mark.parametrize(("imdb_id", "code"), [("tt9", "A1"), ("tt1", "E1"), ("tt1", "")])
def test_a_warning_of_no_known_work_or_code_is_an_error(imdb_id: str, code: str) -> None:
    with pytest.raises(ValueError, match="unknown"):
        W.get_warnings([{"imdb_id": "tt1"}], [{"imdb_id": imdb_id, "warning": code}])


def test_a_work_has_each_warning_and_family_once() -> None:
    works = [{"imdb_id": "tt1"}, {"imdb_id": "tt2"}]
    rows = [{"imdb_id": "tt1", "warning": code} for code in ("A1", "A1", "A10", "other")]
    warnings = W.get_warnings(works, rows)
    assert warnings == {"tt1": {"A1", "A10", "other"}, "tt2": frozenset()}
    assert W.get_families(warnings) == {"tt1": {"A", "other"}, "tt2": frozenset()}


def test_the_table_written(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    files = {
        "works.csv": "imdb_id,overall_portrayal,intervention_outcome\n"
        "tt1,negative,mixed\ntt2,positive,not_applicable\ntt3,not_rated,not_rated\n",
        "warnings.csv": "imdb_id,warning\ntt2,B8\n",
        "tension.csv": "imdb_id,what_makes_us\ntt1,nature\ntt2,none\ntt3,not_applicable\n",
        "draw.json": _make_draw(tt1=1.0, tt2=0.25, tt3=0.2, tt4=0.5),
    }
    for name, text in files.items():
        (tmp_path / name).write_text(text, encoding="utf-8")
    paths = {"codings": ".", "tension": "tension.csv", "draw": "draw.json", "out": "out.csv"}
    arguments = [part for option, name in paths.items() for part in (f"--{option}", str(tmp_path / name))]
    monkeypatch.setattr("sys.argv", ["weighted_shares.py", *arguments])
    W.main()
    # weights 1, 4 and 5
    assert (tmp_path / "out.csv").read_text(encoding="utf-8") == (
        "question,value,n_works,n_asked,share,weighted_share\n"
        "overall_portrayal,negative,1,2,0.500,0.200\n"
        "overall_portrayal,positive,1,2,0.500,0.800\n"
        "intervention_outcome,mixed,1,1,1.000,1.000\n"
        "what_makes_us,nature,1,1,1.000,1.000\n"
        "warning_family,B,1,3,0.333,0.400\n"
        "warning,B8,1,3,0.333,0.400\n"
    )
