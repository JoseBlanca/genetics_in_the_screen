"""Which harms the stories show, in genetics, in treating patients and in medical research: for each kind of harm, the
share of the stories where the acts of the field, or what they lead to, do it to somebody (the curator, 2026-12-27).

Reads the table made by `code/story_harms.py`, which says how each harm is found. Writes to the output folder:

- `harms.svg`: for each kind of harm, a bar per field, dark for the harm by the field's own acts;
- `harm_counts.csv`: the stories with each harm, and those with none;
- `README.md`: what the numbers count, how to read them, and what other choices would give.

Run: uv run code/analysis/field_harms.py --harms FILE --out DIR
"""

import argparse
import csv
from collections import Counter
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from html import escape
from itertools import combinations
from pathlib import Path

import framing_bars as B
import pilot_pies as P


class Field(StrEnum):
    """In the order of the figure."""

    GENETICS = "genetics"
    TREATING = "treating"
    RESEARCH = "medical_research"


class Harm(StrEnum):
    """The domains of the sheets' outcomes, in the order of the figure, and the lack of any."""

    LIFE = "life"
    BODY = "body"
    MIND = "mind"
    LIBERTY = "liberty"
    BONDS = "bonds"
    STANDING = "standing"
    WEALTH = "wealth"
    GENOME = "genome"
    REPRODUCTION = "reproduction"
    NONE = "none"


_YES, _NO, _NA = "yes", "no", "not_applicable"
# Each has harms that `in_all` has too.
_PARTS = ("by_own_acts", "without_made_beings", "by_research", "without_stopped_acts", "without_nobodys_acts")
_HARM_COLUMNS = ("in_all", *_PARTS, "with_nobodys_acts", "not_stated")
_COLUMNS = ("field", "imdb_id", "unit", "portrayal", "practised", "research", *_HARM_COLUMNS)
# The first three colours of a palette told apart by the colour-blind (checked by its validator, 2026-12-27).
_FIELD_STYLES = frozendict(
    {
        Field.GENETICS: ("Genetics", "#257de0"),
        Field.TREATING: ("Medical treatment", "#00b894"),
        Field.RESEARCH: ("Medical research", "#f47230"),
    }
)
_HARM_LABELS = frozendict(
    {
        Harm.LIFE: ("Death", "somebody dies"),
        Harm.BODY: ("Body", "injury, illness, transformation"),
        Harm.MIND: ("Mind", "sanity, memory, sense of self"),
        Harm.LIBERTY: ("Freedom", "locked up, controlled"),
        Harm.BONDS: ("Bonds", "family, love, friendship"),
        Harm.STANDING: ("Standing", "rights, status, reputation"),
        Harm.WEALTH: ("Property", "money, goods, work seized"),
        Harm.GENOME: ("Genome", "genes altered for the worse"),
        Harm.REPRODUCTION: ("Reproduction", "having children"),
    }
)


@dataclass(frozen=True, slots=True, kw_only=True)
class Story:
    """A story of a field. The harms are empty where the question does not arise, {NONE} where nobody is harmed."""

    field: Field
    imdb_id: str
    unit: str
    portrayal: str
    practised: bool
    research: bool
    by_own_acts: frozenset[Harm]
    in_all: frozenset[Harm]
    without_made_beings: frozenset[Harm]
    by_research: frozenset[Harm]
    without_stopped_acts: frozenset[Harm]
    without_nobodys_acts: frozenset[Harm]
    with_nobodys_acts: frozenset[Harm]
    not_stated: frozenset[Harm]


@dataclass(frozen=True, slots=True, kw_only=True)
class Bar:
    """The stories of a field with a harm: by the field's own acts, in all, of how many, and in how many works."""

    harm: Harm
    field: Field
    n_own: int
    n_all: int
    n_stories: int
    n_works: int


def _check_value(row: Mapping[str, str], column: str, allowed: Iterable[str], path: Path) -> str:
    if row[column] not in allowed:
        msg = f"{path}: {row['imdb_id']} {row['unit']}: {column} {row[column]!r} not in {[str(a) for a in allowed]}"
        raise ValueError(msg)
    return row[column]


