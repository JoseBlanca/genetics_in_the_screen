"""How stories portray the field of practising doctors, of medical researchers and of geneticists: one bar
each of negative, mixed, neutral and positive (the curator, 2026-12-27).

Treating patients and medical research are never put together as medicine. A medical work is judged by the
activity it was listed for, also when it shows both (one in both lists, by each; the curator, 2026-12-27);
a medical series is one episode. Genetics is counted as in the portrayal analysis (`storyline_portrayal`): by storylines.

Reads `works.csv` and `units.csv` of the codings tables, and the medical works' table made by
`code/medical_portrayals.py`. Writes to the output folder:

- `field_portrayal.svg`: the three bars;
- `field_counts.csv`: the works or storylines by field and value, those left out with their reason;
- `README.md`: what the numbers count and how to read them.

Run: uv run code/analysis/field_portrayal.py --codings DIR --medicine FILE --out DIR
"""

import argparse
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum
from html import escape
from pathlib import Path

import pandas as pd

import framing_bars as B
import pilot_pies as P
import storyline_portrayal as S


class Field(StrEnum):
    TREATING = "treating"
    RESEARCH = "research"
    GENETICS = "genetics"


_VALUES = tuple(reversed(P.PORTRAYAL_SLICES))  # worst to best: negative, mixed, neutral, positive
_MEDICINE_LEFT_OUT = ("not_driving", "not_coded")
_LEFT_OUT = (*_MEDICINE_LEFT_OUT, "not_rated")
_MEDICINE_COLUMNS = ("activity", "imdb_id", "portrayal", "other_activity")
_NO_SHARE = "not_applicable"  # the share of a reason to be left out
_LABELS = frozendict(
    {
        Field.TREATING: ("Practising doctors", "treating patients"),
        Field.RESEARCH: ("Medical researchers", "seeking knowledge or cures"),
        Field.GENETICS: ("Geneticists", "all stories about genetics"),
    }
)


@dataclass(frozen=True, slots=True, kw_only=True)
class FieldCount:
    """The works (or storylines, for genetics) of a field: `counts` in the order of `_VALUES`, `left_out`
    by reason, the ids of the works counted, and how many of these show both treating and research."""

    field: Field
    counts: tuple[int, ...]
    left_out: tuple[tuple[str, int], ...]
    works: frozenset[str]
    n_both_activities: int

    @property
    def total(self) -> int:
        return sum(self.counts)


@dataclass(frozen=True, slots=True, kw_only=True)
class Overlaps:
    """Medical works counted in both medical bars, showing both activities, and counted in genetics too."""

    both_bars: int
    both_activities: int
    also_genetics: int


def read_medicine(path: Path) -> pd.DataFrame:
    """The medical works' table: one row per activity and work, every cell as written."""
    table = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in _MEDICINE_COLUMNS if column not in table.columns]
    if missing:
        msg = f"{path}: missing columns {missing}"
        raise ValueError(msg)
    allowed = {
        "activity": (Field.TREATING, Field.RESEARCH),
        "portrayal": (*_VALUES, *_MEDICINE_LEFT_OUT),
        "other_activity": ("yes", "no", "not_applicable"),
    }
    for column, values in allowed.items():
        bad = table[~table[column].isin(values)]
        if not bad.empty:
            msg = f"{path}: {bad.iloc[0]['imdb_id']}: {column} {bad.iloc[0][column]!r} not in {list(map(str, values))}"
            raise ValueError(msg)
    twice = table[table.duplicated(["activity", "imdb_id"])]
    if not twice.empty:
        msg = f"{path}: listed twice: {twice[['activity', 'imdb_id']].to_numpy().tolist()}"
        raise ValueError(msg)
    return table


def _count_field(field: Field, rows: pd.DataFrame) -> FieldCount:
    """`rows`: one per work or storyline, with `imdb_id`, `portrayal` (a value or a reason to be left out) and
    `other_activity`."""
    found = Counter(rows["portrayal"])
    counts = tuple(found[value] for value in _VALUES)
    if not sum(counts):
        msg = f"{field}: nothing to count among {len(rows)} rows"
        raise ValueError(msg)
    counted = rows[rows["portrayal"].isin(_VALUES)]
    return FieldCount(
        field=field,
        counts=counts,
        left_out=tuple((reason, found[reason]) for reason in _LEFT_OUT),
        works=frozenset(counted["imdb_id"]),
        n_both_activities=int((counted["other_activity"] == "yes").sum()),
    )


