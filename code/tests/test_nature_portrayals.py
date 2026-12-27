"""Tests of the table of the naturalists' works (code/nature_portrayals.py)."""

import json
from pathlib import Path

import pytest

import medical_portrayals as M
import nature_portrayals as N


def _write_coding(codings: Path, imdb_id: str, portrayals: dict[str, str]) -> None:
    folder = codings / imdb_id
    folder.mkdir(parents=True)
    by_field = [{"field": field, "portrayal": value} for field, value in portrayals.items()]
    (folder / "derived.json").write_text(json.dumps({"by_field": by_field}), encoding="utf-8")
    (folder / "meta.json").write_text(json.dumps({"run": "run_k", "rules_version": "v1"}), encoding="utf-8")


def _write_list(tmp_path: Path, ids: list[str]) -> Path:
    path = tmp_path / "lists.json"
    path.write_text(
        json.dumps({"naturalists": [{"imdb_id": i, "title": f"T {i}"} for i in ids]}), encoding="utf-8"
    )
    return path


def test_each_work_is_judged_by_its_study_of_nature_and_none_is_dropped(tmp_path: Path) -> None:
    codings = tmp_path / "c"
    _write_coding(codings, "tt1", {"nature_study": "positive", "medical_research": "negative"})
    _write_coding(codings, "tt2", {"nature_study": "mixed", "genetic": "negative"})
    _write_coding(codings, "tt3", {"veterinary": "positive"})
    # tt0057328: listed, and no field drives it
    listed = N.read_list(_write_list(tmp_path, ["tt3", "tt2", "tt1", "tt0057328"]))
    settled = M.read_codings(listed, codings)
    rows = M.make_rows(listed, settled)
    assert [(r.activity, r.imdb_id, r.portrayal, r.other_activity) for r in rows] == [
        ("nature", "tt0057328", "not_coded", "not_applicable"),
        ("nature", "tt1", "positive", "yes"),
        ("nature", "tt2", "mixed", "no"),
        ("nature", "tt3", "not_driving", "no"),
    ]
    N.write_table(rows, settled, tmp_path / "nature.csv")
    assert (tmp_path / "nature.csv").read_text(encoding="utf-8") == (
        "activity,imdb_id,title,portrayal,other_activity,run,rules_version,genetics\n"
        "nature,tt0057328,T tt0057328,not_coded,not_applicable,not_applicable,not_applicable,not_coded\n"
        "nature,tt1,T tt1,positive,yes,run_k,v1,not_driving\n"
        "nature,tt2,T tt2,mixed,no,run_k,v1,negative\n"
        "nature,tt3,T tt3,not_driving,no,run_k,v1,not_driving\n"
    )


def test_a_work_twice_in_the_list_raises(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="tt1"):
        N.read_list(_write_list(tmp_path, ["tt1", "tt1"]))