def _parse_harms(row: Mapping[str, str], column: str, path: Path, *, asked: bool) -> frozenset[Harm]:
    """The harms of a cell; `asked`: whether the question arises for the story, or the cell says it does not."""
    names = [] if row[column] == _NA else row[column].split("|")
    good = set(names) <= set(Harm) and (Harm.NONE not in names or len(names) == 1)
    if not good or bool(names) != asked:
        msg = (
            f"{path}: {row['imdb_id']} {row['unit']}: {column} {row[column]!r}: a harm not in {[str(h) for h in Harm]}, "
            f"none beside another, or an answer that is not_applicable or not against practised and research"
        )
        raise ValueError(msg)
    return frozenset(Harm(name) for name in names)


def _parse_story(row: Mapping[str, str], path: Path) -> Story:
    practised = _check_value(row, "practised", (_YES, _NO), path) == _YES
    research = _check_value(row, "research", (_YES, _NO), path) == _YES
    story = Story(
        field=Field(_check_value(row, "field", tuple(Field), path)),
        imdb_id=row["imdb_id"],
        unit=row["unit"],
        portrayal=_check_value(row, "portrayal", P.PORTRAYAL_SLICES, path),
        practised=practised,
        research=research,
        by_own_acts=_parse_harms(row, "by_own_acts", path, asked=practised),
        in_all=_parse_harms(row, "in_all", path, asked=practised),
        without_made_beings=_parse_harms(row, "without_made_beings", path, asked=practised),
        by_research=_parse_harms(row, "by_research", path, asked=research),
        without_stopped_acts=_parse_harms(row, "without_stopped_acts", path, asked=practised),
        without_nobodys_acts=_parse_harms(row, "without_nobodys_acts", path, asked=practised),
        with_nobodys_acts=_parse_harms(row, "with_nobodys_acts", path, asked=practised),
        not_stated=_parse_harms(row, "not_stated", path, asked=practised),
    )
    for column in _PARTS:
        extra = getattr(story, column) - story.in_all - {Harm.NONE}
        if extra:
            msg = f"{path}: {story.imdb_id} {story.unit}: {column} has {sorted(extra)}, which in_all has not"
            raise ValueError(msg)
    lost = story.in_all - story.with_nobodys_acts - {Harm.NONE}
    if lost:
        msg = f"{path}: {story.imdb_id} {story.unit}: in_all has {sorted(lost)}, which with_nobodys_acts has not"
        raise ValueError(msg)
    both = (story.not_stated & story.in_all) - {Harm.NONE}
    if both:
        msg = f"{path}: {story.imdb_id} {story.unit}: not_stated has {sorted(both)}, which in_all has too"
        raise ValueError(msg)
    return story


def read_stories(path: Path) -> tuple[Story, ...]:
    """The table, one row per field and story."""
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in _COLUMNS if column not in (reader.fieldnames or ())]
        if missing:
            msg = f"{path}: missing columns {missing}"
            raise ValueError(msg)
        stories = tuple(_parse_story(row, path) for row in reader)
    keys = Counter((story.field.value, story.imdb_id, story.unit) for story in stories)
    twice = sorted(key for key, n in keys.items() if n > 1)
    if twice:
        msg = f"{path}: listed twice: {twice}"
        raise ValueError(msg)
    return stories


def _select(stories: Iterable[Story], field: Field) -> tuple[Story, ...]:
    """The stories of a field where somebody practises it."""
    return tuple(story for story in stories if story.field is field and story.practised)


def count_bars(stories: Sequence[Story]) -> tuple[Bar, ...]:
    """The bars in the order of the figure: each harm's genetics, treating and medical research; then no harm."""
    of_field = {field: _select(stories, field) for field in Field}
    empty = [field.value for field in Field if not of_field[field]]
    if empty:
        msg = f"no stories of {empty}"
        raise ValueError(msg)
    return tuple(
        Bar(
            harm=harm,
            field=field,
            n_own=sum(harm in story.by_own_acts for story in of_field[field]),
            n_all=sum(harm in story.in_all for story in of_field[field]),
            n_stories=len(of_field[field]),
            n_works=len({story.imdb_id for story in of_field[field] if harm in story.in_all}),
        )
        for harm in Harm
        for field in Field
    )


