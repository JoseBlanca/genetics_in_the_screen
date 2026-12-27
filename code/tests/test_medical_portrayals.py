"""Tests of the table of the medical works' portrayals (code/medical_portrayals.py)."""

import json
from pathlib import Path

import pytest

import medical_portrayals as M


def _write_coding(
    codings: Path, imdb_id: str, portrayals: dict[str, str], run: str = "runs/shared/run_h"
) -> None:
    folder = codings / imdb_id
    folder.mkdir(parents=True)
    by_field = [{"field": field, "portrayal": value} for field, value in portrayals.items()]
    (folder / "derived.json").write_text(json.dumps({"by_field": by_field}), encoding="utf-8")
    (folder / "meta.json").write_text(json.dumps({"run": run, "rules_version": "v1"}), encoding="utf-8")


def _write_lists(tmp_path: Path, practitioners: list[str], scientists: list[str]) -> Path:
    path = tmp_path / "lists.json"
    lists = {
        "practitioners": [{"imdb_id": i, "title": f"T {i}"} for i in practitioners],
        "scientists": [{"imdb_id": i, "title": f"T {i}"} for i in scientists],
    }
    path.write_text(json.dumps(lists), encoding="utf-8")
    return path


def _make_rows(tmp_path: Path, practitioners: list[str], scientists: list[str]) -> tuple[M.Row, ...]:
    listed = M.read_lists(_write_lists(tmp_path, practitioners, scientists))
    return M.make_rows(listed, M.read_codings(listed, tmp_path / "c"))


def test_a_work_in_both_lists_is_judged_in_each_by_that_activity(tmp_path: Path) -> None:
    _write_coding(
        tmp_path / "c", "tt1", {"genetic": "mixed", "medical": "positive", "medical_research": "negative"}
    )
    rows = _make_rows(tmp_path, ["tt1"], ["tt1"])
    assert [(r.activity, r.imdb_id, r.portrayal) for r in rows] == [
        ("research", "tt1", "negative"),
        ("treating", "tt1", "positive"),
    ]


def test_a_work_its_activity_does_not_drive_is_kept_with_its_reason(tmp_path: Path) -> None:
    _write_coding(tmp_path / "c", "tt1", {"medical": "positive"})
    rows = _make_rows(tmp_path, [], ["tt1"])
    assert [(r.activity, r.portrayal, r.other_activity) for r in rows] == [("research", "not_driving", "yes")]


@pytest.mark.parametrize("imdb_id", ["tt0032390", "tt0348551", "tt0421672"])
def test_a_listed_work_no_field_drives_is_not_coded(tmp_path: Path, imdb_id: str) -> None:
    (tmp_path / "c").mkdir()
    rows = _make_rows(tmp_path, [imdb_id], [])
    assert [(r.portrayal, r.other_activity, r.run) for r in rows] == [
        ("not_coded", "not_applicable", "not_applicable")
    ]


def test_any_other_listed_work_without_a_coding_raises(tmp_path: Path) -> None:
    (tmp_path / "c").mkdir()
    with pytest.raises(ValueError, match="tt5"):
        _make_rows(tmp_path, ["tt5"], [])


@pytest.mark.parametrize(
    ("listed", "coded", "title"),
    [
        ("tt0884193", "tt0479697", "Lee Dae-ro Can't Die"),
        ("tt0508899", "tt0096783", "Alien Nation (pilot of the series)"),
    ],
)
def test_a_misfiled_work_gets_the_id_and_the_title_of_the_one_coded(
    tmp_path: Path, listed: str, coded: str, title: str
) -> None:
    _write_coding(tmp_path / "c", coded, {"medical": "neutral"})
    rows = _make_rows(tmp_path, [listed], [])
    assert [(r.imdb_id, r.title, r.portrayal) for r in rows] == [(coded, title, "neutral")]


def test_a_misfiled_work_listed_beside_the_one_coded_raises(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="tt0479697"):
        M.read_lists(_write_lists(tmp_path, ["tt0884193", "tt0479697"], []))


@pytest.mark.parametrize("run", ["runs/shared/run_a", "runs/shared/run_b"])
def test_a_trial_coding_raises(tmp_path: Path, run: str) -> None:
    _write_coding(tmp_path / "c", "tt1", {"medical": "positive"}, run=run)
    with pytest.raises(ValueError, match=rf"tt1.*{run}"):
        _make_rows(tmp_path, ["tt1"], [])


def test_a_later_run_is_accepted(tmp_path: Path) -> None:
    _write_coding(tmp_path / "c", "tt1", {"medical": "positive"}, run="runs/shared/run_k")
    assert [r.run for r in _make_rows(tmp_path, ["tt1"], [])] == ["runs/shared/run_k"]


@pytest.mark.parametrize("value", ["positive", "neutral", "mixed", "negative"])
def test_the_four_portrayals_are_kept_as_coded(tmp_path: Path, value: str) -> None:
    _write_coding(tmp_path / "c", "tt1", {"medical": value})
    assert [r.portrayal for r in _make_rows(tmp_path, ["tt1"], [])] == [value]


def test_an_unknown_portrayal_and_a_field_twice_raise_naming_the_file(tmp_path: Path) -> None:
    _write_coding(tmp_path / "c", "tt2", {"medical": "good"})
    with pytest.raises(ValueError, match=r"tt2/derived\.json.*good"):
        _make_rows(tmp_path, ["tt2"], [])
    twice = [{"field": "medical", "portrayal": "mixed"}, {"field": "medical", "portrayal": "mixed"}]
    (tmp_path / "c" / "tt2" / "derived.json").write_text(json.dumps({"by_field": twice}), encoding="utf-8")
    with pytest.raises(ValueError, match=r"tt2/derived\.json.*twice"):
        _make_rows(tmp_path, ["tt2"], [])


def test_rows_are_sorted_by_activity_and_work(tmp_path: Path) -> None:
    for imdb_id in ("tt1", "tt2", "tt3"):
        _write_coding(tmp_path / "c", imdb_id, {"medical": "mixed", "medical_research": "mixed"})
    rows = _make_rows(tmp_path, ["tt3", "tt1"], ["tt2"])
    assert [(r.activity, r.imdb_id) for r in rows] == [
        ("research", "tt2"),
        ("treating", "tt1"),
        ("treating", "tt3"),
    ]


def test_a_work_twice_in_a_list_raises(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match=r"practitioners.*tt1"):
        M.read_lists(_write_lists(tmp_path, ["tt1", "tt1"], []))


def test_the_table_is_written_with_its_columns(tmp_path: Path) -> None:
    row = M.Row(
        activity="treating",
        imdb_id="tt1",
        title="A, B",
        portrayal="mixed",
        other_activity="no",
        run="r",
        rules_version="v",
    )
    M.write_rows((row,), tmp_path / "t.csv")
    assert (tmp_path / "t.csv").read_text(encoding="utf-8") == (
        'activity,imdb_id,title,portrayal,other_activity,run,rules_version\ntreating,tt1,"A, B",mixed,no,r,v\n'
    )
