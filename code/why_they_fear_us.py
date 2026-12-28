"""Build results/why_they_fear_us/v1/ again from the settled codings: every analysis kept, at once.

Exploration is free (scratch scripts in `runs/explore/<topic>/`); an analysis worth keeping becomes a
module with a test, is reviewed, and is added to `ANALYSES` below, so that every run regenerates it
(the curator, 2026-12-22). A run after a new batch overwrites v1; the manifest and git keep the earlier
states, and a v2 starts only when an analysis changes meaning or the curator freezes a version.

Reads:
- `works/codings/<id>/` (the settled codings), turned into tables by `code/codings_tables.py`;
- the draws' `works.json` (each work's inclusion probability in its draw, the works each draw left out);
- the IMDb votes (`source_data/success/imdb_ratings.tsv`), for the examples some analyses name;
- `works/entries/*.json` (every entry, coded or not), for the analyses of the whole database;
- the topics' words in Google Books (`source_data/ngram/shares.csv`), for the topics in books and in films;
- the medical works' lists and settled codings (`code/medical_portrayals.py` says which), and the naturalists'
  (`code/nature_portrayals.py`), to compare fields.

Writes, into a new folder that replaces OUT only when every step has run:
- `inputs/codings/*.csv`: the codings tables every analysis reads (a snapshot), with `storyline_years.csv`
  (the year of each storyline of a series coded in units, `code/storyline_years.py`);
- `inputs/draws/<draw>.json`: copies of the draws;
- `inputs/votes.tsv`: the coded works' IMDb votes;
- `inputs/population.csv`: every entry's type, year, documentary flag, scope, series and thematic tags;
- `inputs/ngram.csv`: a copy of the words' yearly shares;
- `inputs/medicine.csv`: how each listed medical work portrays the activity it was listed for;
- `inputs/nature.csv`: how each work of the naturalists' list portrays the study of nature;
- `inputs/research_storylines.csv`: what may go against each storyline of research, medical or genetic
  (`code/research_storylines.py`);
- `inputs/story_harms.csv`: the harms each story shows, of genetics, treating and medical research
  (`code/story_harms.py`);
- `inputs/harm_cells.csv`: the kinds of harm and the problems of each story, in seeking and in applying knowledge
  (`code/harm_cells.py`);
- `inputs/changed_beings.csv`: a copy of who was really changed, read where the coding does not say;
- `inputs/act_parts.csv`: what each act that changes is to those it affects, made by `code/changed_beings.py`;
- `inputs/genetic_care.csv`: a copy of what each genetic care by a practitioner does, read by hand;
- `inputs/army_stances.csv`: a copy of whether the armies of the stories defend or invade, read in the plots;
- `inputs/practitioner_intentions.csv`: what each practitioner means and how the work of the field turns out
  (`code/practitioner_intentions.py`);
- `<analysis>/`: one folder per analysis in `ANALYSES`;
- `manifest.json`: the code's commit, the inputs' sha256, the works by run and rules version, the analyses;
- `README.md`: the index.

Running it twice on the same codings gives the same bytes, except the time in `manifest.json` and
`README.md`.

Run: uv run code/why_they_fear_us.py [--codings DIR] [--out DIR]
"""

import argparse
import csv
import datetime
import hashlib
import json
import logging
import shutil
import subprocess
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import cast