def count_fields(codings: Path, medicine: Path) -> tuple[FieldCount, ...]:
    """The three fields, in the order of the figure."""
    listed = read_medicine(medicine)
    storylines = S.make_storylines(S.read_works(codings / "works.csv"), S.read_units(codings / "units.csv"))
    medical = [
        _count_field(field, listed[listed["activity"] == field]) for field in (Field.TREATING, Field.RESEARCH)
    ]
    return (*medical, _count_field(Field.GENETICS, storylines.assign(other_activity="not_applicable")))


def count_overlaps(fields: Sequence[FieldCount]) -> Overlaps:
    of = {count.field: count for count in fields}
    treating, research = of[Field.TREATING], of[Field.RESEARCH]
    both_bars = len(treating.works & research.works)
    return Overlaps(
        both_bars=both_bars,
        both_activities=treating.n_both_activities + research.n_both_activities - both_bars,
        also_genetics=len((treating.works | research.works) & of[Field.GENETICS].works),
    )


def write_counts(path: Path, fields: Sequence[FieldCount]) -> None:
    rows = []
    for count in fields:
        unit = "storyline" if count.field is Field.GENETICS else "work"
        rows += [
            (count.field, unit, value, n, f"{n / count.total:.3f}")
            for value, n in zip(_VALUES, count.counts, strict=True)
        ]
        rows += [(count.field, unit, reason, n, _NO_SHARE) for reason, n in count.left_out]
    table = pd.DataFrame(rows, columns=["field", "unit", "value", "count", "share"])
    table.to_csv(path, index=False, lineterminator="\n")


def _format_counted(count: FieldCount) -> str:
    works = B.format_plural(len(count.works), "work", "works")
    if count.field is Field.GENETICS:
        return f"{B.format_plural(count.total, 'storyline', 'storylines')} in {works}"
    return works


# ---- drawing ----

_LEFT, _BAR_WIDTH, _BAR_HEIGHT, _ROW, _TOP = 230, 560, 40, 82, 128
_WIDTH = _LEFT + _BAR_WIDTH + 24
_MIN_LABEL, _SMALL_LABEL = (
    0.04,
    0.06,
)  # no number in a narrower segment, a small one below the second; guessed
_INK_ON = frozendict({"negative": "#ffffff", "mixed": B.INK, "neutral": "#ffffff", "positive": "#ffffff"})


def _format_bar(count: FieldCount, y: int) -> list[str]:
    name, what = _LABELS[count.field]
    parts = [
        B.format_text(20, y + 18, name, B.Style(size=15, weight=600)),
        B.format_text(20, y + 35, what, B.Style(size=12, colour=B.MUTED)),
        B.format_text(_LEFT, y + _BAR_HEIGHT + 16, _format_counted(count), B.Style(size=12, colour=B.MUTED)),
    ]
    x = float(_LEFT)
    for value, n in zip(_VALUES, count.counts, strict=True):
        share = n / count.total
        width = share * _BAR_WIDTH
        if n:
            tip = escape(f"{name}: {P.PORTRAYAL_LABELS[value]} {share:.0%} ({n} of {count.total})")
            parts.append(
                f"<rect x='{x:.1f}' y='{y}' width='{max(width - 2, 0.5):.1f}' height='{_BAR_HEIGHT}' "
                f"fill='{P.PORTRAYAL_COLOURS[value]}'><title>{tip}</title></rect>"
            )
        if share >= _MIN_LABEL:
            size = 14 if share >= _SMALL_LABEL else 12
            style = B.Style(size=size, colour=_INK_ON[value], weight=600, anchor="middle")
            parts.append(B.format_text(x + width / 2 - 1, y + _BAR_HEIGHT / 2 + 5, f"{share:.0%}", style))
        x += width
    return parts


