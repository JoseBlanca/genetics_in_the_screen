"""How many stories show harm, sought or not, and which problems they show, in seeking knowledge (the study of nature,
medical research, genetic research) and in applying it (medical practice, genetic technology): the curator, 2026-12-28.

Reads the table made by `code/harm_cells.py`, which says what each kind of harm is and which harms and problems count.
Writes to the output folder:

- `harm_problems.svg`: above, the share of the stories of each cell with harm to people that was not sought (unforeseen,
  or accepted as a cost) and with harm that was sought; below, the share that show each problem, split by its harm;
- `harm_counts.csv` and `problem_counts.csv`: the counts behind them, with the kinds that are not drawn;
- `README.md`: what the numbers count and how to read them.

Run: uv run code/analysis/harm_problems.py --cells FILE --out DIR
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


class Cell(StrEnum):
    """In the order of the figure: seeking knowledge, then applying it."""

    NATURE_RESEARCH = "nature_research"
    MEDICAL_RESEARCH = "medical_research"
    GENETIC_RESEARCH = "genetic_research"
    MEDICAL_PRACTICE = "medical_practice"
    GENETIC_TECHNOLOGY = "genetic_technology"


class Kind(StrEnum):
    """What the harm is for the work of the field; `no_kind`, of a problem only: only feared, or without harm of the
    first three."""

    SOUGHT = "sought"
    ACCEPTED = "accepted"
    UNFORESEEN = "unforeseen"
    OUTSIDE = "outside"
    UNCLEAR = "unclear"
    NO_KIND = "no_kind"


class Answer(StrEnum):
    """What a story is counted under: a kind, or `not_sought` (unforeseen or accepted), `any`, `none` (no harm that counts), or
    `only_unclear` (harm, and all of it unclear)."""

    NOT_SOUGHT = "not_sought"
    SOUGHT = "sought"
    ACCEPTED = "accepted"
    UNFORESEEN = "unforeseen"
    OUTSIDE = "outside"
    UNCLEAR = "unclear"
    NO_KIND = "no_kind"
    ANY = "any"
    ONLY_UNCLEAR = "only_unclear"
    NONE = "none"


_HARM_ANSWERS = (
    Answer.NOT_SOUGHT,
    Answer.SOUGHT,
    Answer.ACCEPTED,
    Answer.UNFORESEEN,
    Answer.OUTSIDE,
    Answer.UNCLEAR,
    Answer.ONLY_UNCLEAR,
    Answer.NONE,
)
_PROBLEM_ANSWERS = (
    Answer.ANY,
    Answer.NOT_SOUGHT,
    Answer.SOUGHT,
    Answer.ACCEPTED,
    Answer.UNFORESEEN,
    Answer.NO_KIND,
)
_HARM_KINDS = frozenset(Kind) - {Kind.NO_KIND}
_PROBLEM_KINDS = frozenset({Kind.SOUGHT, Kind.ACCEPTED, Kind.UNFORESEEN, Kind.NO_KIND})
_NOT_SOUGHT = frozenset({Kind.ACCEPTED, Kind.UNFORESEEN})  # one colour (the curator, 2026-12-28)
_YES, _NO, _NA, _NONE = "yes", "no", "not_applicable", "none"
_GENETIC_CELLS = (Cell.GENETIC_RESEARCH, Cell.GENETIC_TECHNOLOGY)
_WARNING_COLUMNS = ("n_warnings", "n_left_out")
_HARM_COLUMNS = ("by_own_acts", "harm", "harm_to_animals")
_COLUMNS = ("cell", "imdb_id", "unit", "counted", *_HARM_COLUMNS, "problems", *_WARNING_COLUMNS)

# The warnings of the sheet (runs/shared/sheets/warnings/warnings.md, section 4), in the groups and with the short labels of
# the figure, both by the session; only those of `MIN_SHARE` are drawn.
GROUPS = (
    (
        "Harm to those it is tried on",
        (
            ("A6", "Untested or flawed: they sicken or die"),
            ("B5", "Experiments without consent"),
            ("B6", "Genes, cells or bodies taken and used"),
            ("F2", "Animals made to suffer or die"),
        ),
    ),
    (
        "What is made or disturbed gets out of hand",
        (
            ("A5", "Changed people become monsters"),
            ("A7", "Creations turn on their makers"),
            ("F1", "Dangerous living things disturbed"),
            ("A1", "Dangerous creatures escape and kill"),
            ("A2", "Deadly germs escape and spread"),
            ("A9", "Powers too dangerous for others"),
            ("A10", "Altered food with unknown or hidden harm"),
        ),
    ),
    (
        "Power over others",
        (
            ("B3", "People or beings made into weapons"),
            ("B4", "Beings made as property or spare parts"),
            ("A3", "Germs made into weapons"),
            ("B8", "Dangers hidden, those who know silenced"),
            ("D1", "Those made or born different are hated"),
            ("A4", "Weapons that pick victims by their genes"),
            ("A8", "A superior kind replaces us"),
            ("B1", "People bred to serve the powerful"),
            ("B2", "Some decide who is fit to be born or live"),
            ("B7", "Data on people used to sort and track"),
            ("B9", "Women made to bear children for a plan"),
            ("B10", "Differences cured by force"),
            ("C1", "Labelled born bad"),
        ),
    ),
    (
        "Who we are to each other",
        (
            ("C2", "Copies with no self of their own"),
            ("C3", "Children made into products"),
            ("C4", "Family ties confused or broken"),
            ("C5", "Death abolished, the dead brought back"),
            ("D2", "Families reject a member"),
            ("D3", "People turn on science"),
        ),
    ),
    (
        "Care that fails the patient",
        (
            ("E2", "Care denied or sacrificed"),
            ("E4", "Patients deceived, trust abused"),
            ("E1", "Error, carelessness or neglect"),
            ("E3", "Treatment or confinement forced"),
            ("E5", "Care that costs too much or never stops"),
        ),
    ),
    ("", (("other", "Other problems, outside our list"),)),
)
PROBLEMS = frozendict({code: label for _, problems in GROUPS for code, label in problems})
MIN_SHARE = 0.10  # drawn when this share of the stories of some cell show it (the session, 2026-12-28)
_NOT_ASKED = ("E", "F")  # the letters of the warnings added after the genetics works were coded


@dataclass(frozen=True, slots=True, kw_only=True)
class Story:
    """A story in a cell; no kinds of harm when it shows none, or when it is not counted. `n_left_out`: of its
    warnings, those that are not among its problems."""

    cell: Cell
    imdb_id: str
    unit: str
    counted: bool
    harms: frozendict[str, frozenset[Kind]]
    problems: frozendict[str, Kind]
    n_warnings: int
    n_left_out: int


@dataclass(frozen=True, slots=True, kw_only=True)
class HarmCount:
    """`column`: whose harm and by which acts, a column of the table."""

    cell: Cell
    column: str
    answer: Answer
    n_stories_with: int
    n_stories: int


@dataclass(frozen=True, slots=True, kw_only=True)
class ProblemCount:
    cell: Cell
    problem: str
    answer: Answer
    n_stories_with: int
    n_stories: int


# ---- reading the table ----


def _make_error(row: Mapping[str, str], path: Path, column: str, reason: str) -> ValueError:
    return ValueError(f"{path}: {row['imdb_id']} {row['unit']}: {column} {row[column]!r}: {reason}")


def _parse_kinds(row: Mapping[str, str], column: str, path: Path) -> frozenset[Kind]:
    names = [] if row[column] == _NONE else row[column].split("|")
    if not _HARM_KINDS.issuperset(names):
        raise _make_error(row, path, column, f"not {_NONE}, or some of {sorted(_HARM_KINDS)}")
    return frozenset(Kind(name) for name in names)


def _parse_problems(row: Mapping[str, str], path: Path) -> frozendict[str, Kind]:
    problems: dict[str, Kind] = {}
    for part in [] if row["problems"] == _NONE else row["problems"].split("|"):
        code, _, kind = part.partition(":")
        if code not in PROBLEMS or not _PROBLEM_KINDS.issuperset({kind}):
            raise _make_error(
                row, path, "problems", f"{part!r} is not a warning and one of {sorted(_PROBLEM_KINDS)}"
            )
        if code in problems:
            raise _make_error(row, path, "problems", f"{code} twice")
        problems[code] = Kind(kind)
    return frozendict(problems)


def _parse_number(row: Mapping[str, str], column: str, path: Path) -> int:
    if not row[column].isdecimal():
        raise _make_error(row, path, column, "not a number")
    return int(row[column])


def _parse_story(row: Mapping[str, str], path: Path) -> Story:
    if row["cell"] not in tuple(Cell):
        raise _make_error(row, path, "cell", f"not in {[cell.value for cell in Cell]}")
    if row["counted"] not in (_YES, _NO):
        raise _make_error(row, path, "counted", f"not {_YES} or {_NO}")
    counted = row["counted"] == _YES
    for column in (*_HARM_COLUMNS, "problems"):
        if (row[column] == _NA) == counted:
            raise _make_error(
                row, path, column, f"{_NA} goes with the stories that are not counted, and only with them"
            )
    harms = {
        column: _parse_kinds(row, column, path) if counted else frozenset[Kind]() for column in _HARM_COLUMNS
    }
    if harms["by_own_acts"] - harms["harm"]:
        raise _make_error(row, path, "by_own_acts", f"more than in harm, {row['harm']!r}")
    n_warnings, n_left_out = (_parse_number(row, column, path) for column in _WARNING_COLUMNS)
    if n_left_out > n_warnings:
        raise _make_error(row, path, "n_left_out", f"more than the warnings, {n_warnings}")
    return Story(
        cell=Cell(row["cell"]),
        imdb_id=row["imdb_id"],
        unit=row["unit"],
        counted=counted,
        harms=frozendict(harms),
        problems=_parse_problems(row, path) if counted else frozendict(),
        n_warnings=n_warnings,
        n_left_out=n_left_out,
    )


def read_stories(path: Path) -> tuple[Story, ...]:
    """The table, one row per cell and story."""
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in _COLUMNS if column not in (reader.fieldnames or ())]
        if missing:
            msg = f"{path}: missing columns {missing}"
            raise ValueError(msg)
        stories = tuple(_parse_story(row, path) for row in reader)
    keys = Counter((story.cell.value, story.imdb_id, story.unit) for story in stories)
    twice = sorted(key for key, n in keys.items() if n > 1)
    if twice:
        msg = f"{path}: listed twice: {twice}"
        raise ValueError(msg)
    return stories


# ---- the counts ----


def _group_by_cell(stories: Iterable[Story]) -> dict[Cell, tuple[Story, ...]]:
    """The stories counted in each cell. A cell without any raises."""
    counted = [story for story in stories if story.counted]
    of_cell = {cell: tuple(story for story in counted if story.cell is cell) for cell in Cell}
    empty = [cell.value for cell in Cell if not of_cell[cell]]
    if empty:
        msg = f"no stories of {empty}"
        raise ValueError(msg)
    return of_cell


def _find_harm_answers(kinds: frozenset[Kind]) -> frozenset[Answer]:
    answers = {Answer(kind.value) for kind in kinds}
    if kinds & _NOT_SOUGHT:
        answers.add(Answer.NOT_SOUGHT)
    if kinds == {Kind.UNCLEAR}:
        answers.add(Answer.ONLY_UNCLEAR)
    return frozenset(answers or {Answer.NONE})


def _find_problem_answers(kind: Kind) -> frozenset[Answer]:
    return frozenset(
        {Answer.ANY, Answer(kind.value)} | ({Answer.NOT_SOUGHT} if kind in _NOT_SOUGHT else set())
    )


def count_harms(stories: Iterable[Story]) -> tuple[HarmCount, ...]:
    """In the order of the cells, the columns of the table and the answers."""
    counts: list[HarmCount] = []
    for cell, of_cell in _group_by_cell(stories).items():
        for column in _HARM_COLUMNS:
            found = Counter(answer for story in of_cell for answer in _find_harm_answers(story.harms[column]))
            counts += [
                HarmCount(
                    cell=cell,
                    column=column,
                    answer=answer,
                    n_stories_with=found[answer],
                    n_stories=len(of_cell),
                )
                for answer in _HARM_ANSWERS
            ]
    return tuple(counts)


def _is_asked(cell: Cell, problem: str) -> bool:
    return cell not in _GENETIC_CELLS or not problem.startswith(_NOT_ASKED)


def count_problems(stories: Iterable[Story]) -> tuple[ProblemCount, ...]:
    """In the order of the problems, the cells and the answers; nothing for a cell where a problem was not asked."""
    groups = _group_by_cell(stories)
    counts: list[ProblemCount] = []
    for problem in PROBLEMS:
        for cell in filter(lambda cell, problem=problem: _is_asked(cell, problem), Cell):
            kinds = [story.problems[problem] for story in groups[cell] if problem in story.problems]
            found = Counter(answer for kind in kinds for answer in _find_problem_answers(kind))
            counts += [
                ProblemCount(
                    cell=cell,
                    problem=problem,
                    answer=answer,
                    n_stories_with=found[answer],
                    n_stories=len(groups[cell]),
                )
                for answer in _PROBLEM_ANSWERS
            ]
    return tuple(counts)


def select_problems(counts: Iterable[ProblemCount]) -> tuple[tuple[str, tuple[str, ...]], ...]:
    """The groups of the figure, each with its problems that at least `MIN_SHARE` of the stories of some cell show."""
    drawn = {
        count.problem
        for count in counts
        if count.answer is Answer.ANY and count.n_stories_with / count.n_stories >= MIN_SHARE
    }
    groups = ((title, tuple(code for code, _ in problems if code in drawn)) for title, problems in GROUPS)
    return tuple((title, codes) for title, codes in groups if codes)


def _write_table(path: Path, header: Sequence[str], rows: Iterable[Sequence[str | int]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow([*header, "kind", "n_stories_with", "n_stories", "share"])
        writer.writerows(rows)


def _format_cells(count: HarmCount | ProblemCount) -> tuple[str | int, ...]:
    share = f"{count.n_stories_with / count.n_stories:.3f}"
    return count.answer.value, count.n_stories_with, count.n_stories, share


# ---- drawing ----

_COLUMN_NAMES = frozendict(
    {
        Cell.NATURE_RESEARCH: "Naturalists",
        Cell.MEDICAL_RESEARCH: "Medical research",
        Cell.GENETIC_RESEARCH: "Genetic research",
        Cell.MEDICAL_PRACTICE: "Medical practice",
        Cell.GENETIC_TECHNOLOGY: "Genetic technology",
    }
)
_LEFT, _COLUMN, _GAP, _SPLIT, _SCALE, _ROW, _BAR = 280, 136, 18, 26, 225, 23, 15  # _SCALE: the pixels of 100%
_X_OF = frozendict(
    {
        cell: _LEFT
        + i * (_COLUMN + _GAP)
        + (_SPLIT if cell in (Cell.MEDICAL_PRACTICE, Cell.GENETIC_TECHNOLOGY) else 0)
        for i, cell in enumerate(Cell)
    }
)
_WIDTH = max(_X_OF.values()) + _COLUMN + 20
_SIDES = (
    ("Seeking knowledge (science)", Cell.NATURE_RESEARCH, Cell.GENETIC_RESEARCH),
    ("Applying it (technology)", Cell.MEDICAL_PRACTICE, Cell.GENETIC_TECHNOLOGY),
)
_HEAT, _TOP_SHADE = 48, 0.75  # the height of a row of shades; the share with the darkest one (the session)
_LEAST_SHOWN = 0.005  # below it a share would be written 0%
_BLUE, _RED, _GREY = "#1f5fae", "#b3261e", "#c4c4cc"  # of the bars: not sought, sought, the rest
_SMALL, _NOTE = B.Style(size=11, colour=B.MUTED), B.Style(size=12, colour=B.MUTED)


@dataclass(frozen=True, slots=True, kw_only=True)
class _Look:
    """How a kind of harm is drawn: the colour of its bars, and the ends of its shades."""

    answer: Answer
    name: str
    note: str
    colour: str
    pale: str
    dark: str


_LOOKS = (
    _Look(
        answer=Answer.NOT_SOUGHT,
        name="Harm not sought",
        note="unforeseen, or accepted as a cost",
        colour=_BLUE,
        pale="#e8f1fb",
        dark="#123f7a",
    ),
    _Look(answer=Answer.SOUGHT, name="Harm sought", note="", colour=_RED, pale="#fdecea", dark="#8c1912"),
)
_NO_KIND_WORDS = "Only feared, no harm coded, unclear, or outside the work"
_BAR_PARTS = (
    (Answer.NOT_SOUGHT, "Harm not sought: unforeseen, or accepted as a cost", "harm not sought", _BLUE),
    (Answer.SOUGHT, "Harm sought", "harm sought", _RED),
    (Answer.NO_KIND, _NO_KIND_WORDS, "only feared, no harm coded, unclear or outside the work", _GREY),
)


def _make_shade(look: _Look, share: float) -> str:
    ends = ([int(colour[k : k + 2], 16) for k in (1, 3, 5)] for colour in (look.pale, look.dark))
    part = min(share / _TOP_SHADE, 1)
    return "#" + "".join(f"{round(low + (high - low) * part):02x}" for low, high in zip(*ends, strict=True))


def _format_share(count: HarmCount | ProblemCount) -> str:
    return f"{count.n_stories_with / count.n_stories:.0%} ({count.n_stories_with} of {count.n_stories})"


def _get_unit(cell: Cell) -> str:
    return "storyline" if cell in _GENETIC_CELLS else "work"


def _format_stories(n_stories: int, cell: Cell) -> str:
    return B.format_plural(n_stories, _get_unit(cell), f"{_get_unit(cell)}s")


def _format_columns(y: int, n_stories: Mapping[Cell, int]) -> list[str]:
    parts: list[str] = []
    for title, first, last in _SIDES:
        parts += [
            B.format_text(_X_OF[first], y, title, B.Style(size=14, weight=600)),
            f"<line x1='{_X_OF[first]}' x2='{_X_OF[last] + _COLUMN}' y1='{y + 7}' y2='{y + 7}' stroke='#8a8a8a'/>",
        ]
    for cell, name in _COLUMN_NAMES.items():
        parts += [
            B.format_text(_X_OF[cell], y + 25, name, B.Style(size=13, weight=600)),
            B.format_text(_X_OF[cell], y + 40, _format_stories(n_stories[cell], cell), _SMALL),
        ]
    return parts


def _format_shades(y: int, counts: Iterable[HarmCount]) -> list[str]:
    """A row for each colour, over the columns of the figure, and the scales below."""
    drawn = {(count.cell, count.answer): count for count in counts if count.column == "harm"}
    parts: list[str] = []
    for i, look in enumerate(_LOOKS):
        top = y + i * (_HEAT + 4)
        style = B.Style(size=14, weight=600, anchor="end")
        parts.append(B.format_text(_LEFT - 12, top + (22 if look.note else 30), look.name, style))
        if look.note:
            note = B.Style(size=12, colour=B.MUTED, anchor="end")
            parts.append(B.format_text(_LEFT - 12, top + 39, look.note, note))
        for cell, name in _COLUMN_NAMES.items():
            count = drawn[cell, look.answer]
            share = count.n_stories_with / count.n_stories
            ink = "#ffffff" if share > _TOP_SHADE / 2 else B.INK
            tip = escape(f"{name}: {look.name}, {_format_share(count)}")
            number = B.Style(size=20, weight=600, colour=ink, anchor="middle")
            parts += [
                (
                    f"<rect x='{_X_OF[cell]}' y='{top}' width='{_COLUMN}' height='{_HEAT}' "
                    f"fill='{_make_shade(look, share)}'><title>{tip}</title></rect>"
                ),
                B.format_text(_X_OF[cell] + _COLUMN / 2, top + _HEAT / 2 + 7, f"{share:.0%}", number),
            ]
        x, bottom = _LEFT + i * 250, y + len(_LOOKS) * (_HEAT + 4) + 10
        parts += [
            (
                f"<defs><linearGradient id='shade{i}'><stop offset='0' stop-color='{look.pale}'/>"
                f"<stop offset='1' stop-color='{look.dark}'/></linearGradient></defs>"
            ),
            f"<rect x='{x + 26}' y='{bottom}' width='130' height='9' fill='url(#shade{i})'/>",
            B.format_text(x, bottom + 9, "0%", _SMALL),
            B.format_text(x + 162, bottom + 9, f"{_TOP_SHADE:.0%}", _SMALL),
        ]
    return parts


def _format_bar(y: int, problem: str, cell: Cell, counts: Mapping[Answer, ProblemCount]) -> list[str]:
    """`counts`: of this problem in this cell."""
    parts: list[str] = []
    x = float(_X_OF[cell])
    for answer, _, words, colour in _BAR_PARTS:
        count = counts[answer]
        if count.n_stories_with:
            width = count.n_stories_with / count.n_stories * _SCALE
            tip = escape(f"{_COLUMN_NAMES[cell]}, {PROBLEMS[problem]}: {words}, {_format_share(count)}")
            parts.append(
                f"<rect x='{x:.1f}' y='{y}' width='{width:.1f}' height='{_BAR}' fill='{colour}'><title>{tip}</title></rect>"
            )
            x += width
    total = counts[Answer.ANY].n_stories_with / counts[Answer.ANY].n_stories
    number = "0" if not total else "<1%" if total < _LEAST_SHOWN else f"{total:.0%}"
    style = B.Style(size=12, colour=B.INK if total else B.MUTED)
    return [*parts, B.format_text(x + 5, y + 12, number, style)]


def _format_problems(y: int, problems: Sequence[str], counts: Iterable[ProblemCount]) -> list[str]:
    """A row for each of these problems, over the columns of the figure."""
    found = {(count.problem, count.cell, count.answer): count for count in counts}
    parts: list[str] = []
    for i, problem in enumerate(problems):
        top = y + i * _ROW
        parts.append(B.format_text(_LEFT - 12, top + 12, PROBLEMS[problem], B.Style(anchor="end")))
        for cell in Cell:
            if _is_asked(cell, problem):
                of_bar = {answer: found[problem, cell, answer] for answer in _PROBLEM_ANSWERS}
                parts += _format_bar(top, problem, cell, of_bar)
            else:
                parts.append(B.format_text(_X_OF[cell] + 5, top + 12, "not asked", _SMALL))
    bottom = y + len(problems) * _ROW - 4
    return parts + [
        f"<line x1='{x}' x2='{x}' y1='{y - 4}' y2='{bottom}' stroke='#c9c9c9'/>" for x in _X_OF.values()
    ]


def _format_heading(y: int, letter: str, title: str, note: str) -> list[str]:
    return [
        B.format_text(20, y, letter, B.Style(size=17, weight=700)),
        B.format_text(44, y, title, B.Style(size=16, weight=600)),
        B.format_text(44, y + 19, note, _NOTE),
    ]


_FOOT = (
    "Harm accepted as a cost was foreseen, such as that of a painful treatment. Harm sought or accepted counts only through the",
    "work of the field. Quarantine and restraint are sought, since the loss of liberty is meant.",
    "Harm that came later counts only when the story blames it on the work. Harm done by something the practitioners made is",
    "unforeseen, unless it was made as a weapon and meant the harm, or somebody used it as one. So is what a scientist changed by",
    "the work does outside it.",
    "Left out of A: harm meant in acts that are not the work of the field, of unclear intention, in defence, and to animals.",
    "B: the warnings of the stories about the field of the column, but for those the story shows to be unfounded. The colours are",
    "those of A, but harm to animals counts too. A problem with both kinds of harm is red.",
    "In genetics, the harm of an act of research counts only under research and that of an act of technology only under technology;",
    "a problem that both show is grey in the one that did not do its harm.",
    "Not asked: added after most of the genetics works were coded. Genetics is counted by storylines, and one can be in both of",
    "its columns; in nature and medicine, a series is usually one episode.",
)


def format_figure(stories: Sequence[Story]) -> str:
    harms, problems = count_harms(stories), count_problems(stories)
    n_stories = {count.cell: count.n_stories for count in harms}
    parts = [
        B.format_text(
            20,
            34,
            "Harm and problems in stories about nature, medicine and genetics",
            B.Style(size=20, weight=600),
        ),
        B.format_text(
            20,
            56,
            "Films and TV fiction. Applied knowledge of nature was not collected.",
            B.Style(colour=B.MUTED),
        ),
        *_format_heading(
            94,
            "A",
            "How many stories show harm to people",
            "Share of the stories of each column. A story can show both kinds of harm.",
        ),
        *_format_columns(144, n_stories),
        *_format_shades(198, harms),
        *_format_heading(
            382,
            "B",
            "Which are the problems",
            f"Share of the stories of each column that show each problem: those in at least {MIN_SHARE:.0%} of the "
            "stories of some column.",
        ),
    ]
    x = 44
    for _, words, _, colour in _BAR_PARTS:
        parts += [
            f"<rect x='{x}' y='414' width='13' height='13' rx='2' fill='{colour}'/>",
            B.format_text(x + 19, 425, words, B.Style(size=12)),
        ]
        x += 44 + round(6.4 * len(words))
    parts += _format_columns(460, n_stories)
    y = 518
    for title, codes in select_problems(problems):
        if title:
            parts.append(B.format_text(20, y + 8, title, B.Style(weight=600)))
            y += 18
        parts += _format_problems(y, codes, problems)
        y += len(codes) * _ROW + 12
    parts += [B.format_text(20, y + 18 + 16 * i, line, _SMALL) for i, line in enumerate(_FOOT)]
    return B.format_svg(parts, width=_WIDTH, height=y + 22 + 16 * len(_FOOT))


# ---- the README ----


def _format_cell(stories: Iterable[Story], cell: Cell) -> str:
    of_cell = [story for story in stories if story.cell is cell]
    counted = [story for story in of_cell if story.counted]
    text = f"- {cell}: {_format_stories(len(counted), cell)}"
    if cell in _GENETIC_CELLS:
        text += f" in {B.format_plural(len({story.imdb_id for story in counted}), 'work', 'works')}"
    n_left_out = len(of_cell) - len(counted)
    return f"{text}; left out: {n_left_out} without an act of the cell." if n_left_out else f"{text}."


def _format_overlaps(stories: Sequence[Story]) -> str:
    groups = _group_by_cell(stories)
    research, technology = ({(s.imdb_id, s.unit) for s in groups[cell]} for cell in _GENETIC_CELLS)
    both = B.format_plural(len(research & technology), "storyline is", "storylines are")
    everything = {(s.imdb_id, s.unit) for s in stories if s.cell in _GENETIC_CELLS}
    neither = f"{len(everything - research - technology)} of the {len(everything)} in neither"
    cells_of: dict[str, set[Cell]] = {}
    for cell, of_cell in groups.items():
        for story in of_cell:
            cells_of.setdefault(story.imdb_id, set()).add(cell)
    others = sum(len(cells) > 1 and not cells <= set(_GENETIC_CELLS) for cells in cells_of.values())
    works = B.format_plural(others, "work is", "works are")
    return f"- {both} in both cells of genetics and {neither}; {works} in two cells or more, not only in those two."


def _format_no_kind(problems: Iterable[ProblemCount]) -> str:
    n_stories: Counter[tuple[Cell, Answer]] = Counter()
    for count in problems:
        n_stories[count.cell, count.answer] += count.n_stories_with
    return ", ".join(
        f"{cell} {n_stories[cell, Answer.NO_KIND]} of {n_stories[cell, Answer.ANY]}" for cell in Cell
    )


def _format_left_out(stories: Sequence[Story]) -> str:
    """The warnings of each cell that are not among its problems."""
    n_warnings, n_left_out = Counter[Cell](), Counter[Cell]()
    for story in stories:
        n_warnings[story.cell] += story.n_warnings
        n_left_out[story.cell] += story.n_left_out
    return ", ".join(f"{cell} {n_left_out[cell]} of {n_warnings[cell]}" for cell in Cell)


def _format_unasked(stories: Iterable[Story]) -> str:
    found = {
        (story.imdb_id, story.unit)
        for story in stories
        if any(not _is_asked(story.cell, problem) for problem in story.problems)
    }
    return (
        f"{len(found)} of the genetics storylines has one of them all the same"
        if len(found) == 1
        else (f"{len(found)} of the genetics storylines have one of them all the same")
    )


def format_readme(stories: Sequence[Story]) -> str:
    return (
        "\n".join(
            [
                "# Harm and problems in seeking knowledge and in applying it",
                "",
                "Written by `code/analysis/harm_problems.py`; do not edit. Input: `../inputs/harm_cells.csv`, made by",
                "`code/harm_cells.py` from the codings tables, the naturalists' and the medical works (`../inputs/nature.csv`,",
                "`../inputs/medicine.csv`) and their settled codings; its heading gives the exact rules. The runs and the",
                "versions of the rules are in those two tables and in `../inputs/codings/works.csv`; the works left out before",
                "this table (not rated, not driven by the activity, not coded) in `../fields/README.md`.",
                "",
                *(_format_cell(stories, cell) for cell in Cell),
                _format_overlaps(stories),
                "",
                "Decided by the curator (2026-12-28):",
                "",
                "- The columns: seeking knowledge (science) and applying it (technology). Genetic research is the acts that are",
                "  experiments or aim to learn; every other genetic act is technology. No search was made for applied knowledge",
                "  of nature: its place is empty because nothing was collected, not because there are no such stories.",
                "- Harm not sought is what nobody foresaw and what was accepted as a cost, a story with both counting once; harm",
                "  sought was meant, or was the chosen means (quarantine, restraint). The counts give the two apart too.",
                "- Sought or accepted harm counts only through the field's own work, by those who practise it. Harm meant",
                "  outside it (`outside`: outsiders, a court that punishes a doctor, a practitioner's own crimes) is not drawn.",
                "- What a made being does is unforeseen, also when it escaped. What one made as a weapon does is sought when it means",
                "  the harm, or when somebody used it or set it loose as a weapon; without either, a weapon that got loose or out of",
                "  control does unforeseen harm. Harm to those who practise the field is always unforeseen when a made being does it.",
                "- A being is changed when the act changes it, not when it is only harmed or helped by the change of another, as a",
                "  mother whose unborn child is infected. Where the coding does not show which, a session read the act",
                "  (`../inputs/changed_beings.csv`, with the reasons). Whoever an experiment is done on counts too.",
                "- In genetics the harm of an act of the field counts only in the cell of that act. When research leads to an attack",
                "  with what it found, the harm of the attack is technology's, not also research's. Harm that no act of the field did",
                "  (what a creation does) counts in each cell whose acts caused it.",
                "- Somebody who practises the field and was changed by its work, as a scientist who tries the serum and becomes a",
                "  monster, does unforeseen harm in what is not the work, from the change on, unless with another who was not changed.",
                "- Harm in acts of the field that were stopped counts as that of the others. Nobody is a creation of the work before",
                "  the act that makes or changes them.",
                "- Harm that came later counts only when the story blames it on the work: its act is among those the coders gave",
                "  for a warning about the field. `by_own_acts` in the counts is the harm of the cell's own acts alone.",
                "- Harm to animals apart (`harm_to_animals`), harm in defence left out, also when defending is an act of the field",
                "  (locking up a creature that killed).",
                "- In medical practice what nobody does (the illness, a complication) is no harm of the doctor's.",
                "",
                "The problems are the warnings of the stories about the field of the cell, but for those a story shows to be",
                "unfounded; a story counts once under each. The colour is that of the harm in the acts given for the warning, the most",
                "deliberate when there are several; unlike in `harm`, harm to animals is seen too, and in nature and medicine also acts",
                "that the field's acts did not cause or that were stopped. `no_kind` (grey): the warning is only voiced, or no harm that",
                "counts is coded in its acts, or its intention is unclear, or it is done outside the field's work, or, in genetics, by",
                "an act of the other cell. Of the problems of",
                f"all the stories, whatever their share: {_format_no_kind(count_problems(stories))}.",
                "In medical practice much refused care is done by others or has no harm coded.",
                "",
                "Set by the session:",
                "",
                "- The groups of the problems, their short labels, the split by colour with a grey rest and the darkest shade",
                f"  ({_TOP_SHADE:.0%}). A problem is drawn when at least {MIN_SHARE:.0%} of the stories of some cell show it; the counts have all.",
                "- In genetics a warning is in research or in technology when one of the acts given for it is of that cell or was",
                "  caused by one that is; it can be in both, or in neither, and then it is not counted.",
                "- Warnings left out, as they are about another field (nature and medicine) or have no such act (genetics, with the",
                f"  storylines without an act of the cell): {_format_left_out(stories)}.",
                "- A genetic act whose purpose the coders left open is technology, by the rule above.",
                "- Not asked in genetics: the warnings about care (E) and about nature and animals (F), added after most of its",
                f"  works were coded. {_format_unasked(stories)}, not counted.",
                "- Harm whose intention the coders left open is `unclear`; the stories where all of it is, `only_unclear`.",
                "  `none` is no harm that counts, by the rules above: most of those stories have some that does not.",
                "- Plain counts, not weighted by the draws; no tests or intervals. The groups of nature and medicine are small:",
                "  one work is about one point.",
                "",
                "Files: `harm_problems.svg`; `harm_counts.csv` (a row per cell, harm counted and kind, with those",
                "not drawn); `problem_counts.csv` (a row per problem, cell where it was asked and answer).",
            ]
        )
        + "\n"
    )


def run(cells: Path, out: Path) -> None:
    stories = read_stories(cells)
    harms, problems = count_harms(stories), count_problems(stories)
    out.mkdir(parents=True, exist_ok=True)
    (out / "harm_problems.svg").write_text(format_figure(stories), encoding="utf-8")
    _write_table(
        out / "harm_counts.csv",
        ("cell", "harm_counted"),
        ((count.cell.value, count.column, *_format_cells(count)) for count in harms),
    )
    _write_table(
        out / "problem_counts.csv",
        ("problem", "cell"),
        ((count.problem, count.cell.value, *_format_cells(count)) for count in problems),
    )
    (out / "README.md").write_text(format_readme(stories), encoding="utf-8")
    for count in harms:
        if count.column == "harm" and count.answer in (Answer.NOT_SOUGHT, Answer.SOUGHT):
            print(f"{count.cell}, {count.answer}: {_format_share(count)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cells", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.cells, args.out)


if __name__ == "__main__":
    main()