def _get_unit(field: Field) -> str:
    return "storyline" if field is Field.GENETICS else "work"


def _format_stories(n: int, field: Field) -> str:
    return B.format_plural(n, _get_unit(field), f"{_get_unit(field)}s")


def write_counts(path: Path, bars: Sequence[Bar]) -> None:
    header = ["harm", "field", "unit", "n_stories", "n_with_harm", "n_by_own_acts", "n_works_with_harm"]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow([*header, "share_with_harm", "share_by_own_acts"])
        for bar in bars:
            shares = (f"{n / bar.n_stories:.3f}" for n in (bar.n_all, bar.n_own))
            counts = (bar.n_stories, bar.n_all, bar.n_own, bar.n_works)
            writer.writerow([bar.harm, bar.field, _get_unit(bar.field), *counts, *shares])


# ---- drawing ----

_LEFT, _PLOT, _BAR, _WIDTH, _TOP = 260, 560, 15, 900, 134
_LATER = 0.4  # the opacity of the harm that only follows
_TICKS = (0, 0.25, 0.5, 0.75, 1)
_SMALL = B.Style(size=11, colour=B.MUTED)


def _format_square(x: int, y: int, colour: str, opacity: float) -> str:
    faded = "" if opacity == 1 else f" opacity='{opacity}'"
    return f"<rect x='{x}' y='{y}' width='13' height='13' rx='2' fill='{colour}'{faded}/>"


def _format_legend(n_stories: Mapping[Field, int]) -> list[str]:
    parts, x = [], 20
    for field, (name, colour) in _FIELD_STYLES.items():
        words = f"{name} ({_format_stories(n_stories[field], field)})"
        parts += [_format_square(x, 76, colour, 1), B.format_text(x + 19, 87, words)]
        x += 50 + 7 * len(words)
    note = B.Style(size=12, colour=B.MUTED)
    return [
        *parts,
        _format_square(20, 100, B.MUTED, 1),
        B.format_text(39, 111, "done by the field's own acts", note),
        _format_square(220, 100, B.MUTED, _LATER),
        B.format_text(239, 111, "only in what followed from them", note),
    ]


def _format_bar(bar: Bar, y: int) -> list[str]:
    name, colour = _FIELD_STYLES[bar.field]
    own, total = bar.n_own / bar.n_stories, bar.n_all / bar.n_stories
    tip = escape(
        f"{_HARM_LABELS[bar.harm][0]}, {name}: {total:.0%} ({bar.n_all} of {bar.n_stories}); "
        f"by the field's own acts {own:.0%} ({bar.n_own} of {bar.n_stories})"
    )
    rects = "".join(
        f"<rect x='{_LEFT + start * _PLOT:.1f}' y='{y}' width='{share * _PLOT:.1f}' height='{_BAR}' "
        f"fill='{colour}' opacity='{opacity}'/>"
        for start, share, opacity in ((0, own, 1), (own, total - own, _LATER))
    )
    return [
        f"<g><title>{tip}</title>{rects}</g>",
        B.format_text(_LEFT + total * _PLOT + 6, y + 12, f"{total:.0%}", B.Style(size=12)),
    ]


def format_figure(bars: Sequence[Bar]) -> str:
    y, marks = _TOP, []
    for harm, (label, note) in _HARM_LABELS.items():
        marks += [
            B.format_text(20, y + 20, label, B.Style(size=14, weight=600)),
            B.format_text(20, y + 37, note, B.Style(size=12, colour=B.MUTED)),
        ]
        for bar in bars:
            if bar.harm is harm:
                marks += _format_bar(bar, y)
                y += _BAR + 2
        y += 14
    grid = [
        f"<line x1='{_LEFT + tick * _PLOT}' x2='{_LEFT + tick * _PLOT}' y1='{_TOP - 6}' y2='{y - 8}' stroke='{B.RULE}'/>"
        for tick in _TICKS
    ]
    middle = B.Style(size=11, colour=B.MUTED, anchor="middle")
    ticks = [B.format_text(_LEFT + tick * _PLOT, y + 6, f"{tick:.0%}", middle) for tick in _TICKS]
    foot = (
        "A story counts once for each kind of harm it shows, whoever suffers it and however many do. Genetics: every storyline",
        "where somebody practises it, in research or not. What followed is what the coders linked to those acts: what others did in",
        "response too. For treatment, harm that nobody does is left out: the illness itself, a complication, an accident.",
    )
    return B.format_svg(
        [
            B.format_text(20, 34, "What harms do the stories show?", B.Style(size=20, weight=600)),
            B.format_text(
                20,
                57,
                "Share of the stories where the field's acts, or what they lead to, do each kind of harm to somebody.",
                B.Style(colour=B.MUTED),
            ),
            *_format_legend({bar.field: bar.n_stories for bar in bars}),
            *grid,
            *marks,
            *ticks,
            *(B.format_text(20, y + 32 + 16 * i, line, _SMALL) for i, line in enumerate(foot)),
        ],
        width=_WIDTH,
        height=y + 32 + 16 * len(foot),
    )


