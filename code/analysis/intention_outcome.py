"""Do good intentions turn out well? How the work of each field turns out when all its central practitioners mean well and
when somebody does not, in seeking knowledge and in applying it (the curator, 2026-12-28).

Reads the table made by `code/practitioner_intentions.py`, which says what each intention is, and that of
`code/harm_cells.py`, for the works that have an act of each cell. Writes to the output folder:

- `intention_outcome.svg`: per cell two bars, the works where all mean well and those where somebody is selfish;
- `outcome_counts.csv`: the works behind them, with the groups that are not drawn;
- `README.md`: what the numbers count and how to read them.

Run: uv run code/analysis/intention_outcome.py --people FILE --cells FILE --out DIR
"""

import argparse
import csv
from collections import Counter, defaultdict
from collections.abc import Collection, Iterable, Mapping, Sequence
from collections.abc import Set as AbstractSet
from dataclasses import dataclass
from enum import StrEnum
from html import escape
from pathlib import Path

import framing_bars as B


class Cell(StrEnum):
    """In the order of the figure: seeking knowledge, then applying it."""

    NATURE_RESEARCH = "nature_research"
    MEDICAL_RESEARCH = "medical_research"
    GENETIC_RESEARCH = "genetic_research"
    MEDICAL_PRACTICE = "medical_practice"
    GENETIC_TECHNOLOGY = "genetic_technology"


class Intention(StrEnum):
    GOOD = "good"
    MIXED = "mixed"
    SELFISH = "selfish"
    NOT_STATED = "not_stated"


class Aim(StrEnum):
    """Of a person in the acts of a cell."""

    BENEVOLENT = "benevolent"
    CURIOSITY = "curiosity"
    IDEOLOGICAL = "ideological"
    PERSONAL = "personal"
    MILITARY = "military"
    COMMERCIAL = "commercial"
    POWER = "power"
    REVENGE = "revenge"
    MALEVOLENT = "malevolent"
    NOT_STATED = "not_stated"


class Army(StrEnum):
    """Whether a person with a military aim defends or invades."""

    DEFENDS = "defends"
    INVADES = "invades"
    NOT_TOLD = "not_told"
    NOT_ARMY = "not_applicable"


class Outcome(StrEnum):
    """How the work of the field turns out, from the top of the bar to its base."""

    POSITIVE = "positive"
    NEUTRAL = "neutral"
    MIXED = "mixed"
    NEGATIVE = "negative"


class Group(StrEnum):
    """What the central practitioners of a work mean. The first three share out the works; the rest are parts of
    `ALL_GOOD`, by the aims somebody has, and overlap."""

    ALL_GOOD = "all_mean_well"
    SOMEBODY_SELFISH = "somebody_selfish"
    NOT_STATED = "not_stated_for_some"
    TO_HELP = "all_mean_well_some_to_help"
    FOR_KNOWLEDGE = "all_mean_well_some_for_knowledge"
    FOR_A_CAUSE = "all_mean_well_some_for_a_cause"
    ONLY_KNOWLEDGE = "all_mean_well_only_for_knowledge"


_YES, _NO = "yes", "no"
_GROUP_OF_AIM = frozendict(
    {
        Aim.BENEVOLENT: Group.TO_HELP,
        Aim.CURIOSITY: Group.FOR_KNOWLEDGE,
        Aim.IDEOLOGICAL: Group.FOR_A_CAUSE,
    }
)
_DRAWN = (Group.ALL_GOOD, Group.SOMEBODY_SELFISH)
_GENETIC = (Cell.GENETIC_RESEARCH, Cell.GENETIC_TECHNOLOGY)
_PEOPLE_COLUMNS = (
    "cell",
    "imdb_id",
    "unit",
    "title",
    "participant",
    "central",
    "aims",
    "army",
    "intention",
    "turns_out",
)


@dataclass(frozen=True, slots=True, kw_only=True)
class Person:
    """A practitioner in a storyline of a cell."""

    cell: Cell
    imdb_id: str
    unit: str
    title: str
    participant: str
    central: bool
    aims: frozenset[Aim]
    army: Army
    intention: Intention
    turns_out: Outcome


