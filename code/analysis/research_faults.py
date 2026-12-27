"""What goes with a bad image of research: how medical research and genetics research are portrayed, by whether people
were misused, somebody was hurt, someone behind it wants to help and somebody benefits (the curator, 2026-12-27).

Reads the table made by `code/research_storylines.py`, which says how each answer is found. Writes to the output folder:

- `faults.svg`: for each answer, a bar of medical research and one of genetics research;
- `fault_counts.csv`: the works or storylines of each bar by portrayal;
- `README.md`: what the numbers count and how to read them.

Run: uv run code/analysis/research_faults.py --storylines FILE --out DIR
"""

import argparse
import csv
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from html import escape
from pathlib import Path

import framing_bars as B
import pilot_pies as P


class Field(StrEnum):
    MEDICAL = "medical_research"
    GENETICS = "genetics"


_FIELD_LABELS = frozendict({Field.MEDICAL: "Medical", Field.GENETICS: "Genetics"})
_VALUES = tuple(reversed(P.PORTRAYAL_SLICES))  # worst to best: negative, mixed, neutral, positive
_YES, _NO, _NA = "yes", "no", "not_applicable"
# Why a storyline is not counted, as the table and the README say it.
_NOT_COUNTED = frozendict(
    {
        "no_practice": "where no practitioner does a genetic act",
        "no_research": "where nobody trained does research",
    }
)
_ANSWERS = ("misused", "hurt", "made_hurt", "wants_to_help", "benefit")
# What the answers leave open (the heading of `code/research_storylines.py`), for the README.
_OPEN = ("misused_in_research", "consent_not_stated", "aims_not_stated")
_COLUMNS = ("field", "imdb_id", "unit", "portrayal", "counted", *_ANSWERS, *_OPEN)


@dataclass(frozen=True, slots=True, kw_only=True)
class Cut:
    """The storylines with the given answers, and how the figure and the counts name them."""

    question: str
    answer: str
    heading: str
    label: str
    wanted: frozendict[str, str]


# In the order of the figure: the answer that goes with the worse image first.
_CUTS = (
    Cut(question="all", answer="all", heading="", label="All", wanted=frozendict()),
    Cut(
        question="misused",
        answer=_YES,
        heading="Were people used without consent?",
        label="Yes: forced, deceived or not told",
        wanted=frozendict(misused=_YES),
    ),
    Cut(
        question="misused",
        answer=_NO,
        heading="Were people used without consent?",
        label="None recorded",
        wanted=frozendict(misused=_NO),
    ),
    Cut(
        question="hurt",
        answer=_YES,
        heading="Was anyone hurt?",
        label="Yes, in body or mind",
        wanted=frozendict(hurt=_YES),
    ),
    Cut(question="hurt", answer=_NO, heading="Was anyone hurt?", label="No", wanted=frozendict(hurt=_NO)),
    Cut(
        question="wants_to_help",
        answer=_NO,
        heading="Does anyone behind the research want to help?",
        label="No",
        wanted=frozendict(wants_to_help=_NO),
    ),
    Cut(
        question="wants_to_help",
        answer=_YES,
        heading="Does anyone behind the research want to help?",
        label="Yes",
        wanted=frozendict(wants_to_help=_YES),
    ),
    Cut(
        question="benefit",
        answer=_NO,
        heading="Does anyone benefit?",
        label="No",
        wanted=frozendict(benefit=_NO),
    ),
    Cut(
        question="benefit",
        answer=_YES,
        heading="Does anyone benefit?",
        label="Yes, in body or mind",
        wanted=frozendict(benefit=_YES),
    ),
    Cut(
        question="no_problem",
        answer=_YES,
        heading="None of the first three problems",
        label="No misuse or harm, and a wish to help",
        wanted=frozendict(misused=_NO, hurt=_NO, wants_to_help=_YES),
    ),
)
_CUT_OF = frozendict({(cut.question, cut.answer): cut for cut in _CUTS})


@dataclass(frozen=True, slots=True, kw_only=True)
class Bar:
    """The storylines of a field with one answer, `counts` in the order of `_VALUES`, and the works they are from."""

    question: str
    answer: str
    field: Field
    n_works: int
    counts: tuple[int, ...]

    @property
    def n(self) -> int:
        return sum(self.counts)


