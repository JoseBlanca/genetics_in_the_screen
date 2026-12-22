"""How the storylines portray genetics: a pie of positive, neutral, mixed and negative inside a
ring of positive, neutral and some negative (mixed and negative together).

The storyline is the unit (the curator, 2026-12-21): a film, an episode or a series not split into
units is one storyline, with its whole-entry portrayal (`works.csv`); a series coded in units gives
one storyline per unit (`units.csv`), and its whole-entry value is not counted. Works not rated
(tags only) are counted apart. Plain counts, not weighted by the draws.

Reads `works.csv` and `units.csv` of the codings tables, and writes to the output folder:

- `portrayal.svg`: the pie and its ring;
- `portrayal_counts.csv`, `portrayal_ring_counts.csv`: storylines by value and by ring group;
- `storylines.csv`: each storyline and its portrayal, sorted by work and unit;
- `README.md`: what the numbers count and the decisions they rest on.

Run: uv run code/analysis/storyline_portrayal.py --codings DIR --out DIR
"""

import argparse
from collections.abc import Sequence
from pathlib import Path

import pandas as pd

import pilot_pies as P

_WHOLE_WORK = "not_applicable"  # the unit of a storyline that is a whole work
_NO_SHARE = "not_applicable"  # the share of a value left out of the chart
_WORKS_COLUMNS = ("imdb_id", "track", "overall_portrayal")
_UNITS_COLUMNS = ("imdb_id", "unit", "overall_portrayal")
_NOT_RATED = "not_rated"
_LEFT_OUT = P.PORTRAYAL_LEFT_OUT
_FULL, _TAGS_ONLY = "full", "tags_only"
# The ring (the curator, 2026-12-22): mixed and negative together as some negative. The same
# groups as the pilot's outcome ring, but its own constant, so that changing one leaves the other.
_RING = (
    ("positive", ("positive",)),
    ("neutral", ("neutral",)),
    ("some_negative", ("mixed", "negative")),
)
_RING_LABELS = {"positive": "Positive", "neutral": "Neutral", "some_negative": "Some negative"}
_RING_COLOURS = {"positive": "#008300", "neutral": "#8a8984", "some_negative": "#e34948"}

type Counts = tuple[tuple[str, int], ...]


def _read_table(
    path: Path, columns: Sequence[str], key: Sequence[str], allowed: Sequence[str]
) -> pd.DataFrame:
    """Every cell as written (sentinels stay strings); one row per key; portrayal in `allowed`."""
    table = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in columns if column not in table.columns]
    if missing:
        msg = f"{path}: missing columns {missing}"
        raise ValueError(msg)
    table = table[list(columns)]
    duplicated = table[table.duplicated(list(key))]
    if not duplicated.empty:
        msg = f"{path}: listed twice: {duplicated[list(key)].to_numpy().tolist()}"
        raise ValueError(msg)
    bad = table[~table["overall_portrayal"].isin(allowed)]
    if not bad.empty:
        first = bad.iloc[0]
        where = ", ".join(f"{column} {first[column]}" for column in key)
        msg = f"{path}: {where}: overall_portrayal {first['overall_portrayal']!r} not in {list(allowed)}"
        raise ValueError(msg)
    return table


def read_works(path: Path) -> pd.DataFrame:
    """works.csv: one row per work; a work is not rated exactly when its track is tags only."""
    works = _read_table(path, _WORKS_COLUMNS, ("imdb_id",), (*P.PORTRAYAL_SLICES, *_LEFT_OUT))
    for track, rated, wrong in ((_FULL, False, "but not rated"), (_TAGS_ONLY, True, "but rated")):
        bad = works[(works["track"] == track) & ((works["overall_portrayal"] != _NOT_RATED) == rated)]
        if not bad.empty:
            msg = f"{path}: work {bad.iloc[0]['imdb_id']}: track {track} {wrong}"
            raise ValueError(msg)
    return works[["imdb_id", "overall_portrayal"]]


def read_units(path: Path) -> pd.DataFrame:
    """units.csv: one row per unit of a series; every unit is rated."""
    return _read_table(path, _UNITS_COLUMNS, ("imdb_id", "unit"), P.PORTRAYAL_SLICES)


def make_storylines(works: pd.DataFrame, units: pd.DataFrame) -> pd.DataFrame:
    """One row per storyline (imdb_id, unit, portrayal), sorted: a work's units if it has any, else
    the work itself with unit `not_applicable`."""
    unknown = sorted(set(units["imdb_id"]) - set(works["imdb_id"]))
    if unknown:
        msg = f"units of works not in works.csv: {unknown}"
        raise ValueError(msg)
    not_rated = set(works.loc[works["overall_portrayal"] == _NOT_RATED, "imdb_id"])
    unrated_with_units = sorted(set(units["imdb_id"]) & not_rated)
    if unrated_with_units:
        msg = f"works not rated but with rated units: {unrated_with_units}"
        raise ValueError(msg)
    whole = works[~works["imdb_id"].isin(set(units["imdb_id"]))].assign(unit=_WHOLE_WORK)
    storylines = pd.concat([whole, units], ignore_index=True)
    storylines = storylines.rename(columns={"overall_portrayal": "portrayal"})[
        ["imdb_id", "unit", "portrayal"]
    ]
    return storylines.sort_values(["imdb_id", "unit"], ignore_index=True)


