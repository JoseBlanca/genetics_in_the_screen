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
    assert "`inputs/harm_cells.csv`" in index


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


def test_votes_are_kept_for_the_coded_works_only_sorted_with_their_date() -> None:
    rows = [
        {"imdb_id": "tt3", "num_votes": "9", "dataset_date": "2026-12-18"},
        {"imdb_id": "tt1", "num_votes": "not_found", "dataset_date": "2026-12-18"},
        {"imdb_id": "tt2", "num_votes": "4", "dataset_date": "2026-12-18"},
    ]
    votes = W.select_votes(rows, ["tt3", "tt1"], Path("v.tsv"))
    assert votes == (("tt1", "not_found", "2026-12-18"), ("tt3", "9", "2026-12-18"))
    assert W.format_votes(votes) == (
        "imdb_id\tnum_votes\tdataset_date\ntt1\tnot_found\t2026-12-18\ntt3\t9\t2026-12-18\n"
    )


@pytest.mark.parametrize(
    ("rows", "message"),
    [
        ([{"imdb_id": "tt1", "num_votes": "3", "dataset_date": "d"}], "tt9"),
        (
            [{"imdb_id": "tt1", "num_votes": "3", "dataset_date": "d"}] * 2
            + [{"imdb_id": "tt9", "num_votes": "1", "dataset_date": "d"}],
            "twice",
        ),
        ([{"imdb_id": "tt1", "num_votes": "3"}, {"imdb_id": "tt9", "num_votes": "1"}], "dataset_date"),
    ],
    ids=["a coded work without votes", "a work twice", "a missing column"],
)
def test_bad_votes_sources_raise_naming_the_file(rows: list[dict[str, str]], message: str) -> None:
    with pytest.raises(ValueError, match=message) as error:
        W.select_votes(rows, ["tt1", "tt9"], Path("source/v.tsv"))
    assert "source/v.tsv" in str(error.value)


def test_an_analysis_command_passes_its_inputs_inside_the_build() -> None:
    analysis = W.Analysis(
        name="fears", script=Path("code/a.py"), inputs=(("--draws", "draws"), ("--votes", "votes.tsv"))
    )
    assert W.make_command(analysis, Path("/b/inputs/codings"), Path("/b")) == (
        "uv",
        "run",
        "code/a.py",
        "--codings",
        "/b/inputs/codings",
        "--draws",
        "/b/inputs/draws",
        "--votes",
        "/b/inputs/votes.tsv",
        "--out",
        "/b/fears",
    )


def test_the_extra_inputs_of_an_analysis_are_inputs_the_runner_writes() -> None:
    written = {
        W.DRAWS_DIR,
        W.VOTES_FILE,
        W.POPULATION_FILE,
        W.NGRAM_FILE,
        W.MEDICINE_FILE,
        W.NATURE_FILE,
        W.RESEARCH_FILE,
        W.HARMS_FILE,
        W.CELLS_FILE,
        W.ARMIES_FILE,
        W.CHANGED_FILE,
        W.PARTS_FILE,
        W.CARE_FILE,
        W.INTENTIONS_FILE,
    }
    assert all(path in written for analysis in W.ANALYSES for _, path in analysis.inputs)
    assert all(path in written for table in W.STORYLINE_TABLES for _, path in table.inputs)


def test_the_population_snapshot_has_one_row_per_entry_with_the_fields_the_analyses_read() -> None:
    entries = [
        {
            "imdb_id": "tt2",
            "type": "episode",
            "year": 1999,
            "documentary": "no",
            "scope": {"groups": ["genetics", "eugenics"], "prominence": "plot_theme"},
            "episode": {"series_imdb_id": "tt9"},
            "themes": {"values": ["cloning", "mutants"]},
        },
        {
            "imdb_id": "tt1",
            "type": "film",
            "year": 1950,
            "documentary": "yes",
            "episode": "not_applicable",
            "scope": {"groups": [], "prominence": "not_applicable"},
            "themes": "pending",
        },
    ]
    assert W.format_population(W.make_population(entries)) == (
        "imdb_id,type,year,documentary,groups,prominence,series_imdb_id,themes\n"
        "tt1,film,1950,yes,,not_applicable,not_applicable,pending\n"
        "tt2,episode,1999,no,genetics|eugenics,plot_theme,tt9,cloning|mutants\n"
    )


def test_an_analysis_that_does_not_read_the_codings_is_not_given_them() -> None:
    themes = next(analysis for analysis in W.ANALYSES if analysis.name == "themes")
    assert W.make_command(themes, Path("/b/inputs/codings"), Path("/b")) == (
        "uv",
        "run",
        "code/analysis/themes_over_time.py",
        "--population",
        "/b/inputs/population.csv",
        "--out",
        "/b/themes",
    )


def test_an_entry_without_a_proper_scope_or_series_raises_naming_it() -> None:
    entry = {
        "imdb_id": "tt7",
        "type": "episode",
        "year": 2000,
        "documentary": "no",
        "episode": "not_applicable",
        "scope": {"groups": ["genetics"], "prominence": "plot_theme"},
        "themes": {"values": []},
    }
    with pytest.raises(ValueError, match="tt7"):
        W.make_population([entry])
    with pytest.raises(TypeError, match="tt8"):
        W.make_population([{**entry, "imdb_id": "tt8", "type": "film", "scope": "pending"}])