ROOT = Path(__file__).resolve().parent.parent
CODINGS = ROOT / "works" / "codings"
OUT = ROOT / "results" / "why_they_fear_us" / "v1"
# The draws of the coded works: the trial (seed 20261216) and batches 2 to 6 (seeds in their works.json).
DRAWS = {
    "trial": ROOT / "runs" / "archive" / "codification_trial100" / "works.json",
    "batch2": ROOT / "runs" / "codification" / "batch2" / "works.json",
    "batch3": ROOT / "runs" / "codification" / "batch3" / "works.json",
    "batch4": ROOT / "runs" / "codification" / "batch4" / "works.json",
    "batch5": ROOT / "runs" / "codification" / "batch5" / "works.json",
    "batch6": ROOT / "runs" / "codification" / "batch6" / "works.json",
}
# IMDb votes (source_data/success/, collected by code/collect_success.py); the coded works' rows are
# copied into the inputs, as `votes.tsv`.
VOTES = ROOT / "source_data" / "success" / "imdb_ratings.tsv"
VOTES_COLUMNS = ("imdb_id", "num_votes", "dataset_date")
# The yearly shares of the topics' words in Google Books, collected by code/collect_ngram.py.
NGRAM = ROOT / "source_data" / "ngram" / "shares.csv"
# Whether the armies of the stories defend or invade, where the plot tells it (read by a session, 2026-12-28).
ARMIES = ROOT / "source_data" / "army_stances.csv"
# Whether those affected by a change were changed themselves, where the coding does not say (read by a session, 2026-12-28).
CHANGED_BEINGS = ROOT / "source_data" / "changed_beings.csv"
# What each genetic care by a practitioner does to the being (read twice from the dossiers, 2026-12-28).
GENETIC_CARE = ROOT / "source_data" / "genetic_care.csv"
# Inside the build's inputs/:
DRAWS_DIR, VOTES_FILE, POPULATION_FILE, NGRAM_FILE = "draws", "votes.tsv", "population.csv", "ngram.csv"
MEDICINE_FILE, RESEARCH_FILE, HARMS_FILE = "medicine.csv", "research_storylines.csv", "story_harms.csv"
NATURE_FILE, CELLS_FILE = "nature.csv", "harm_cells.csv"
ARMIES_FILE, INTENTIONS_FILE = "army_stances.csv", "practitioner_intentions.csv"
CHANGED_FILE, PARTS_FILE = "changed_beings.csv", "act_parts.csv"
CARE_FILE = "genetic_care.csv"
ENTRIES = ROOT / "works" / "entries"
POPULATION_COLUMNS = (
    "imdb_id",
    "type",
    "year",
    "documentary",
    "groups",
    "prominence",
    "series_imdb_id",
    "themes",
)
SUBPROCESS_TIMEOUT = 600  # seconds; the slowest step, the codings tables, takes a few seconds

log = logging.getLogger(__name__)


class Codings(StrEnum):
    """Whether an analysis reads the codings tables (and is given `--codings`)."""

    READ = "read"
    NOT_READ = "not read"


@dataclass(frozen=True, slots=True)
class Analysis:
    """One kept analysis: a script that takes `--out DIR`, `--codings DIR` when it reads them, and for each of
    `inputs` (flag, path inside the build's `inputs/`) that flag with that path."""

    name: str
    script: Path
    codings: Codings = Codings.READ
    inputs: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True, slots=True)
class StorylineTable:
    """A script of `code/` that makes a table of the storylines, the table, and the inputs it takes besides the
    codings and the medical works (flag, path inside the build's `inputs/`)."""

    script: str
    file: str
    inputs: tuple[tuple[str, str], ...] = ()


STORYLINE_TABLES = (
    StorylineTable(script="research_storylines.py", file=RESEARCH_FILE),
    StorylineTable(script="story_harms.py", file=HARMS_FILE),
    StorylineTable(
        script="harm_cells.py",
        file=CELLS_FILE,
        inputs=(("--nature", NATURE_FILE), ("--changed-beings", CHANGED_FILE)),
    ),
    StorylineTable(
        script="practitioner_intentions.py",
        file=INTENTIONS_FILE,
        inputs=(("--nature", NATURE_FILE), ("--armies", ARMIES_FILE)),
    ),
)

