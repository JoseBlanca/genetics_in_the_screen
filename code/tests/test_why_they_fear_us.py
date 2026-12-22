"""Tests of the runner of the analyses (code/why_they_fear_us.py)."""

from pathlib import Path

import pytest

import why_they_fear_us as W


def _row(run: str, rules_version: str) -> dict[str, str]:
    return {"imdb_id": "tt0", "run": run, "rules_version": rules_version}


def test_works_are_counted_by_run_and_rules_version() -> None:
    rows = [_row("b", "v2"), _row("a", "v1"), _row("b", "v2"), _row("b", "v1")]
    assert W.count_works_by_run(rows) == (
        W.RunCount(run="a", rules_version="v1", n_works=1),
        W.RunCount(run="b", rules_version="v1", n_works=1),
        W.RunCount(run="b", rules_version="v2", n_works=2),
    )


def test_a_table_without_the_run_column_is_an_error() -> None:
    with pytest.raises(ValueError, match="run"):
        W.count_works_by_run([{"imdb_id": "tt1", "rules_version": "v1"}])


def test_an_empty_works_table_is_an_error() -> None:
    with pytest.raises(ValueError, match="no works"):
        W.count_works_by_run([])


def test_the_manifest_lists_its_parts_in_a_fixed_order() -> None:
    build = W.Build(
        commit="abc123",
        code_state=W.CodeState.CHANGED,
        generated="2026-12-22T12:00:00",
        inputs=(W.InputFile(path="inputs/b.csv", sha256="22"), W.InputFile(path="inputs/a.csv", sha256="11")),
        runs=(W.RunCount(run="r1", rules_version="v1", n_works=3),),
        analyses=("zeta", "alpha"),
    )
    assert W.make_manifest(build) == {
        "analyses": ["zeta", "alpha"],
        "code": {"commit": "abc123", "state": "changed since the commit"},
        "generated": "2026-12-22T12:00:00",
        "inputs": [{"path": "inputs/a.csv", "sha256": "11"}, {"path": "inputs/b.csv", "sha256": "22"}],
        "works": {"by_run": [{"n_works": 3, "rules_version": "v1", "run": "r1"}], "n_works": 3},
    }


def test_the_index_names_the_works_and_the_analyses() -> None:
    build = W.Build(
        commit="abc123",
        code_state=W.CodeState.COMMITTED,
        generated="2026-12-22T12:00:00",
        inputs=(),
        runs=(
            W.RunCount(run="r1", rules_version="v1", n_works=98),
            W.RunCount(run="r2", rules_version="v2", n_works=94),
        ),
        analyses=("portrayal",),
    )
    index = W.format_index(build)
    assert "192 works" in index
    assert "| r1 | v1 | 98 |" in index
    assert "- `portrayal/`" in index
    assert "abc123 (as committed)" in index


def test_the_index_says_when_there_are_no_analyses_yet() -> None:
    build = W.Build(
        commit="abc123",
        code_state=W.CodeState.COMMITTED,
        generated="2026-12-22T12:00:00",
        inputs=(),
        runs=(W.RunCount(run="r1", rules_version="v1", n_works=1),),
        analyses=(),
    )
    assert "No analysis yet" in W.format_index(build)


def test_a_new_build_replaces_the_old_directory(tmp_path: Path) -> None:
    target = tmp_path / "v1"
    target.mkdir()
    (target / "stale.csv").write_text("old\n", encoding="utf-8")
    built = tmp_path / "v1.building"
    built.mkdir()
    (built / "fresh.csv").write_text("new\n", encoding="utf-8")
    W.replace_dir(built, target)
    assert sorted(p.name for p in target.iterdir()) == ["fresh.csv"]
    assert sorted(p.name for p in tmp_path.iterdir()) == ["v1"]


def test_the_first_build_creates_the_directory(tmp_path: Path) -> None:
    built = tmp_path / "v1.building"
    built.mkdir()
    (built / "fresh.csv").write_text("new\n", encoding="utf-8")
    W.replace_dir(built, tmp_path / "v1")
    assert sorted(p.name for p in (tmp_path / "v1").iterdir()) == ["fresh.csv"]


def test_the_digest_of_a_file_is_its_sha256(tmp_path: Path) -> None:
    path = tmp_path / "x.csv"
    path.write_bytes(b"abc")
    # printf abc | shasum -a 256
    assert W.calc_digest(path) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


def test_every_kept_analysis_has_its_script_and_a_name_of_its_own() -> None:
    names = [a.name for a in W.ANALYSES]
    assert len(names) == len(set(names))
    assert all((W.ROOT / a.script).is_file() for a in W.ANALYSES)