# ---- the README ----


def _format_field(stories: Sequence[Story], field: Field) -> str:
    counted = _select(stories, field)
    text = f"- {field}: {_format_stories(len(counted), field)}"
    if field is Field.GENETICS:
        text += f" in {B.format_plural(len({story.imdb_id for story in counted}), 'work', 'works')}"
    n_left_out = sum(story.field is field for story in stories) - len(counted)
    act = "a genetic act" if field is Field.GENETICS else "an act of the field"
    return f"{text}; left out: {n_left_out} where no practitioner does {act}." if n_left_out else f"{text}."


def _format_overlaps(stories: Sequence[Story]) -> str:
    works = {field: {story.imdb_id for story in _select(stories, field)} for field in Field}
    return (
        "- "
        + ", ".join(
            f"{B.format_plural(len(works[one] & works[other]), 'work is', 'works are')} in both {one} and {other}"
            for one, other in combinations(Field, 2)
        )
        + "."
    )


@dataclass(frozen=True, slots=True, kw_only=True)
class _Choice:
    """Another way to count: the stories it keeps and the harms it reads."""

    name: str
    keeps: Callable[[Story], bool] = lambda _: True
    get_harms: Callable[[Story], frozenset[Harm]] = lambda story: story.in_all


_CHOICES = (
    _Choice(name="as in the figure"),
    _Choice(name="without the acts that were stopped", get_harms=lambda story: story.without_stopped_acts),
    _Choice(name="with what nobody does, treating too", get_harms=lambda story: story.with_nobodys_acts),
    _Choice(
        name="without what nobody does, in any field", get_harms=lambda story: story.without_nobodys_acts
    ),
    _Choice(name="without the beings made", get_harms=lambda story: story.without_made_beings),
    _Choice(
        name="acts of research only",
        keeps=lambda story: story.research,
        get_harms=lambda story: story.by_research,
    ),
    _Choice(name="negative stories", keeps=lambda story: story.portrayal == "negative"),
    _Choice(name="the other stories", keeps=lambda story: story.portrayal != "negative"),
)


def _format_choices(stories: Sequence[Story]) -> list[str]:
    """The table of the shares of the figure with each choice, a row per choice and field."""
    lines = [
        f"| choice | field | stories | {' | '.join(Harm)} |",
        f"|{'---|' * (3 + len(Harm))}",
    ]
    for choice in _CHOICES:
        for field in Field:
            harms = [choice.get_harms(story) for story in _select(stories, field) if choice.keeps(story)]
            shares = [
                f"{sum(harm in found for found in harms) / len(harms):.0%}" if harms else _NA for harm in Harm
            ]
            lines.append(f"| {choice.name} | {field} | {len(harms)} | {' | '.join(shares)} |")
    return lines


def _format_left_out(stories: Sequence[Story]) -> str:
    treating = _select(stories, Field.TREATING)
    n_changed = sum(story.in_all != story.with_nobodys_acts for story in treating)
    works = B.format_plural(len(treating), "work", "works")
    return f"  In {n_changed} of the {works} of {Field.TREATING} this leaves out some kind of harm."