# The analyses every run regenerates, in order. Added one at a time, each reviewed (the curator, 2026-12-22).
ANALYSES: tuple[Analysis, ...] = (
    # How the storylines portray genetics, with a ring of some negative (the curator, 2026-12-22).
    Analysis(name="portrayal", script=Path("code/analysis/storyline_portrayal.py")),
    # What the storylines fear: the fears, their warnings, examples (the curator, 2026-12-22).
    Analysis(
        name="fears",
        script=Path("code/analysis/fear_wheel.py"),
        inputs=(("--draws", DRAWS_DIR), ("--votes", VOTES_FILE)),
    ),
    # Nature or not, what the storylines bear out by period; provisional (the curator, 2026-12-22).
    Analysis(name="nature", script=Path("code/analysis/nature_by_period.py")),
    # Which good the stories side with in each moral tension (the curator, 2026-12-22).
    Analysis(name="tensions", script=Path("code/analysis/tension_sides.py")),
    # The goods the stories show violated by someone, a pie (the curator, 2026-12-22).
    Analysis(name="violations", script=Path("code/analysis/violation_pie.py")),
    # Themes of the whole database over time, with events (the curator, 2026-12-22).
    Analysis(
        name="themes",
        script=Path("code/analysis/themes_over_time.py"),
        codings=Codings.NOT_READ,
        inputs=(("--population", POPULATION_FILE),),
    ),
    # The topics in US books, in fiction books and in the whole database, over time (the curator, 2026-12-23).
    Analysis(
        name="books_and_films",
        script=Path("code/analysis/topics_books_films.py"),
        codings=Codings.NOT_READ,
        inputs=(("--population", POPULATION_FILE), ("--shares", NGRAM_FILE)),
    ),
    # Scientists as heroes or villains, by what they do to a being, its cost and its aim (the curator, 2026-12-25).
    Analysis(
        name="deeds",
        script=Path("code/analysis/scientist_deeds.py"),
        inputs=(("--parts", PARTS_FILE), ("--care", CARE_FILE)),
    ),
    # Scientists as heroes or villains, by who they work for and where they stand (the curator, 2026-12-25).
    Analysis(name="institutions", script=Path("code/analysis/scientist_institutions.py")),
    # Whether creating life is shown worse whoever the scientist works for (the curator, 2026-12-25).
    Analysis(
        name="creation",
        script=Path("code/analysis/scientist_creation.py"),
        inputs=(("--parts", PARTS_FILE), ("--care", CARE_FILE)),
    ),
    # The portrayal of the study of nature, treating, medical research and genetics (the curator, 2026-12-27).
    Analysis(
        name="fields",
        script=Path("code/analysis/field_portrayal.py"),
        inputs=(("--medicine", MEDICINE_FILE), ("--nature", NATURE_FILE)),
    ),
    # Medical and genetics research by consent, harm, aim and benefit (the curator, 2026-12-27).
    Analysis(
        name="research_faults",
        script=Path("code/analysis/research_faults.py"),
        codings=Codings.NOT_READ,
        inputs=(("--storylines", RESEARCH_FILE),),
    ),
    # The kinds of harm shown in genetics, in treating and in medical research (the curator, 2026-12-27).
    Analysis(
        name="harms",
        script=Path("code/analysis/field_harms.py"),
        codings=Codings.NOT_READ,
        inputs=(("--harms", HARMS_FILE),),
    ),
    # Harm, sought or not, and problems in seeking and in applying knowledge (the curator, 2026-12-28).
    Analysis(
        name="harm_problems",
        script=Path("code/analysis/harm_problems.py"),
        codings=Codings.NOT_READ,
        inputs=(("--cells", CELLS_FILE),),
    ),
    # How the work of each field turns out by what its practitioners mean (the curator, 2026-12-28).
    Analysis(
        name="intentions",
        script=Path("code/analysis/intention_outcome.py"),
        codings=Codings.NOT_READ,
        inputs=(("--people", INTENTIONS_FILE), ("--cells", CELLS_FILE)),
    ),
)


class CodeState(StrEnum):
    COMMITTED = "as committed"
    CHANGED = "changed since the commit"


@dataclass(frozen=True, slots=True)
class RunCount:
    run: str
    rules_version: str
    n_works: int


@dataclass(frozen=True, slots=True)
class InputFile:
    path: str
    sha256: str