@dataclass(frozen=True, slots=True, kw_only=True)
class Work:
    """A work in a cell: what its central practitioners mean, all its storylines together, and how it turns out.
    `open_army`: it would be of another group if an army whose stance is not told invaded."""

    cell: Cell
    imdb_id: str
    title: str
    open_army: bool
    groups: frozenset[Group]
    turns_out: Outcome


@dataclass(frozen=True, slots=True, kw_only=True)
class LeftOut:
    """The works with an act of a cell, and those of them without a central practitioner who does or orders one."""

    n_works: int
    n_without_central: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Bar:
    cell: Cell
    group: Group
    n_works: int
    n_by_outcome: frozendict[Outcome, int]


# ---- reading ----


def _read_table(path: Path, columns: Sequence[str]) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in columns if column not in (reader.fieldnames or ())]
        if missing:
            msg = f"{path}: missing columns {missing}"
            raise ValueError(msg)
        return list(reader)


def _check_value(row: Mapping[str, str], column: str, allowed: Collection[str], path: Path) -> str:
    if row[column] not in allowed:
        msg = f"{path}: {row['imdb_id']} {row['unit']}: {column} {row[column]!r} not in {[str(a) for a in allowed]}"
        raise ValueError(msg)
    return row[column]


def _parse_aims(row: Mapping[str, str], path: Path) -> frozenset[Aim]:
    names = row["aims"].split("|")
    if not set(names) <= set(Aim):
        msg = (
            f"{path}: {row['imdb_id']} {row['unit']}: aims {row['aims']!r} not in {[str(aim) for aim in Aim]}"
        )
        raise ValueError(msg)
    return frozenset(Aim(name) for name in names)


def read_people(path: Path) -> tuple[Person, ...]:
    people = tuple(
        Person(
            cell=Cell(_check_value(row, "cell", tuple(Cell), path)),
            imdb_id=row["imdb_id"],
            unit=row["unit"],
            title=row["title"],
            participant=row["participant"],
            central=_check_value(row, "central", (_YES, _NO), path) == _YES,
            aims=_parse_aims(row, path),
            army=Army(_check_value(row, "army", tuple(Army), path)),
            intention=Intention(_check_value(row, "intention", tuple(Intention), path)),
            turns_out=Outcome(_check_value(row, "turns_out", tuple(Outcome), path)),
        )
        for row in _read_table(path, _PEOPLE_COLUMNS)
    )
    keys = Counter((one.cell.value, one.imdb_id, one.unit, one.participant) for one in people)
    twice = sorted(key for key, n in keys.items() if n > 1)
    if twice:
        msg = f"{path}: listed twice: {twice}"
        raise ValueError(msg)
    return people


def read_works_of_cells(path: Path) -> frozendict[Cell, frozenset[str]]:
    """The works with an act of each cell."""
    works: dict[Cell, set[str]] = {cell: set() for cell in Cell}
    for row in _read_table(path, ("cell", "imdb_id", "unit", "counted")):
        cell = Cell(_check_value(row, "cell", tuple(Cell), path))
        if _check_value(row, "counted", (_YES, _NO), path) == _YES:
            works[cell].add(row["imdb_id"])
    return frozendict({cell: frozenset(ids) for cell, ids in works.items()})


# ---- counting ----


def find_groups(people: Collection[Person]) -> frozenset[Group]:
    """The groups of a work, from its central practitioners in a cell."""
    intentions = {one.intention for one in people}
    if intentions & {Intention.MIXED, Intention.SELFISH}:
        return frozenset({Group.SOMEBODY_SELFISH})
    if Intention.NOT_STATED in intentions:
        return frozenset({Group.NOT_STATED})
    aims = {aim for one in people for aim in one.aims}
    parts = {group for aim, group in _GROUP_OF_AIM.items() if aim in aims}
    return frozenset(
        {Group.ALL_GOOD} | parts | ({Group.ONLY_KNOWLEDGE} if aims == {Aim.CURIOSITY} else set())
    )


