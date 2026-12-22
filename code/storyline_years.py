"""The year of each storyline of a series coded in units: the earliest year among its episodes' dossiers
(the curator, 2026-12-22: date a storyline by its earliest episode), else the series' first year.

A unit's episodes: in `works/codings/<id>/storylines.json` when the coding has one (series split by the
split step), else in the series enrichment's table "The genetic stories", in the row whose kind names
the unit (`arc "Label"`) or whose story names it. An episode's year: the title line of its dossier in
`works/dossiers/episodes/<id>.md` ("# V "Red Rain" (S2E1, 2011)"). A unit with no dated episode takes the
series' year from its entry, and the row says so (`source`).

Reads the codings tables' `units.csv`, the coding store, the dossiers and the entries. Writes one CSV.
Run: uv run code/storyline_years.py --units FILE --out FILE
"""

import argparse
import csv
import io
import json
import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CODINGS = ROOT / "works" / "codings"
DOSSIERS = ROOT / "works" / "dossiers"
ENTRIES = ROOT / "works" / "entries"
STORIES_HEADING = "## The genetic stories"
_YEAR = re.compile(r"\((?:[^()]*?,\s*)?(\d{4})\)\s*$")  # "(S2E1, 2011)" or "(2006)" at the end of the title
_ID = re.compile(r"tt\d+")
STORY_AND_KIND = 2  # a table row names the story in its first cell and its kind in the second


class Source(StrEnum):
    """Where a storyline's year comes from."""

    EPISODES = "episodes"
    SERIES_START = "series_start"


@dataclass(frozen=True, slots=True, kw_only=True)
class YearRow:
    imdb_id: str
    unit: str
    year: int
    source: Source


def parse_dossier_year(line: str) -> int | None:
    """The year at the end of an episode dossier's title line, or None when it gives none."""
    match = _YEAR.search(line)
    return int(match[1]) if match else None


def find_episodes(text: str, label: str) -> tuple[str, ...]:
    """The episode ids of the enrichment table's rows that name the unit, in order of first mention."""
    if STORIES_HEADING not in text:
        msg = f"no table {STORIES_HEADING!r} in the enrichment"
        raise ValueError(msg)
    section = text.split(STORIES_HEADING, 1)[1].split("\n## ", 1)[0]
    ids: list[str] = []
    for line in section.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < STORY_AND_KIND or set(cells[0]) <= {"-", " "}:
            continue
        if f'"{label}"' in cells[1] or label.lower() in cells[0].lower():
            ids += [i for i in _ID.findall(line) if i not in ids]
    return tuple(ids)


def date_unit(episodes: Iterable[str], years: Mapping[str, int], series_year: int) -> tuple[int, Source]:
    """The earliest year among the episodes that have one, else the series' year."""
    known = [years[episode] for episode in episodes if episode in years]
    return (min(known), Source.EPISODES) if known else (series_year, Source.SERIES_START)


def format_years(rows: Iterable[YearRow]) -> str:
    """The CSV text, sorted by work and unit; labels with commas or quotes are quoted."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(("imdb_id", "unit", "year", "source"))
    for row in sorted(rows, key=lambda row: (row.imdb_id, row.unit)):
        writer.writerow((row.imdb_id, row.unit, row.year, str(row.source)))
    return buffer.getvalue()


# ---- reading ----


def _read_unit_episodes(imdb_id: str, labels: Sequence[str]) -> dict[str, tuple[str, ...]]:
    stored = CODINGS / imdb_id / "storylines.json"
    if stored.exists():
        with stored.open(encoding="utf-8") as handle:
            data = json.load(handle)
        storylines = data["storylines"] if isinstance(data, dict) else data
        by_label = {s["label"]: tuple(s.get("episodes", [])) for s in storylines}
        return {label: by_label.get(label, ()) for label in labels}
    text = (DOSSIERS / f"{imdb_id}.enrichment.md").read_text(encoding="utf-8")
    return {label: find_episodes(text, label) for label in labels}


def _read_dossier_year(episode: str) -> int | None:
    path = DOSSIERS / "episodes" / f"{episode}.md"
    if not path.exists():
        return None
    with path.open(encoding="utf-8") as handle:
        return parse_dossier_year(handle.readline())


def _read_series_year(imdb_id: str) -> int:
    with (ENTRIES / f"{imdb_id}.json").open(encoding="utf-8") as handle:
        return int(json.load(handle)["year"])


def make_rows(units: pd.DataFrame) -> list[YearRow]:
    """A row per unit of units.csv (imdb_id, unit)."""
    rows = []
    for imdb_id, group in units.groupby("imdb_id", sort=True):
        labels = [str(label) for label in group["unit"]]
        episodes = _read_unit_episodes(str(imdb_id), labels)
        years = {
            e: y
            for e in {e for ids in episodes.values() for e in ids}
            if (y := _read_dossier_year(e)) is not None
        }
        series_year = _read_series_year(str(imdb_id))
        for label in labels:
            year, source = date_unit(episodes[label], years, series_year)
            rows.append(YearRow(imdb_id=str(imdb_id), unit=label, year=year, source=source))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--units", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    units = pd.read_csv(args.units, dtype=str, keep_default_na=False)
    rows = make_rows(units)
    args.out.write_text(format_years(rows), encoding="utf-8")
    by_source = {str(source): sum(row.source is source for row in rows) for source in Source}
    print(f"storyline years: {len(rows)} units; {by_source}")


if __name__ == "__main__":
    main()
