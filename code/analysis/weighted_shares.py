"""The shares of the pilot's descriptive results, in the sample and weighted to the corpus.

The pilot works were drawn with unequal chances, so their plain shares describe the sample. Weighted by
1/p, `p` being each work's chance of being drawn, they describe the works that could be drawn, each series
counted once (the curator, 2026-12-20: percentages weighted, with the plain counts beside them). Reads:

- `results/codings/works.csv`: the portrayal and the outcome of the intervention;
- `results/pilot_descriptive/tension_works.csv`, from `code/analysis/pilot_pies.py`: what makes us;
- `results/codings/warnings.csv`: the warnings;
- `runs/archive/codification_trial100/works.json`: `p` (works.md beside it rounds it to two decimals).

Writes `results/pilot_descriptive/weighted_shares.csv`: for each question and value, the works, the works
asked, the plain share and the weighted share. A work can give several warnings, so those shares add up
to more than 1.

Run: uv run code/analysis/weighted_shares.py [--codings DIR] [--tension FILE] [--draw FILE] [--out FILE]
"""

import argparse
import csv
import json
import re
from collections import Counter
from collections.abc import Mapping, Sequence
from collections.abc import Set as AbstractSet
from dataclasses import dataclass
from pathlib import Path

from pilot_pies import InterventionOutcome, Portrayal, WhatMakesUs

ROOT = Path(__file__).resolve().parents[2]
DESCRIPTIVE = ROOT / "results" / "pilot_descriptive"

NOT_ASKED = frozenset({"not_rated", "not_applicable"})
NO_TENSION = NOT_ASKED | {"none"}  # the pie of what makes us leaves these works out too
NO_FAMILY = "other"  # a warning that is none of the list's
WARNING_CODE = re.compile(r"[A-D]\d+|other")


@dataclass(frozen=True, slots=True, kw_only=True)
class ShareRow:
    question: str
    value: str
    n_works: int
    n_asked: int
    share: float
    weighted_share: float


def parse_chances(text: str) -> frozendict[str, float]:
    """Each drawn work's chance of being drawn, from the JSON of the draw."""
    works = json.loads(text)["works"]
    chances = {work["imdb_id"]: float(work["inclusion_probability"]) for work in works}
    _check_once([work["imdb_id"] for work in works], "the draw")
    bad = {imdb_id: p for imdb_id, p in chances.items() if not 0 < p <= 1}
    if bad:
        msg = f"the draw: chances outside (0, 1]: {bad}"
        raise ValueError(msg)
    return frozendict(chances)


def _check_once(imdb_ids: Sequence[str], table: str) -> None:
    repeated = sorted(imdb_id for imdb_id, n_rows in Counter(imdb_ids).items() if n_rows > 1)
    if repeated:
        msg = f"{table}: works listed twice: {repeated}"
        raise ValueError(msg)


def calc_shares(
    question: str, values: Mapping[str, AbstractSet[str]], chances: Mapping[str, float]
) -> tuple[ShareRow, ...]:
    """`values`: the values of each work asked, none for a work that has none. The commonest first."""
    missing = sorted(values.keys() - chances.keys())
    if missing:
        msg = f"{question}: works not in the table of the draw: {missing}"
        raise ValueError(msg)
    works = sorted(values)
    total = sum(1 / chances[work] for work in works)
    rows = []
    for value in {value for found in values.values() for value in found}:
        having = [work for work in works if value in values[work]]
        rows.append(
            ShareRow(
                question=question,
                value=value,
                n_works=len(having),
                n_asked=len(works),
                share=len(having) / len(works),
                weighted_share=sum(1 / chances[work] for work in having) / total,
            )
        )
    return tuple(sorted(rows, key=lambda row: (-row.n_works, row.value)))


def select_asked(
    rows: Sequence[Mapping[str, str]], column: str, allowed: AbstractSet[str], left_out: AbstractSet[str]
) -> frozendict[str, frozenset[str]]:
    _check_once([row["imdb_id"] for row in rows], column)
    for row in rows:
        if row[column] not in allowed:
            msg = f"work {row['imdb_id']}: {column} {row[column]!r} not in {sorted(allowed)}"
            raise ValueError(msg)
    return frozendict(
        {row["imdb_id"]: frozenset({row[column]}) for row in rows if row[column] not in left_out}
    )


def get_warnings(
    works: Sequence[Mapping[str, str]], warnings: Sequence[Mapping[str, str]]
) -> frozendict[str, frozenset[str]]:
    """The warnings of each work, those with none included."""
    found: dict[str, set[str]] = {row["imdb_id"]: set() for row in works}
    for row in warnings:
        if row["imdb_id"] not in found or not WARNING_CODE.fullmatch(row["warning"]):
            msg = f"warnings: unknown work or warning: {row['imdb_id']} {row['warning']!r}"
            raise ValueError(msg)
        found[row["imdb_id"]].add(row["warning"])
    return frozendict({imdb_id: frozenset(codes) for imdb_id, codes in found.items()})


def get_families(warnings: Mapping[str, AbstractSet[str]]) -> frozendict[str, frozenset[str]]:
    """The letters of the warnings of each work (A to D in the sheet)."""
    return frozendict(
        {
            imdb_id: frozenset(code if code == NO_FAMILY else code[0] for code in codes)
            for imdb_id, codes in warnings.items()
        }
    )


def _read_rows(path: Path) -> tuple[dict[str, str], ...]:
    with path.open(encoding="utf-8", newline="") as file:
        return tuple(
            {column: str(cell) for column, cell in row.items()} for row in csv.DictReader(file, restval="")
        )


def _write_shares(path: Path, rows: Sequence[ShareRow]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["question", "value", "n_works", "n_asked", "share", "weighted_share"])
        writer.writerows(
            [
                row.question,
                row.value,
                row.n_works,
                row.n_asked,
                f"{row.share:.3f}",
                f"{row.weighted_share:.3f}",
            ]
            for row in rows
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Plain and weighted shares of the pilot's results.")
    parser.add_argument("--codings", type=Path, default=ROOT / "results" / "codings")
    parser.add_argument("--tension", type=Path, default=DESCRIPTIVE / "tension_works.csv")
    parser.add_argument(
        "--draw", type=Path, default=ROOT / "runs" / "archive" / "codification_trial100" / "works.json"
    )
    parser.add_argument("--out", type=Path, default=DESCRIPTIVE / "weighted_shares.csv")
    args = parser.parse_args()
    chances = parse_chances(args.draw.read_text(encoding="utf-8"))
    works = _read_rows(args.codings / "works.csv")
    warnings = get_warnings(works, _read_rows(args.codings / "warnings.csv"))
    questions = {
        "overall_portrayal": select_asked(works, "overall_portrayal", set(Portrayal), NOT_ASKED),
        "intervention_outcome": select_asked(
            works, "intervention_outcome", set(InterventionOutcome), NOT_ASKED
        ),
        "what_makes_us": select_asked(
            _read_rows(args.tension), "what_makes_us", set(WhatMakesUs) - {WhatMakesUs.FLAGGED}, NO_TENSION
        ),
        "warning_family": get_families(warnings),
        "warning": warnings,
    }
    rows = tuple(
        row for question, values in questions.items() for row in calc_shares(question, values, chances)
    )
    _write_shares(args.out, rows)
    for question, values in questions.items():
        print(f"{question}: {len(values)} of {len(works)} works")
    print(f"drawn and not coded: {sorted(chances.keys() - {row['imdb_id'] for row in works})}")


if __name__ == "__main__":
    main()