def _check_row(row: Mapping[str, str], path: Path) -> None:
    allowed = {
        "field": tuple(Field),
        "portrayal": _VALUES,
        "counted": (_YES, *_NOT_COUNTED),
        **dict.fromkeys((*_ANSWERS, *_OPEN), (_YES, _NO) if row["counted"] == _YES else (_YES, _NO, _NA)),
    }
    for column, values in allowed.items():
        if row[column] not in values:
            msg = f"{path}: {row['imdb_id']} {row['unit']}: {column} {row[column]!r} not in {list(map(str, values))}"
            raise ValueError(msg)


def read_storylines(path: Path) -> tuple[frozendict[str, str], ...]:
    """The table, one row per field and storyline; a storyline that is counted has every answer."""
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in _COLUMNS if column not in (reader.fieldnames or ())]
        if missing:
            msg = f"{path}: missing columns {missing}"
            raise ValueError(msg)
        rows: tuple[frozendict[str, str], ...] = tuple(frozendict(row) for row in reader)
    for row in rows:
        _check_row(row, path)
    keys = Counter((row["field"], row["imdb_id"], row["unit"]) for row in rows)
    twice = sorted(key for key, n in keys.items() if n > 1)
    if twice:
        msg = f"{path}: listed twice: {twice}"
        raise ValueError(msg)
    return rows


def _select(
    rows: Iterable[Mapping[str, str]], field: Field, wanted: Mapping[str, str]
) -> tuple[Mapping[str, str], ...]:
    """The counted storylines of a field with these answers."""
    return tuple(
        row
        for row in rows
        if row["field"] == field and row["counted"] == _YES and all(row[k] == v for k, v in wanted.items())
    )


def count_bars(rows: Sequence[Mapping[str, str]]) -> tuple[Bar, ...]:
    """The bars in the order of the figure: each cut's medical research, then its genetics."""
    bars = []
    for cut in _CUTS:
        for field in Field:
            selected = _select(rows, field, cut.wanted)
            found = Counter(row["portrayal"] for row in selected)
            counts = tuple(found[value] for value in _VALUES)
            if not sum(counts):
                msg = f"{field}: no storylines for {cut.question} {cut.answer}"
                raise ValueError(msg)
            n_works = len({row["imdb_id"] for row in selected})
            bars.append(
                Bar(question=cut.question, answer=cut.answer, field=field, n_works=n_works, counts=counts)
            )
    return tuple(bars)


def _get_unit(field: Field) -> str:
    return "storyline" if field is Field.GENETICS else "work"


def write_counts(path: Path, bars: Sequence[Bar]) -> None:
    header = ["question", "answer", "field", "unit", "n", "n_works", *_VALUES]
    header += [f"share_{value}" for value in _VALUES]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        for bar in bars:
            shares = [f"{count / bar.n:.3f}" for count in bar.counts]
            writer.writerow(
                [
                    *(bar.question, bar.answer, bar.field, _get_unit(bar.field), bar.n, bar.n_works),
                    *bar.counts,
                    *shares,
                ]
            )


# ---- drawing ----

_LEFT, _PLOT, _BAR, _WIDTH = 400, 480, 22, 1010
_MIN_LABEL = 0.055  # no number in a narrower segment; guessed
_INK_ON = frozendict({"negative": "#ffffff", "mixed": B.INK, "neutral": "#ffffff", "positive": "#ffffff"})


def _format_count(bar: Bar) -> str:
    unit = _get_unit(bar.field)
    return B.format_plural(bar.n, unit, f"{unit}s")


def _format_bar(bar: Bar, y: int, where: str) -> list[str]:
    pale = bar.n < B.FEW
    name = _FIELD_LABELS[bar.field]
    baseline = y + 15.5
    segments, labels = [], []
    x = float(_LEFT)
    for value, count in zip(_VALUES, bar.counts, strict=True):
        share = count / bar.n
        width = share * _PLOT
        if count:
            tip = escape(f"{where}, {name}: {P.PORTRAYAL_LABELS[value]} {share:.0%} ({count} of {bar.n})")
            segments.append(
                f"<rect x='{x:.1f}' y='{y}' width='{max(width - 2, 0.5):.1f}' height='{_BAR}' "
                f"fill='{P.PORTRAYAL_COLOURS[value]}'><title>{tip}</title></rect>"
            )
        if share >= _MIN_LABEL:
            style = B.Style(size=12, colour=B.INK if pale else _INK_ON[value], weight=600, anchor="middle")
            labels.append(B.format_text(x + width / 2 - 1, baseline, f"{share:.0%}", style))
        x += width
    return [
        B.format_text(_LEFT - 10, baseline, name, B.Style(size=12, colour=B.MUTED, anchor="end")),
        f"<g opacity='{B.PALE if pale else 1}'>",
        *segments,
        "</g>",
        *labels,
        B.format_text(_LEFT + _PLOT + 8, baseline, _format_count(bar), B.Style(size=12, colour=B.MUTED)),
    ]