def count_works_by_run(works: Iterable[Mapping[str, str]]) -> tuple[RunCount, ...]:
    """The works of the codings table, by codification run and rules version, sorted by both."""
    counts: Counter[tuple[str, str]] = Counter()
    for row in works:
        for column in ("run", "rules_version"):
            if column not in row:
                msg = f"works table: no column {column!r} in the row of {row.get('imdb_id', '?')}"
                raise ValueError(msg)
        counts[row["run"], row["rules_version"]] += 1
    if not counts:
        msg = "works table: no works"
        raise ValueError(msg)
    return tuple(
        RunCount(run=run, rules_version=version, n_works=n) for (run, version), n in sorted(counts.items())
    )


@dataclass(frozen=True, slots=True, kw_only=True)
class Build:
    """What one build was made from."""

    commit: str
    code_state: CodeState
    generated: str
    inputs: tuple[InputFile, ...]
    runs: tuple[RunCount, ...]
    analyses: tuple[str, ...]


def make_manifest(build: Build) -> dict[str, object]:
    """The manifest of a build: inputs sorted by path, runs as given (already sorted)."""
    return {
        "analyses": list(build.analyses),
        "code": {"commit": build.commit, "state": build.code_state.value},
        "generated": build.generated,
        "inputs": [{"path": f.path, "sha256": f.sha256} for f in sorted(build.inputs, key=lambda f: f.path)],
        "works": {
            "by_run": [
                {"n_works": r.n_works, "rules_version": r.rules_version, "run": r.run} for r in build.runs
            ],
            "n_works": sum(r.n_works for r in build.runs),
        },
    }


def format_index(build: Build) -> str:
    """The README of a build, for the curator."""
    built_from = (
        f"Built {build.generated} by `uv run code/why_they_fear_us.py` from the code at {build.commit} "
        f"({build.code_state.value}). Do not edit: the next run replaces this folder."
    )
    where = (
        "The tables every analysis reads are in `inputs/codings/`, the draws in `inputs/draws/`, the coded works' "
        "IMDb votes (with the date they were taken) in `inputs/votes.tsv`, every entry of the database in "
        "`inputs/population.csv`, the topics' words in Google Books in `inputs/ngram.csv`, the medical works (coded apart; a few are also among the works above) in `inputs/medicine.csv`, the naturalists' works (also coded apart; a few are also in the other tables) in `inputs/nature.csv`, the storylines of research in `inputs/research_storylines.csv`, the harms of each story in `inputs/story_harms.csv`, their kinds and the problems in seeking and in applying knowledge in `inputs/harm_cells.csv` (whom the acts that change really change in `inputs/act_parts.csv`, with what was read where the coding does not say in `inputs/changed_beings.csv`; what each genetic care carried out by a practitioner does in `inputs/genetic_care.csv`), what the practitioners mean in `inputs/practitioner_intentions.csv` (their armies in `inputs/army_stances.csv`); `manifest.json` has the sha256 of each."
    )
    lines = [
        "# Why they fear us: v1",
        "",
        built_from,
        "",
        f"## The works: {sum(r.n_works for r in build.runs)} works",
        "",
        "| run | rules version | works |",
        "|---|---|---|",
        *(f"| {r.run} | {r.rules_version} | {r.n_works} |" for r in build.runs),
        "",
        where,
        "",
        "## The analyses",
        "",
    ]
    lines += [f"- `{name}/`" for name in build.analyses] or ["No analysis yet."]
    return "\n".join(lines) + "\n"


def replace_dir(built: Path, target: Path) -> None:
    """Put the finished build in place of the old one."""
    old = target.with_name(target.name + ".old")
    if old.exists():
        shutil.rmtree(old)
    if target.exists():
        target.rename(old)
    built.rename(target)
    if old.exists():
        shutil.rmtree(old)


def calc_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _run_command(args: Sequence[str]) -> str:
    result = subprocess.run(
        list(args), cwd=ROOT, capture_output=True, text=True, check=True, timeout=SUBPROCESS_TIMEOUT
    )
    return result.stdout


def _get_code_state() -> tuple[str, CodeState]:
    commit = _run_command(["git", "rev-parse", "--short", "HEAD"]).strip()
    changed = _run_command(["git", "status", "--porcelain", "--", "code"]).strip()
    return commit, CodeState.CHANGED if changed else CodeState.COMMITTED