def make_works(people: Iterable[Person]) -> tuple[Work, ...]:
    """The works with a central practitioner in a cell, by cell and work."""
    central: defaultdict[tuple[Cell, str], list[Person]] = defaultdict(list)
    for one in people:
        if one.central:
            central[one.cell, one.imdb_id].append(one)
    works = []
    for (cell, imdb_id), of_work in sorted(central.items()):
        outcomes = {one.turns_out for one in of_work}
        if len(outcomes) != 1:
            msg = f"{imdb_id}, {cell}: its people have several outcomes {sorted(outcomes)}, not one for the work"
            raise ValueError(msg)
        groups = find_groups(of_work)
        not_told = any(one.army is Army.NOT_TOLD for one in of_work)
        works.append(
            Work(
                cell=cell,
                imdb_id=imdb_id,
                title=of_work[0].title,
                open_army=not_told and Group.SOMEBODY_SELFISH not in groups,
                groups=groups,
                turns_out=outcomes.pop(),
            )
        )
    return tuple(works)


def count_bars(works: Sequence[Work]) -> tuple[Bar, ...]:
    """A bar per cell and group, in their order, also those without works."""
    bars = []
    for cell in Cell:
        for group in Group:
            counts = Counter(work.turns_out for work in works if work.cell is cell and group in work.groups)
            by_outcome = frozendict({outcome: counts[outcome] for outcome in Outcome})
            bars.append(Bar(cell=cell, group=group, n_works=counts.total(), n_by_outcome=by_outcome))
    return tuple(bars)


def count_left_out(
    works: Iterable[Work], works_of_cells: Mapping[Cell, AbstractSet[str]]
) -> frozendict[Cell, LeftOut]:
    counted: dict[Cell, set[str]] = {cell: set() for cell in Cell}
    for work in works:
        counted[work.cell].add(work.imdb_id)
    for cell in Cell:
        unknown = sorted(counted[cell] - works_of_cells[cell])
        if unknown:
            msg = f"{cell}: works of the people that have no act in the table of the cells: {unknown}"
            raise ValueError(msg)
    return frozendict(
        {
            cell: LeftOut(
                n_works=len(works_of_cells[cell]),
                n_without_central=len(works_of_cells[cell] - counted[cell]),
            )
            for cell in Cell
        }
    )


def _format_left_out(left_out: Mapping[Cell, LeftOut], names: Mapping[Cell, str]) -> str:
    return ", ".join(
        f"{names[cell]} {left_out[cell].n_without_central} of {left_out[cell].n_works}" for cell in Cell
    )


def _get_bar(bars: Iterable[Bar], cell: Cell, group: Group) -> Bar:
    return next(bar for bar in bars if bar.cell is cell and bar.group is group)


def write_counts(path: Path, bars: Iterable[Bar]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["cell", "group", "turns_out", "n_works", "n_works_of_group", "share"])
        for bar in bars:
            for outcome, n in bar.n_by_outcome.items():
                share = f"{n / bar.n_works:.3f}" if bar.n_works else "not_applicable"
                writer.writerow([bar.cell, bar.group, outcome, n, bar.n_works, share])


# ---- drawing ----

_CELL_NAMES = frozendict(
    {
        Cell.NATURE_RESEARCH: "Naturalists",
        Cell.MEDICAL_RESEARCH: "Medical research",
        Cell.GENETIC_RESEARCH: "Genetic research",
        Cell.MEDICAL_PRACTICE: "Medical practice",
        Cell.GENETIC_TECHNOLOGY: "Genetic technology",
    }
)
_SIDES = (
    ("Seeking knowledge (science)", Cell.NATURE_RESEARCH, Cell.GENETIC_RESEARCH),
    ("Applying it (technology)", Cell.MEDICAL_PRACTICE, Cell.GENETIC_TECHNOLOGY),
)
_GROUP_WORDS = frozendict(
    {Group.ALL_GOOD: ("All mean", "well"), Group.SOMEBODY_SELFISH: ("Somebody", "is selfish")}
)
# The colours of the portrayal figure (storyline_portrayal).
_OUTCOME_STYLES = frozendict(
    {
        Outcome.POSITIVE: ("Turns out well", "#008300", "#ffffff"),
        Outcome.NEUTRAL: ("Neither", "#8a8984", "#ffffff"),
        Outcome.MIXED: ("Good and harm alike", "#eda100", B.INK),
        Outcome.NEGATIVE: ("Turns out harmful", "#e34948", "#ffffff"),
    }
)
_LEFT, _COLUMN, _GAP, _SPLIT, _BAR = 60, 150, 28, 26, 68
_TOP, _HEIGHT, _MIN_LABEL = 190, 300, 0.06  # no number in a segment under this share: it does not fit
_X_OF = frozendict(
    {
        cell: _LEFT + i * (_COLUMN + _GAP) + (0 if cell in tuple(Cell)[:3] else _SPLIT)
        for i, cell in enumerate(Cell)
    }
)
_WIDTH = _X_OF[Cell.GENETIC_TECHNOLOGY] + _COLUMN + 24
_BASE = _TOP + _HEIGHT
_SMALL = B.Style(size=11, colour=B.MUTED)