def _format_legend(y: int) -> list[str]:
    parts = []
    x = _LEFT
    for value in _VALUES:
        label = P.PORTRAYAL_LABELS[value]
        parts.append(
            f"<rect x='{x}' y='{y}' width='13' height='13' rx='2' fill='{P.PORTRAYAL_COLOURS[value]}'/>"
        )
        parts.append(B.format_text(x + 19, y + 11, label))
        x += 44 + 8 * len(label)
    return parts


def format_figure(bars: Sequence[Bar]) -> str:
    parts = [
        B.format_text(20, 34, "What goes with a bad image of research?", B.Style(size=20, weight=600)),
        B.format_text(
            20,
            57,
            "How films and TV fiction portray medical research and genetics research. Each bar adds up to 100%.",
            B.Style(colour=B.MUTED),
        ),
        *_format_legend(76),
    ]
    y, heading, answer = 108, "", ("", "")
    for bar in bars:
        cut = _CUT_OF[bar.question, bar.answer]
        if (bar.question, bar.answer) != answer:
            y += 12 if answer != ("", "") else 0
            if cut.heading != heading:
                parts.append(f"<line x1='20' x2='{_WIDTH - 20}' y1='{y}' y2='{y}' stroke='{B.RULE}'/>")
                parts.append(B.format_text(20, y + 21, cut.heading, B.Style(size=14, weight=600)))
                y += 32
            parts.append(B.format_text(20, y + 15.5, cut.label, B.Style(weight=400 if cut.heading else 600)))
            heading, answer = cut.heading, (bar.question, bar.answer)
        parts += _format_bar(bar, y, f"{cut.heading} {cut.label}".strip())
        y += _BAR + 3
    y += 24
    for line in (
        f"Pale: fewer than {B.FEW}. Genetics research: somebody trained experiments, seeks knowledge, or makes or changes something.",
        "The coding rules count the harm of an experiment against research, so part of the effect of harm is built in.",
        "Harm to a being that the research itself made is not counted as somebody hurt, unless the research then uses it.",
        "In genetics the uses, attacks and releases by those who practise it count too, not only the experiments.",
    ):
        parts.append(B.format_text(20, y, line, B.Style(size=11, colour=B.MUTED)))
        y += 16
    return B.format_svg(parts, width=_WIDTH, height=y)


# ---- the README ----


def _format_field(rows: Sequence[Mapping[str, str]], field: Field) -> str:
    counted = _select(rows, field, {})
    text = f"- {field}: {B.format_plural(len(counted), _get_unit(field), _get_unit(field) + 's')}"
    if field is Field.GENETICS:
        text += f" in {B.format_plural(len({row['imdb_id'] for row in counted}), 'work', 'works')}"
    left_out = Counter(row["counted"] for row in rows if row["field"] == field and row["counted"] != _YES)
    reasons = [f"{left_out[reason]} {words}" for reason, words in _NOT_COUNTED.items() if left_out[reason]]
    return f"{text}; left out: {', '.join(reasons)}." if reasons else f"{text}."


def _format_overlap(rows: Sequence[Mapping[str, str]]) -> str:
    medical, genetics = ({row["imdb_id"] for row in _select(rows, field, {})} for field in Field)
    n = len(medical & genetics)
    return f"- {B.format_plural(n, 'work is', 'works are')} counted in both fields."


def _format_made_hurt(
    rows: Sequence[Mapping[str, str]], field: Field, bar: str, wanted: Mapping[str, str]
) -> str:
    """The row of a bar in the table of what changes if harm to made beings counted."""
    cells = []
    for answers in (wanted, {**wanted, "made_hurt": _NO}):
        found = _select(rows, field, answers)
        n_negative = sum(row["portrayal"] == "negative" for row in found)
        cells += [str(len(found)), f"{n_negative / len(found):.0%}" if found else _NA]
    return f"| {field} | {bar} | {' | '.join(cells)} |"


def _format_open(rows: Sequence[Mapping[str, str]], field: Field) -> str:
    """The row of a field in the table of what the answers leave open."""
    pairs = (("misused", _YES), ("misused", _NO), ("wants_to_help", _NO))
    cells = []
    for (question, answer), column in zip(pairs, _OPEN, strict=True):
        found = _select(rows, field, {question: answer})
        cells += [str(len(found)), str(sum(row[column] == _YES for row in found))]
    return f"| {field} | {' | '.join(cells)} |"


