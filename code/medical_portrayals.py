"""The table of how each listed medical work portrays the activity it was listed for.

A work of the practitioners' list is judged by its treating of patients (`medical`), one of the
scientists' list by its research (`medical_research`); a work in both lists has a row in each (the
curator, 2026-12-25; `runs/medical/decisions.md`, decision 8). Every listed work has its row: one whose
settled coding does not have that activity driving the story is `not_driving`, one never coded, because
no field drives it, is `not_coded`.

Reads the two lists (`runs/medical/research/lists.json`) and the settled codings (`runs/shared/codings/<id>/`:
`derived.json`, `meta.json`). Writes one CSV: activity, imdb_id, title, portrayal, other_activity (whether
the other of the two activities drives the story too; the work is not judged by it here), run, rules_version.

Run: uv run code/medical_portrayals.py --out FILE [--lists FILE] [--codings DIR]
"""

import argparse
import csv
import json
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import astuple, dataclass, fields
from pathlib import Path
from typing import cast

ROOT = Path(__file__).resolve().parent.parent
LISTS = ROOT / "runs" / "medical" / "research" / "lists.json"
CODINGS = ROOT / "runs" / "shared" / "codings"

NOT_DRIVING, NOT_CODED, NA = "not_driving", "not_coded", "not_applicable"
_PORTRAYALS = frozenset({"positive", "neutral", "mixed", "negative"})
# Each list, the activity its works are judged by and the field of the shared sheets that codes it.
_ACTIVITIES = (("practitioners", "treating", "medical"), ("scientists", "research", "medical_research"))
_FIELDS = frozenset(field for _, _, field in _ACTIVITIES)
# The text filed under these ids was another work's, and that work was the one read, chosen and coded (the
# curator, 2026-12-26; runs/shared/run_i/doubts.md). lists.json still has the first ids and their titles.
_REPLACED = frozendict(
    {
        "tt0884193": ("tt0479697", "Lee Dae-ro Can't Die"),
        "tt0508899": ("tt0096783", "Alien Nation (pilot of the series)"),
    }
)
# Listed, but the scope check found no field that drives them (runs/shared/run_h/session_notes.md; the last one
# is of the naturalists' list, read by code/nature_portrayals.py: runs/shared/run_k/doubts.md).
_NO_FIELD = frozenset({"tt0032390", "tt0421672", "tt0348551", "tt0057328"})
# Coded before the rules were corrected: their `medical` joins treating and research
# (runs/shared/sheets/CHANGES.md, section 6).
_TRIAL_RUNS = frozenset({"runs/shared/run_a", "runs/shared/run_b"})


@dataclass(frozen=True, slots=True, kw_only=True)
class Listed:
    activity: str
    field: str
    imdb_id: str
    title: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Row:
    activity: str
    imdb_id: str
    title: str
    portrayal: str
    other_activity: str
    run: str
    rules_version: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Coding:
    """The settled coding of a work: how it portrays each field that drives it."""

    portrayals: frozendict[str, str]
    run: str
    rules_version: str


def read_lists(path: Path) -> tuple[Listed, ...]:
    """The listed works, each with the activity it was listed for. A work twice in a list raises."""
    with path.open(encoding="utf-8") as handle:
        lists = cast("Mapping[str, Sequence[Mapping[str, str]]]", json.load(handle))  # the lists' format
    listed: list[Listed] = []
    for name, activity, field in _ACTIVITIES:
        works = [_REPLACED.get(work["imdb_id"], (work["imdb_id"], work["title"])) for work in lists[name]]
        twice = sorted(imdb_id for imdb_id, n in Counter(imdb_id for imdb_id, _ in works).items() if n > 1)
        if twice:
            msg = f"{path}: {name}: works listed twice: {twice}"
            raise ValueError(msg)
        listed += [Listed(activity=activity, field=field, imdb_id=i, title=title) for i, title in works]
    return tuple(listed)


def _read_object(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8") as handle:
        return cast("dict[str, object]", json.load(handle))  # a settled file is a JSON object


def _read_portrayals(path: Path) -> frozendict[str, str]:
    by_field = cast("list[Mapping[str, str]]", _read_object(path)["by_field"])  # one object per driving field
    portrayals: dict[str, str] = {}
    for entry in by_field:
        field, value = entry["field"], entry["portrayal"]
        if field in portrayals:
            msg = f"{path}: {field} twice"
            raise ValueError(msg)
        if value not in _PORTRAYALS:
            msg = f"{path}: portrayal of {field} {value!r} not in {sorted(_PORTRAYALS)}"
            raise ValueError(msg)
        portrayals[field] = value
    return frozendict(portrayals)


def read_codings(listed: Iterable[Listed], codings: Path) -> frozendict[str, Coding]:
    """The settled coding of each listed work, by id; the works no field drives have none. Any other listed
    work without one, or with one of the trial, raises."""
    found = {}
    for imdb_id in sorted({work.imdb_id for work in listed}):
        folder = codings / imdb_id
        if not folder.is_dir():
            if imdb_id in _NO_FIELD:
                continue
            msg = f"{imdb_id}: listed, but not in {codings}"
            raise ValueError(msg)
        meta = _read_object(folder / "meta.json")
        run = str(meta["run"])
        if run in _TRIAL_RUNS:
            msg = f"{folder / 'meta.json'}: a coding of the trial, {run}, before treating and research were apart"
            raise ValueError(msg)
        found[imdb_id] = Coding(
            portrayals=_read_portrayals(folder / "derived.json"),
            run=run,
            rules_version=str(meta["rules_version"]),
        )
    return frozendict(found)


def _make_row(work: Listed, codings: Mapping[str, Coding]) -> Row:
    portrayal, other_activity, run, rules_version = NOT_CODED, NA, NA, NA
    if work.imdb_id in codings:
        coding = codings[work.imdb_id]
        portrayal = coding.portrayals.get(work.field, NOT_DRIVING)
        other_activity = "yes" if (_FIELDS - {work.field}) & coding.portrayals.keys() else "no"
        run, rules_version = coding.run, coding.rules_version
    return Row(
        activity=work.activity,
        imdb_id=work.imdb_id,
        title=work.title,
        portrayal=portrayal,
        other_activity=other_activity,
        run=run,
        rules_version=rules_version,
    )


def make_rows(listed: Iterable[Listed], codings: Mapping[str, Coding]) -> tuple[Row, ...]:
    """One row per work and list, sorted by activity and work; a listed work with no coding is `not_coded`."""
    return tuple(
        sorted((_make_row(work, codings) for work in listed), key=lambda row: (row.activity, row.imdb_id))
    )


def write_rows(rows: Sequence[Row], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow([field.name for field in fields(Row)])
        writer.writerows(astuple(row) for row in rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--lists", type=Path, default=LISTS)
    parser.add_argument("--codings", type=Path, default=CODINGS)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    listed = read_lists(args.lists)
    rows = make_rows(listed, read_codings(listed, args.codings))
    write_rows(rows, args.out)
    print(f"{len(rows)} rows: {dict(sorted(Counter((r.activity, r.portrayal) for r in rows).items()))}")


if __name__ == "__main__":
    main()