def _format_bar(bar: Bar, x: int) -> list[str]:
    parts, y = [], float(_BASE)
    for outcome in reversed(Outcome):  # the harmful at the base, so that all start on one line
        n, (label, colour, ink) = bar.n_by_outcome[outcome], _OUTCOME_STYLES[outcome]
        if not n:
            continue
        share = n / bar.n_works
        y -= share * _HEIGHT
        tip = escape(
            f"{_CELL_NAMES[bar.cell]}, {' '.join(_GROUP_WORDS[bar.group]).lower()}: {label.lower()}, "
            f"{share:.0%} ({n} of {B.format_plural(bar.n_works, 'work', 'works')})"
        )
        parts.append(
            f"<rect x='{x}' y='{y:.1f}' width='{_BAR}' height='{max(share * _HEIGHT - 2, 0.5):.1f}' "
            f"fill='{colour}'><title>{tip}</title></rect>"
        )
        if share >= _MIN_LABEL:
            style = B.Style(size=14, weight=600, colour=ink, anchor="middle")
            parts.append(B.format_text(x + _BAR / 2, y + share * _HEIGHT / 2 + 4, f"{share:.0%}", style))
    middle = B.Style(size=12, anchor="middle")
    small = B.Style(size=11, colour=B.MUTED, anchor="middle")
    return [
        *parts,
        *(
            B.format_text(x + _BAR / 2, _BASE + 20 + 15 * i, words, middle)
            for i, words in enumerate(_GROUP_WORDS[bar.group])
        ),
        B.format_text(x + _BAR / 2, _BASE + 53, B.format_plural(bar.n_works, "work", "works"), small),
    ]


def _format_top() -> list[str]:
    """The title, the legend, the two sides and the grid."""
    parts = [
        B.format_text(20, 34, "Do good intentions turn out well?", B.Style(size=20, weight=600)),
        B.format_text(
            20,
            57,
            "How the work of the field turns out in films and TV fiction, when all its central practitioners mean well "
            "and when somebody does not.",
            B.Style(colour=B.MUTED),
        ),
    ]
    x = 20
    for label, colour, _ in _OUTCOME_STYLES.values():
        parts += [
            f"<rect x='{x}' y='78' width='13' height='13' rx='2' fill='{colour}'/>",
            B.format_text(x + 19, 89, label),
        ]
        x += 50 + 7 * len(label)
    for title, first, last in _SIDES:
        parts += [
            B.format_text(_X_OF[first], 128, title, B.Style(size=14, weight=600)),
            f"<line x1='{_X_OF[first]}' x2='{_X_OF[last] + _COLUMN}' y1='135' y2='135' stroke='#8a8a8a'/>",
        ]
    for tick in (0, 0.5, 1):
        y = _BASE - tick * _HEIGHT
        parts += [
            f"<line x1='{_LEFT - 6}' x2='{_WIDTH - 24}' y1='{y}' y2='{y}' stroke='{B.RULE}'/>",
            B.format_text(_LEFT - 12, y + 4, f"{tick:.0%}", B.Style(size=11, colour=B.MUTED, anchor="end")),
        ]
    return parts