def format_readme(rows: Sequence[Mapping[str, str]]) -> str:
    return (
        "\n".join(
            [
                "# What goes with a bad image of research",
                "",
                "Written by `code/analysis/research_faults.py`; do not edit. Input: `../inputs/research_storylines.csv`, made by",
                "`code/research_storylines.py` from the codings tables, the medical works (`../inputs/medicine.csv`) and the",
                "`facts.json` and `derived.json` of the settled codings; its heading gives the exact rule of each answer. The",
                "runs and the versions of the rules are in `../inputs/medicine.csv` and `../inputs/codings/works.csv`; the",
                "works left out before this table (not rated, not driven by research, not coded) in `../fields/README.md`.",
                "",
                *(_format_field(rows, field) for field in Field),
                _format_overlap(rows),
                "",
                "What is counted:",
                "",
                "- Medical research: the works of its bar in `../fields/`. Genetics research: the rated storylines, as in",
                "  `../portrayal/`, where a scientist or clinician does a genetic act that is experimental, seeks to know, makes",
                "  or changes something. So its first bar is not the genetics bar of `../fields/`, which has every storyline.",
                "- Used without consent: a subject of the acts was forced, deceived or not told, whoever does the act on",
                "  themselves apart. In genetics the acts are all the genetic ones of those who practise it: thefts, attacks",
                "  and releases count, not only the experiments. None recorded includes those who agreed, those nobody asked",
                "  (animals, corpses, captives coded so) and those whose consent is not stated.",
                "- Hurt, benefit: harm or benefit to somebody's body, life, mind or genome in the research or in what it caused,",
                "  small or deadly alike. What it caused is counted as the coders chained it, with what others did in",
                "  response, what an illness does and, at times, acts that were stopped.",
                "- Wants to help: helping others is among the aims of somebody who does or orders the work, trained or not; the",
                "  same person or another can have other aims.",
                "- In a series coded by storylines, only what happens in the same storyline counts.",
                "- Plain counts, not weighted by the draws; no tests or intervals. The groupings are the session's; the curator",
                "  asked for the comparison and chose the figure (2026-12-27).",
                "",
                "How to read it:",
                "",
                "- These things go together, so no pair of bars gives the effect of one alone. Where people are used without",
                "  consent somebody is nearly always hurt.",
                "- The sheets tell the coders to count the harm of an experiment against research whatever its intention: part",
                "  of the link between harm and a bad image is in the rules.",
                "- The sheets take lay people as practitioners more easily in genetics (whoever argues for an intervention)",
                "  than in medicine (those who do the work as theirs, or run, fund or command it).",
                "- Harm to a being that the research made (a clone, a creature) does not count as somebody hurt, unless the",
                "  research then uses it as a subject; benefits to it do count. If all harm to made beings counted, the bars",
                "  without harm would be:",
                "",
                "| field | bar | as in the figure | negative | made beings counted | negative |",
                "|---|---|---|---|---|---|",
                *(
                    _format_made_hurt(rows, field, bar, _CUT_OF[cut].wanted)
                    for bar, cut in (
                        ("nobody hurt", ("hurt", _NO)),
                        ("none of the three problems", ("no_problem", _YES)),
                    )
                    for field in Field
                ),
                "",
                "- What some answers leave open:",
                "",
                "| field | used without consent | of them, in an act of research | none recorded | of them, some consent not stated | no wish to help | of them, no aim stated |",
                "|---|---|---|---|---|---|---|",
                *(_format_open(rows, field) for field in Field),
                "",
                "Files: `faults.svg`; `fault_counts.csv` (a row per bar).",
            ]
        )
        + "\n"
    )


def run(storylines: Path, out: Path) -> None:
    rows = read_storylines(storylines)
    bars = count_bars(rows)
    out.mkdir(parents=True, exist_ok=True)
    (out / "faults.svg").write_text(format_figure(bars), encoding="utf-8")
    write_counts(out / "fault_counts.csv", bars)
    (out / "README.md").write_text(format_readme(rows), encoding="utf-8")
    for bar in bars:
        print(f"{bar.question} {bar.answer}, {bar.field}: {dict(zip(_VALUES, bar.counts, strict=True))}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--storylines", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.storylines, args.out)


if __name__ == "__main__":
    main()