def select_votes(
    rows: Sequence[Mapping[str, str]], imdb_ids: Iterable[str], path: Path
) -> tuple[tuple[str, str, str], ...]:
    """(imdb_id, num_votes, dataset_date) of the given works, sorted. A missing column, a work listed
    twice or a given work with no row is an error naming `path`."""
    missing_columns = [c for c in VOTES_COLUMNS if rows and c not in rows[0]]
    if missing_columns:
        msg = f"{path}: missing columns {missing_columns}"
        raise ValueError(msg)
    twice = sorted(i for i, n in Counter(row["imdb_id"] for row in rows).items() if n > 1)
    if twice:
        msg = f"{path}: works listed twice: {twice}"
        raise ValueError(msg)
    votes = {row["imdb_id"]: (row["num_votes"], row["dataset_date"]) for row in rows}
    missing = sorted(set(imdb_ids) - set(votes))
    if missing:
        msg = f"{path}: works with no IMDb votes row: {missing}"
        raise ValueError(msg)
    return tuple((imdb_id, *votes[imdb_id]) for imdb_id in sorted(set(imdb_ids)))


def format_votes(votes: Iterable[tuple[str, str, str]]) -> str:
    return "\t".join(VOTES_COLUMNS) + "\n" + "".join("\t".join(row) + "\n" for row in votes)


def make_command(analysis: Analysis, tables: Path, built: Path) -> tuple[str, ...]:
    """The command that runs an analysis on a build: its codings tables, its extra inputs, its folder."""
    codings = ("--codings", str(tables)) if analysis.codings is Codings.READ else ()
    extra = (part for flag, path in analysis.inputs for part in (flag, str(built / "inputs" / path)))
    return ("uv", "run", str(analysis.script), *codings, *extra, "--out", str(built / analysis.name))


def make_parts_command(codings: Path, built: Path) -> tuple[str, ...]:
    """The command of the script that says whom the acts that change really change."""
    inputs = built / "inputs"
    decisions, out = str(inputs / CHANGED_FILE), str(inputs / PARTS_FILE)
    script = ("uv", "run", "code/changed_beings.py")
    return (*script, "--codings", str(codings), "--decisions", decisions, "--out", out)


def make_storylines_command(
    table: StorylineTable, codings: Path, tables: Path, built: Path
) -> tuple[str, ...]:
    """The command of the script that makes a table of the storylines, of genetics, medicine and nature."""
    inputs = built / "inputs"
    extra = (part for flag, path in table.inputs for part in (flag, str(inputs / path)))
    return (
        "uv",
        "run",
        f"code/{table.script}",
        "--tables",
        str(tables),
        "--codings",
        str(codings),
        "--medicine",
        str(inputs / MEDICINE_FILE),
        *extra,
        "--out",
        str(inputs / table.file),
    )


def _get_series(entry: Mapping[str, object]) -> str:
    """An episode's series id; `not_applicable` for a film or a series (their `episode` says so)."""
    if entry["type"] != "episode":
        return "not_applicable"
    episode = entry["episode"]
    if not isinstance(episode, Mapping) or "series_imdb_id" not in episode:
        msg = f"entry {entry['imdb_id']}: an episode without its series"
        raise ValueError(msg)
    return str(episode["series_imdb_id"])


def make_population(entries: Iterable[Mapping[str, object]]) -> tuple[tuple[str, ...], ...]:
    """One row per entry (POPULATION_COLUMNS), sorted by id: the fields the analyses of the whole
    database read. Lists are joined with `|`; tags still pending stay `pending`. An entry whose scope
    is not yet set, or an episode without its series, is an error naming the entry."""
    rows = []
    for entry in entries:
        scope, themes = entry["scope"], entry["themes"]
        if not isinstance(scope, Mapping):
            msg = f"entry {entry['imdb_id']}: scope {scope!r} is not set"
            raise TypeError(msg)
        groups = cast("list[str]", scope["groups"])  # the schema: scope.groups is a list of strings
        tags = cast("list[str]", themes["values"]) if isinstance(themes, Mapping) else None  # schema: a list
        rows.append(
            (
                str(entry["imdb_id"]),
                str(entry["type"]),
                str(entry["year"]),
                str(entry["documentary"]),
                "|".join(groups),
                str(scope["prominence"]),
                _get_series(entry),
                "|".join(tags) if tags is not None else str(themes),
            )
        )
    return tuple(sorted(rows))