def format_figure(bars: Sequence[Bar], left_out: Mapping[Cell, LeftOut]) -> str:
    empty = [f"{bar.cell} {bar.group}" for bar in bars if bar.group in _DRAWN and not bar.n_works]
    if empty:
        msg = f"no works to draw for {empty}"
        raise ValueError(msg)
    parts = _format_top()
    for cell in Cell:
        parts.append(B.format_text(_X_OF[cell], 158, _CELL_NAMES[cell], B.Style(size=14, weight=600)))
        for i, group in enumerate(_DRAWN):
            parts += _format_bar(_get_bar(bars, cell, group), _X_OF[cell] + i * (_COLUMN - _BAR))
    names = {cell: name.lower() for cell, name in _CELL_NAMES.items()}
    not_stated = ", ".join(f"{names[cell]} {_get_bar(bars, cell, Group.NOT_STATED).n_works}" for cell in Cell)
    foot = (
        "Intentions from the practitioners' own point of view, in what they do in that column; what they make does not tell it.",
        "To mean well: to help, to know, to serve a cause (eugenics too), to defend one's country, or for a loved one.",
        "Selfish: money, power, prestige, revenge, to harm, to invade, or a private goal; also when mixed with good intentions. Knowledge for its own sake and for fame cannot be told apart.",
        "How it turns out: the coders' judgement of the field's work in the whole story, not of each person's acts.",
        "A work counts once in a column, and a genetics work can be in both of its columns.",
        f"Left out, no central practitioner does the work: {_format_left_out(left_out, names)}.",
        f"Left out, the intention of somebody central is not stated and nobody is selfish: {not_stated}.",
    )
    parts += [B.format_text(20, _BASE + 86 + 16 * i, line, _SMALL) for i, line in enumerate(foot)]
    return B.format_svg(parts, width=_WIDTH, height=_BASE + 90 + 16 * len(foot))


# ---- the README ----


def _format_table(bars: Iterable[Bar]) -> list[str]:
    return [
        f"| cell | group | works | {' | '.join(Outcome)} |",
        f"|{'---|' * (3 + len(Outcome))}",
        *(
            f"| {bar.cell} | {bar.group} | {bar.n_works} | "
            + " | ".join(f"{n / bar.n_works:.0%} ({n})" for n in bar.n_by_outcome.values())
            + " |"
            for bar in bars
            if bar.n_works
        ),
    ]


def _format_overlaps(works: Sequence[Work]) -> str:
    """How many works are in several cells."""
    cells: defaultdict[str, set[Cell]] = defaultdict(set)
    for work in works:
        cells[work.imdb_id].add(work.cell)
    n_both = sum(set(_GENETIC) <= found for found in cells.values())
    n_fields = sum(len(found) > 1 and not found <= set(_GENETIC) for found in cells.values())
    return f"- Of the works counted here, {n_both} are in both cells of genetics, and {n_fields} in cells of different fields."


def _format_armies(people: Iterable[Person], works: Iterable[Work]) -> list[str]:
    """The central people whose army's stance is not told, and the works it leaves open."""
    n_people = len(
        {(one.imdb_id, one.participant) for one in people if one.central and one.army is Army.NOT_TOLD}
    )
    titles = sorted({(work.title, work.imdb_id) for work in works if work.open_army})
    return [
        f"- {n_people} central people have a military aim and no stance in that table; their other aims decide. In",
        f"  {len(titles)} works the group would change if they invaded: {', '.join(title for title, _ in titles) or 'none'}.",
    ]