def test_the_topics_in_books_and_films_get_the_population_and_the_shares() -> None:
    books = next(analysis for analysis in W.ANALYSES if analysis.name == "books_and_films")
    assert W.make_command(books, Path("/b/inputs/codings"), Path("/b")) == (
        "uv",
        "run",
        "code/analysis/topics_books_films.py",
        "--population",
        "/b/inputs/population.csv",
        "--shares",
        "/b/inputs/ngram.csv",
        "--out",
        "/b/books_and_films",
    )


def test_the_fields_get_the_codings_and_the_medical_works() -> None:
    fields = next(analysis for analysis in W.ANALYSES if analysis.name == "fields")
    assert W.make_command(fields, Path("/b/inputs/codings"), Path("/b")) == (
        "uv",
        "run",
        "code/analysis/field_portrayal.py",
        "--codings",
        "/b/inputs/codings",
        "--medicine",
        "/b/inputs/medicine.csv",
        "--nature",
        "/b/inputs/nature.csv",
        "--out",
        "/b/fields",
    )


def test_the_research_faults_get_the_storylines_of_research_only() -> None:
    faults = next(analysis for analysis in W.ANALYSES if analysis.name == "research_faults")
    assert W.make_command(faults, Path("/b/inputs/codings"), Path("/b")) == (
        "uv",
        "run",
        "code/analysis/research_faults.py",
        "--storylines",
        "/b/inputs/research_storylines.csv",
        "--out",
        "/b/research_faults",
    )


@pytest.mark.parametrize(
    ("script", "file"),
    [("research_storylines.py", "research_storylines.csv"), ("story_harms.py", "story_harms.csv")],
)
def test_the_tables_of_storylines_are_made_from_the_codings_of_the_build(script: str, file: str) -> None:
    paths = Path("/c/codings"), Path("/b/inputs/codings"), Path("/b")
    table = next(table for table in W.STORYLINE_TABLES if table.script == script)
    assert W.make_storylines_command(table, *paths) == (
        "uv",
        "run",
        f"code/{script}",
        "--tables",
        "/b/inputs/codings",
        "--codings",
        "/c/codings",
        "--medicine",
        "/b/inputs/medicine.csv",
        "--out",
        f"/b/inputs/{file}",
    )


def test_each_table_of_storylines_is_made_by_its_script() -> None:
    assert [(table.script, table.file) for table in W.STORYLINE_TABLES] == [
        ("research_storylines.py", "research_storylines.csv"),
        ("story_harms.py", "story_harms.csv"),
        ("harm_cells.py", "harm_cells.csv"),
        ("practitioner_intentions.py", "practitioner_intentions.csv"),
    ]


def test_the_table_of_the_cells_gets_the_naturalists_works_too() -> None:
    table = next(table for table in W.STORYLINE_TABLES if table.script == "harm_cells.py")
    command = W.make_storylines_command(table, Path("/c/codings"), Path("/b/inputs/codings"), Path("/b"))
    assert command[-8:] == (
        "--medicine",
        "/b/inputs/medicine.csv",
        "--nature",
        "/b/inputs/nature.csv",
        "--changed-beings",
        "/b/inputs/changed_beings.csv",
        "--out",
        "/b/inputs/harm_cells.csv",
    )


def test_the_analyses_of_what_scientists_do_get_whom_the_acts_change() -> None:
    assert W.make_parts_command(Path("/c/codings"), Path("/b")) == (
        "uv",
        "run",
        "code/changed_beings.py",
        "--codings",
        "/c/codings",
        "--decisions",
        "/b/inputs/changed_beings.csv",
        "--out",
        "/b/inputs/act_parts.csv",
    )
    for extra in (("--parts", "act_parts.csv"), ("--care", "genetic_care.csv")):
        given = {analysis.name for analysis in W.ANALYSES if extra in analysis.inputs}
        assert given == {"deeds", "creation"}


def test_the_harm_and_problems_get_the_table_of_the_cells_only() -> None:
    analysis = next(analysis for analysis in W.ANALYSES if analysis.name == "harm_problems")
    assert W.make_command(analysis, Path("/b/inputs/codings"), Path("/b")) == (
        "uv",
        "run",
        "code/analysis/harm_problems.py",
        "--cells",
        "/b/inputs/harm_cells.csv",
        "--out",
        "/b/harm_problems",
    )


def test_the_intentions_get_the_people_and_the_cells() -> None:
    table = next(table for table in W.STORYLINE_TABLES if table.script == "practitioner_intentions.py")
    command = W.make_storylines_command(table, Path("/c/codings"), Path("/b/inputs/codings"), Path("/b"))
    assert command[-6:] == (
        "--nature",
        "/b/inputs/nature.csv",
        "--armies",
        "/b/inputs/army_stances.csv",
        "--out",
        "/b/inputs/practitioner_intentions.csv",
    )
    analysis = next(analysis for analysis in W.ANALYSES if analysis.name == "intentions")
    assert W.make_command(analysis, Path("/b/inputs/codings"), Path("/b"))[2:] == (
        "code/analysis/intention_outcome.py",
        "--people",
        "/b/inputs/practitioner_intentions.csv",
        "--cells",
        "/b/inputs/harm_cells.csv",
        "--out",
        "/b/intentions",
    )


def test_the_harms_get_the_harms_of_the_stories_only() -> None:
    harms = next(analysis for analysis in W.ANALYSES if analysis.name == "harms")
    assert W.make_command(harms, Path("/b/inputs/codings"), Path("/b")) == (
        "uv",
        "run",
        "code/analysis/field_harms.py",
        "--harms",
        "/b/inputs/story_harms.csv",
        "--out",
        "/b/harms",
    )