def format_figure(fields: Sequence[FieldCount]) -> str:
    parts = [
        B.format_text(
            20,
            34,
            "How stories portray the field of doctors, researchers and geneticists",
            B.Style(size=19, weight=600),
        ),
        B.format_text(20, 57, "Films and TV fiction. Each bar adds up to 100%.", B.Style(colour=B.MUTED)),
    ]
    x = _LEFT
    for value in _VALUES:
        label = P.PORTRAYAL_LABELS[value]
        parts.append(
            f"<rect x='{x}' y='88' width='13' height='13' rx='2' fill='{P.PORTRAYAL_COLOURS[value]}'/>"
        )
        parts.append(B.format_text(x + 19, 99, label))
        x += 44 + 8 * len(label)
    for i, count in enumerate(fields):
        parts += _format_bar(count, _TOP + i * _ROW)
    y = _TOP + len(fields) * _ROW + 6
    for line in (
        "Each medical work is judged by the activity it was chosen for, treating or research, even when it shows both.",
        "Series: one episode each in medicine; in genetics, each coded storyline counts.",
    ):
        parts.append(B.format_text(20, y, line, B.Style(size=11, colour=B.MUTED)))
        y += 16
    return B.format_svg(parts, width=_WIDTH, height=y + 2)


def _format_left_out(count: FieldCount) -> str:
    found = [f"{n} {reason.replace('_', ' ')}" for reason, n in count.left_out if n]
    return f"- {count.field}: {_format_counted(count)}; left out: {', '.join(found) or 'none'}."


def format_readme(fields: Sequence[FieldCount]) -> str:
    overlaps = count_overlaps(fields)
    one_bar_only = overlaps.both_activities - overlaps.both_bars
    return (
        "\n".join(
            [
                "# How stories portray the field of doctors, medical researchers and geneticists",
                "",
                "Written by `code/analysis/field_portrayal.py`; do not edit. Inputs: `works.csv` and `units.csv` in",
                "`../inputs/codings/` (genetics) and `../inputs/medicine.csv` (the medical works, with their runs and",
                "rules versions; made by `code/medical_portrayals.py`).",
                "",
                *map(_format_left_out, fields),
                "",
                "What is counted:",
                "",
                "- Treating patients and medical research are kept apart, never joined as medicine. A work is judged by",
                "  the activity of the list it was drawn for; one in both lists, by each (the curator, 2026-12-27).",
                (
                    f"- Medical works in both medical bars: {overlaps.both_bars}. "
                    f"Counted in one bar only, though they show both: {one_bar_only}."
                ),
                f"- Medical works that also count in genetics: {overlaps.also_genetics}. The bars are not independent.",
                "- Genetics is counted by storylines, as in `../portrayal/`; a medical series is one episode, so there a",
                "  work is a storyline.",
                "- Not driving: the settled coding found that the activity the work was listed for does not drive the",
                "  story. Not coded: the scope check found that no field drives it. Not rated: coded for its themes only;",
                "  each such work is one row.",
                "- Plain counts, not weighted by the draws.",
                "- The figure is what the curator kept (2026-12-27) of a panel that also showed the people.",
                "",
                "How to read it:",
                "",
                "- The bar of the geneticists is of all the stories about genetics, those with no geneticist included.",
                "- The rules are kinder to treating. Harm with nobody at fault does not count against it unless the story",
                "  blames it, nor does treatment against someone's wishes for their own good; good care that the story",
                "  does not comment on is positive when scenes show it doing somebody good (the curator, 2026-12-26;",
                "  `runs/medical/decisions.md`, decision 13). The genetics sheet has no such rows. Medical research keeps",
                "  the genetics rule on harm, so it is the closer comparison (the session's reading).",
                "- The medical works were found by their dialogue in a subtitle collection, the genetics works drawn from",
                "  this database. The medical lists were drawn with 61 central and 39 relevant works each, to match the",
                "  genetics works; the bars are without the works left out.",
                "",
                "Files: `field_portrayal.svg`; `field_counts.csv` (by field and value; what is left out has no share).",
            ]
        )
        + "\n"
    )


def run(codings: Path, medicine: Path, out: Path) -> None:
    fields = count_fields(codings, medicine)
    out.mkdir(parents=True, exist_ok=True)
    (out / "field_portrayal.svg").write_text(format_figure(fields), encoding="utf-8")
    write_counts(out / "field_counts.csv", fields)
    (out / "README.md").write_text(format_readme(fields), encoding="utf-8")
    for count in fields:
        print(
            f"{count.field}: {dict(zip(_VALUES, count.counts, strict=True))}; left out {dict(count.left_out)}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--medicine", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.codings, args.medicine, args.out)


if __name__ == "__main__":
    main()