def _format_not_stated(stories: Sequence[Story]) -> str:
    counts = (
        f"{field} {sum(story.not_stated != {Harm.NONE} for story in _select(stories, field))}"
        for field in Field
    )
    return ", ".join(counts)


def format_readme(stories: Sequence[Story]) -> str:
    return (
        "\n".join(
            [
                "# The harms the stories show: genetics, treating patients, medical research",
                "",
                "Written by `code/analysis/field_harms.py`; do not edit. Input: `../inputs/story_harms.csv`, made by",
                "`code/story_harms.py` from the codings tables, the medical works (`../inputs/medicine.csv`) and the",
                "`facts.json` of the settled codings; its heading gives the exact rule. The runs and the versions of the",
                "rules are in `../inputs/medicine.csv` and `../inputs/codings/works.csv`; the works left out before this",
                "table (not rated, not driven by the activity, not coded) in `../fields/README.md`.",
                "",
                *(_format_field(stories, field) for field in Field),
                _format_overlaps(stories),
                "",
                "What is counted:",
                "",
                "- A story shows a harm when an act of the field that happened, or something it caused down the chain of",
                "  causes, harms somebody so. It counts once for each kind of harm, whoever suffers it (patients, bystanders,",
                "  the researcher, beings that were made), however many do, and small or deadly alike. So the bars of a",
                "  field add up to more than 100%.",
                "- Dark: the harm is in an act of the field itself, in some act at least. Pale: only in what followed.",
                "- What followed is what the coders linked to those acts, as caused by them or following from them: also",
                "  what others did in response, the harm to a wrongdoer, and acts that were stopped (some outcomes of these",
                "  are real, some were only threatened).",
                "- Harm from a natural cause that the doctor tries to fix is not harm by the doctor (the curator,",
                "  2026-12-27). So in treating what nobody does is left out: the illness that goes on, a complication nobody",
                "  caused, an accident later on. What somebody does after them counts, and so does an act whose doer the story",
                "  does not tell (as a death that may have been the illness's).",
                _format_left_out(stories),
                "  In genetics and medical research what nobody does counts: it comes from what was made or tried (a clone",
                "  that dies early, a laboratory that burns), but for one illness, a brother's cancer in ReGenesis (Mick),",
                "  which changes no bar.",
                "- Genetics: every rated storyline where a practitioner does a genetic act, in research or not; uses,",
                "  attacks and releases count. Treating and medical research: the works of their bars in `../fields/`, and",
                "  their acts of that field, whoever does them.",
                "- In a series coded by storylines only what happens in the same storyline counts. Following the causes into",
                "  the others would change 40 of the genetics storylines and raise their bars by up to 2.3 points (counted on",
                "  2026-12-27).",
                "- `none` in the counts: the stories where nobody is harmed; not drawn. There, `n_by_own_acts` is the stories",
                "  where the field's own acts harm nobody, whatever followed.",
                "- Stories with an outcome the coders left as not stated, and that do not show that harm otherwise; it is",
                f"  read as no harm: {_format_not_stated(stories)}.",
                "- Plain counts, not weighted by the draws; no tests or intervals. The curator asked for the comparison and",
                "  chose the figure (2026-12-27); the kinds are the coder sheets' domains.",
                "- The medical groups are small: one work is about one point.",
                "",
                "What other choices would give, as shares of the stories each keeps (made: by the field's acts, which do not",
                "use them; what nobody does: an illness, an accident; the figure leaves it out in treating only):",
                "",
                *_format_choices(stories),
                "",
                "Files: `harms.svg`; `harm_counts.csv` (a row per harm and field).",
            ]
        )
        + "\n"
    )


def run(harms: Path, out: Path) -> None:
    stories = read_stories(harms)
    bars = count_bars(stories)
    out.mkdir(parents=True, exist_ok=True)
    (out / "harms.svg").write_text(format_figure(bars), encoding="utf-8")
    write_counts(out / "harm_counts.csv", bars)
    (out / "README.md").write_text(format_readme(stories), encoding="utf-8")
    for bar in bars:
        print(f"{bar.harm}, {bar.field}: {bar.n_all} of {bar.n_stories}; in its own acts alone, {bar.n_own}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--harms", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.harms, args.out)


if __name__ == "__main__":
    main()