def format_readme(
    people: Sequence[Person], works: Sequence[Work], bars: Sequence[Bar], left_out: Mapping[Cell, LeftOut]
) -> str:
    names = {cell: cell.value for cell in Cell}
    lines = [
        "# Do good intentions turn out well?",
        "",
        "Written by `code/analysis/intention_outcome.py`; do not edit. Input: `../inputs/practitioner_intentions.csv`, made",
        "by `code/practitioner_intentions.py`, whose heading gives the exact rules, and `../inputs/harm_cells.csv`, for the",
        "works with an act of each cell. The runs and the versions of the rules are in `../inputs/codings/works.csv`,",
        "`../inputs/medicine.csv` and `../inputs/nature.csv`; the works left out before (not rated, not driven by the",
        "activity, not coded) in `../fields/README.md`, and the storylines of genetics without an act of a cell in",
        "`../harm_problems/README.md`.",
        "",
        "Decided by the curator (2026-12-28):",
        "",
        "- Intentions are read from the practitioner's own point of view: a eugenicist who believes he helps humanity",
        "  means well, and so does somebody who wants to cure a loved one.",
        "- They are those of the person's acts in each cell: a geneticist who makes a weapon is not selfish for it in",
        "  research too.",
        "- What is made does not tell what its maker seeks. Making food, labour, a spectacle or material is for money only",
        "  when the story shows that motive. A weapon is not made to harm when it is also to protect or contain, or when",
        "  its maker only follows orders, unless cruelty is shown.",
        "- An army that defends means well; one that invades is selfish.",
        "- Telling shared knowledge from prestige waits for a later recoding.",
        "",
        "Set by the session:",
        "",
        "- To mean well: to help, for knowledge, for a cause, or a private goal for a loved one (with to help, or with love",
        "  or compassion among the motives). Selfish: money, power, revenge, to harm, any other private goal, and",
        "  prestige (reputation or ambition among the motives of the acts of the cell).",
        "- The unit is the work, once in a cell, with the central practitioners of all its storylines who do or order an act",
        "  of the cell. `all_mean_well`: all of them do. `somebody_selfish`: one at least is selfish, also when they mean",
        "  well too. `not_stated_for_some`: the intention of one is not stated and nobody is selfish; not drawn. The other",
        "  groups are parts of `all_mean_well`, by the aims somebody has; they overlap.",
        "- The outcome is the coders' judgement of how the work of the field turns out in the whole work, not of these",
        "  people's acts: one judgement for a series, and the same for both cells of genetics.",
        "- What somebody sought in an act that was stopped is not read. Reading it too would give, in genetic research, 81%",
        "  harmful when all mean well and 85% when somebody is selfish; in genetic technology, 70% and 85% (2026-12-28).",
        "- Whether an army defends or invades was read by a session in the plots (`../inputs/army_stances.csv`).",
        *_format_armies(people, works),
        "",
        "Limits:",
        "",
        "- The outcome is not judged alike in every field. By the coder sheets the side effects and accidents of proper care",
        "  do not count against medical practice, but every harm of an experiment counts against medical research. So part",
        "  of the contrast between those two is in the coding, not in the stories; compare the two bars of one field.",
        "- The coders know the plot when they judge, so intention and outcome are not independent: a story that ends badly",
        "  may make its scientist look more selfish.",
        "- Knowledge for its own sake and for fame cannot be told apart: the sheets' `curiosity` has both.",
        "- Many acts have no motive stated, so money and prestige are undercounted, and many intentions in genetic",
        "  technology are not stated. When several people do an act together, each has all its motives.",
        "- Self-preservation, jealousy and pleasure are not counted, neither as selfish nor as meaning well.",
        "- Some groups are small, as the shares below show with their counts. Plain counts, not weighted by the draws; no",
        "  tests or intervals.",
        "",
        "- Works with an act of the cell but no central practitioner who does or orders one, left out:",
        f"  {_format_left_out(left_out, names)}.",
        _format_overlaps(works),
        "",
        *_format_table(bars),
        "",
        "Files: `intention_outcome.svg`; `outcome_counts.csv` (a row per cell, group and outcome).",
    ]
    return "\n".join(lines) + "\n"


def run(people_path: Path, cells_path: Path, out: Path) -> None:
    people = read_people(people_path)
    works = make_works(people)
    bars = count_bars(works)
    left_out = count_left_out(works, read_works_of_cells(cells_path))
    out.mkdir(parents=True, exist_ok=True)
    (out / "intention_outcome.svg").write_text(format_figure(bars, left_out), encoding="utf-8")
    write_counts(out / "outcome_counts.csv", bars)
    (out / "README.md").write_text(format_readme(people, works, bars, left_out), encoding="utf-8")
    for bar in bars:
        if bar.group in _DRAWN:
            print(f"{bar.cell}, {bar.group}: harmful {bar.n_by_outcome[Outcome.NEGATIVE]} of {bar.n_works}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--people", type=Path, required=True)
    parser.add_argument("--cells", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.people, args.cells, args.out)


if __name__ == "__main__":
    main()