def format_population(rows: Iterable[Sequence[str]]) -> str:
    return ",".join(POPULATION_COLUMNS) + "\n" + "".join(",".join(row) + "\n" for row in rows)


def _read_entries(folder: Path) -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []
    for path in sorted(folder.glob("*.json")):
        with path.open(encoding="utf-8") as handle:
            entries.append(cast("dict[str, object]", json.load(handle)))  # an entry is a JSON object (schema)
    return entries


def _read_votes(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def _read_works(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _build(codings: Path, built: Path) -> None:
    tables = built / "inputs" / "codings"
    _run_command(["uv", "run", "code/codings_tables.py", "--codings", str(codings), "--out", str(tables)])
    _run_command(
        [
            "uv",
            "run",
            "code/storyline_years.py",
            "--units",
            str(tables / "units.csv"),
            "--out",
            str(tables / "storyline_years.csv"),
        ]
    )
    draws = built / "inputs" / DRAWS_DIR
    draws.mkdir(parents=True)
    for name, path in DRAWS.items():
        shutil.copyfile(path, draws / f"{name}.json")
    works = _read_works(tables / "works.csv")
    (built / "inputs" / VOTES_FILE).write_text(
        format_votes(select_votes(_read_votes(VOTES), {w["imdb_id"] for w in works}, VOTES)), encoding="utf-8"
    )
    (built / "inputs" / POPULATION_FILE).write_text(
        format_population(make_population(_read_entries(ENTRIES))), encoding="utf-8"
    )
    shutil.copyfile(NGRAM, built / "inputs" / NGRAM_FILE)
    shutil.copyfile(ARMIES, built / "inputs" / ARMIES_FILE)
    shutil.copyfile(CHANGED_BEINGS, built / "inputs" / CHANGED_FILE)
    shutil.copyfile(GENETIC_CARE, built / "inputs" / CARE_FILE)
    _run_command(make_parts_command(codings, built))
    _run_command(["uv", "run", "code/medical_portrayals.py", "--out", str(built / "inputs" / MEDICINE_FILE)])
    _run_command(["uv", "run", "code/nature_portrayals.py", "--out", str(built / "inputs" / NATURE_FILE)])
    for table in STORYLINE_TABLES:
        _run_command(make_storylines_command(table, codings, tables, built))
    for analysis in ANALYSES:
        log.info("analysis %s", analysis.name)
        _run_command(make_command(analysis, tables, built))
    commit, code_state = _get_code_state()
    inputs = tuple(
        InputFile(path=str(f.relative_to(built)), sha256=calc_digest(f))
        for f in sorted((built / "inputs").rglob("*.*"))
    )
    build = Build(
        commit=commit,
        code_state=code_state,
        generated=datetime.datetime.now().replace(microsecond=0).isoformat(),
        inputs=inputs,
        runs=count_works_by_run(works),
        analyses=tuple(a.name for a in ANALYSES),
    )
    (built / "manifest.json").write_text(
        json.dumps(make_manifest(build), ensure_ascii=False, sort_keys=True, indent=1) + "\n",
        encoding="utf-8",
    )
    (built / "README.md").write_text(format_index(build), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--codings", type=Path, default=CODINGS)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    built = args.out.with_name(args.out.name + ".building")
    if built.exists():
        shutil.rmtree(built)  # left by a run that failed
    built.mkdir(parents=True)
    _build(args.codings.resolve(), built)
    replace_dir(built, args.out)
    print(f"built {args.out.relative_to(ROOT)}: {len(ANALYSES)} analyses")


if __name__ == "__main__":
    main()