def count_storylines(storylines: pd.DataFrame) -> tuple[Counts, Counts]:
    """Storylines by portrayal, in slice order, and the ones left out (works not rated)."""
    counted, left_out = P.count_values(storylines["portrayal"], P.PORTRAYAL_SLICES, _LEFT_OUT)
    if not sum(count for _, count in counted):
        msg = f"no storyline is rated: {len(storylines)} storylines, all {_NOT_RATED}"
        raise ValueError(msg)
    return counted, left_out


def count_ring(counted: Counts) -> Counts:
    """Storylines by group of the ring."""
    return P.count_groups(counted, _RING)


def _format_works(n_works: int) -> str:
    return f"{n_works} work" if n_works == 1 else f"{n_works} works"


def format_readme(*, n_storylines: int, n_works: int, n_not_rated: int, n_series: int, n_units: int) -> str:
    """The README of the analysis folder: what it counts and the decisions it rests on."""
    return (
        "\n".join(
            [
                "# How the storylines portray genetics",
                "",
                "Written by `code/analysis/storyline_portrayal.py`; do not edit. The inputs, their runs and rules",
                "versions are in `../README.md` and `../manifest.json`.",
                "",
                (
                    f"- {n_storylines} storylines in {_format_works(n_works)}; "
                    f"{_format_works(n_not_rated)} not rated (tags only) left out."
                ),
                "- The storyline is the unit (the curator, 2026-12-21): a film, an episode or a series not split",
                "  into units is one storyline, with its whole-entry portrayal; a series coded in units gives one",
                f"  storyline per unit. Here {n_series} series coded in units counted by their {n_units} units; their",
                "  whole-entry values are not counted.",
                "- A storyline is a coded unit, not a storyline of the scope check: a series the coders did not",
                "  split counts once, even where the scope check lists several storylines in it (the split step",
                "  is still pending).",
                "- The ring puts mixed and negative together as some negative (the curator, 2026-12-22).",
                "- Plain counts, not weighted by the draws (how to combine the two draws is not decided).",
                "",
                "Files: `portrayal.svg`; `portrayal_counts.csv` and `portrayal_ring_counts.csv` (storylines by",
                "value and by ring group; the not-rated row counts works, each one storyline); `storylines.csv`.",
            ]
        )
        + "\n"
    )


def write_counts(path: Path, counted: Sequence[tuple[str, int]], left_out: Sequence[tuple[str, int]]) -> None:
    """Counts with their shares of the storylines in the chart; values left out have no share."""
    total = sum(count for _, count in counted)
    rows = [
        {"value": value, "n_storylines": count, "share": f"{count / total:.3f}", "in_chart": "yes"}
        for value, count in counted
    ]
    rows += [
        {"value": value, "n_storylines": count, "share": _NO_SHARE, "in_chart": "no"}
        for value, count in left_out
    ]
    pd.DataFrame(rows).to_csv(path, index=False, lineterminator="\n")


def run(codings: Path, out: Path) -> None:
    """Read the tables, count the storylines and write the pie, the counts and the README."""
    units = read_units(codings / "units.csv")
    storylines = make_storylines(read_works(codings / "works.csv"), units)
    counted, left_out = count_storylines(storylines)
    rated = storylines[storylines["portrayal"] != _NOT_RATED]
    n_not_rated = int((storylines["portrayal"] == _NOT_RATED).sum())
    subtitle = f"{len(rated)} storylines in {_format_works(rated['imdb_id'].nunique())}"
    if n_not_rated:
        subtitle += f"; left out: {_format_works(n_not_rated)} not rated (tags only)"
    out.mkdir(parents=True, exist_ok=True)
    svg = P.format_two_ring_svg(
        title="How does the storyline see genetics?",
        subtitle=subtitle,
        counted=counted,
        groups=_RING,
        labels=P.PORTRAYAL_LABELS,
        colours=P.PORTRAYAL_COLOURS,
        group_labels=_RING_LABELS,
        group_colours=_RING_COLOURS,
    )
    (out / "portrayal.svg").write_text(svg, encoding="utf-8")
    write_counts(out / "portrayal_counts.csv", counted, left_out)
    write_counts(out / "portrayal_ring_counts.csv", count_ring(counted), left_out)
    storylines.to_csv(out / "storylines.csv", index=False, lineterminator="\n")
    readme = format_readme(
        n_storylines=len(rated),
        n_works=rated["imdb_id"].nunique(),
        n_not_rated=n_not_rated,
        n_series=units["imdb_id"].nunique(),
        n_units=len(units),
    )
    (out / "README.md").write_text(readme, encoding="utf-8")
    print(f"storylines: {dict(counted)}; left out {dict(left_out)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.codings, args.out)


if __name__ == "__main__":
    main()
