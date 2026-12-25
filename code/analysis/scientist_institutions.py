"""How the stories show their scientists by who they work for and by where they stand inside a powerful
institution, and how they show the institutions themselves: a panel of bars (the curator, 2026-12-25).

A case is one scientist or clinician (a single person, `scientist_deeds.is_scientist`) of the practitioners
table in one storyline, whatever their genetic work is done on (germs included).

- Who they work for: `affiliation` of the practitioners table, one for the whole work, at its start. The powerful institutions are the companies,
  the army and the government (`POWERFUL`); universities and hospitals are together too.
- Where they stand: the trait `organisation` of the practitioners sheet at the start of the storyline (P4):
  coerced, against, independent (on their own account, or serving it outwardly for aims of their own), aligned,
  heads. It is about whoever the work is done for, who may not be their employer. Those aligned are split by
  whether they turn against it at any point of the storyline.
- The institutions themselves: the practitioners that are an organisation (`collectivity`), so only those that
  do, order or argue for genetic work in the story.
- How they are shown: `framing` of the practitioners table, the story's verdict at the start. Those who turn
  against the institution have a second bar by the last verdict, `framing_end` (the curator, 2026-12-25).
  Cases not judged in the coding (`not_applicable`) are left out of the shares, and counted.

Shares: one vote per work in each bar (`framing_bars`). Not weighted by the draws. The groupings were made by
the session and seen by the curator in the draft of 2026-12-25.

Reads `works.csv`, `practitioners.csv`, `scientists.csv`, `participants.csv` and `traits.csv` of the codings
tables. Writes:
- `institutions_panel.svg`: the panel;
- `institution_shares.csv`: one row per bar, and those of the affiliations and positions not drawn;
- `scientist_cases.csv`, `institution_cases.csv`: the cases, sorted by work, unit and participant;
- `README.md`.

Run: uv run code/analysis/scientist_institutions.py --codings DIR --out DIR
"""

import argparse
from collections.abc import Collection, Hashable, Iterable, Mapping, Sequence
from dataclasses import asdict, dataclass
from enum import StrEnum
from pathlib import Path

import pandas as pd

import framing_bars as bars_of
import scientist_deeds
from framing_bars import MUTED, NA, RULE, Framing, Style, format_text

KEY = list(scientist_deeds.KEY)
STANCE = "organisation"  # the trait of traits.csv
AGAINST = "against"
NO_CHANGE = "none"
INSTITUTION_KIND = "organisation"  # the collectivity of participants.csv


class Affiliation(StrEnum):
    """Who they work for (judgements format, D15)."""

    ACADEMIA = "academia"
    MEDICAL = "medical"
    INDEPENDENT = "independent"
    CORPORATION = "corporation"
    MILITARY = "military"
    GOVERNMENT = "government"
    CRIMINAL = "criminal"
    RELIGIOUS = "religious"
    OTHER = "other"  # a family or a community
    UNKNOWN = "unknown"  # there is one, unnamed
    NOT_STATED = "not_stated"


POWERFUL = frozenset({Affiliation.CORPORATION, Affiliation.MILITARY, Affiliation.GOVERNMENT})
KNOWLEDGE = frozenset({Affiliation.ACADEMIA, Affiliation.MEDICAL})


class Position(StrEnum):
    """Where they stand to the organisation at the start, and whether those who serve it turn against it."""

    FORCED = "forced"
    AGAINST = "against"
    TURNS = "serves_then_against"
    OWN_AIMS = "own_aims"
    SERVES = "serves"
    HEADS = "heads"
    NOT_SHOWN = "not_shown"
    NOT_APPLICABLE = NA  # they do no genetic work, or the case is an institution


POSITION_OF: frozendict[str, Position] = frozendict(
    {
        "coerced": Position.FORCED,
        AGAINST: Position.AGAINST,
        "independent": Position.OWN_AIMS,
        "aligned": Position.SERVES,
        "heads": Position.HEADS,
        "not_shown": Position.NOT_SHOWN,
        NA: Position.NOT_APPLICABLE,
    }
)


@dataclass(frozen=True, slots=True, kw_only=True)
class Case:
    """A scientist, or an institution (whose position is `not_applicable`), in one storyline."""

    imdb_id: str
    unit: str
    participant: str
    name: str
    affiliation: Affiliation
    position: Position
    framing: str
    framing_end: str
    affiliation_in_facts: (
        str  # `not_applicable`: they act for none, which `affiliation` counts as independent
    )


# ---- reading ----


def parse_new_stances(changes: str, where: str) -> tuple[str, ...]:
    """The values the stance to the organisation changes to, from the `trait:new value|…` of traits.csv."""
    if changes == NO_CHANGE:
        return ()
    pairs = [change.partition(":") for change in changes.split("|")]
    if any(not (trait and value) for trait, _, value in pairs):
        msg = f"{where}: {changes!r} is not a list of `trait:new value`"
        raise ValueError(msg)
    stances = tuple(value for trait, _, value in pairs if trait == STANCE)
    scientist_deeds.check_values(stances, POSITION_OF, where)
    return stances


def find_position(stance: str, new_stances: Collection[str]) -> Position:
    position = POSITION_OF[stance]
    return Position.TURNS if position is Position.SERVES and AGAINST in new_stances else position


def read_positions(path: Path) -> frozendict[tuple[str, str, str], Position]:
    """The position of each person in each storyline."""
    positions = {}
    table = scientist_deeds.read_table(path, (*KEY, STANCE, "changes"), KEY)
    for imdb_id, unit, participant, stance, changes in table.itertuples(index=False):
        where = f"{path}: {imdb_id}, {unit}, {participant}"
        scientist_deeds.check_values([stance], POSITION_OF, f"{where}: {STANCE}")
        positions[imdb_id, unit, participant] = find_position(
            stance, parse_new_stances(changes, f"{where}: changes")
        )
    return frozendict(positions)


def read_practitioners(folder: Path) -> pd.DataFrame:
    """The practitioners of `scientist_deeds.read_practitioners`, with their affiliation and the last verdict on
    them, sorted by key."""
    path = folder / "practitioners.csv"
    more = scientist_deeds.read_table(path, (*KEY, "affiliation", "framing_end"), KEY)
    for row in more.itertuples(index=False):
        where = f"{path}: {row.imdb_id}, {row.unit}, {row.participant}"
        scientist_deeds.check_values([str(row.affiliation)], list(Affiliation), f"{where}: affiliation")
        scientist_deeds.check_values([str(row.framing_end)], [*Framing, NA], f"{where}: framing_end")
    in_facts = scientist_deeds.read_table(
        folder / "participants.csv", ("imdb_id", "id", "affiliation"), ("imdb_id", "id")
    ).rename(columns={"id": "participant", "affiliation": "affiliation_in_facts"})
    # `scientist_deeds.read_practitioners` has checked that every practitioner is in participants.csv.
    return (
        scientist_deeds.read_practitioners(folder)
        .merge(more, on=KEY, validate="one_to_one")
        .merge(in_facts, on=["imdb_id", "participant"], validate="many_to_one")
        .sort_values(KEY, ignore_index=True)
    )


def _make_case(row: Mapping[Hashable, str], position: Position) -> Case:
    return Case(
        imdb_id=row["imdb_id"],
        unit=row["unit"],
        participant=row["participant"],
        name=row["name"],
        affiliation=Affiliation(row["affiliation"]),
        position=position,
        framing=row["framing"],
        framing_end=row["framing_end"],
        affiliation_in_facts=row["affiliation_in_facts"],
    )


def make_scientists(
    practitioners: pd.DataFrame, positions: Mapping[tuple[str, str, str], Position], path: Path
) -> tuple[Case, ...]:
    """The single scientists and clinicians; one with no record in the traits table (`path`) is an error."""
    single = practitioners[
        practitioners["expertise"].map(scientist_deeds.is_scientist)
        & (practitioners["collectivity"] == scientist_deeds.SINGLE)
    ]
    rows = single.to_dict("records")
    missing = [
        key for row in rows if (key := (row["imdb_id"], row["unit"], row["participant"])) not in positions
    ]
    if missing:
        msg = f"{path}: no record of these scientists: {missing}"
        raise ValueError(msg)
    return tuple(_make_case(row, positions[row["imdb_id"], row["unit"], row["participant"]]) for row in rows)


def make_institutions(practitioners: pd.DataFrame) -> tuple[Case, ...]:
    """The organisations, whatever expertise is recorded for them."""
    rows = practitioners[practitioners["collectivity"] == INSTITUTION_KIND].to_dict("records")
    return tuple(_make_case(row, Position.NOT_APPLICABLE) for row in rows)


# ---- counting ----


class Level(StrEnum):
    """How a bar's label is written: a group, or a part of the group above it."""

    GROUP = "group"
    PART = "part"


class Verdict(StrEnum):
    """Which of the story's verdicts a bar counts."""

    START = "start"
    LAST = "last"


@dataclass(frozen=True, slots=True, kw_only=True)
class Row:
    """A bar: its block, its key in the table, its label in the panel, the values its cases have and which
    verdict of the story it counts."""

    block: str
    key: str
    label: str
    values: frozenset[str]
    level: Level = Level.GROUP
    verdict: Verdict = Verdict.START


EMPLOYER, POSITION, INSTITUTION = "works_for", "position_in_powerful", "institution"
HEADINGS: tuple[tuple[str, str], ...] = (
    (EMPLOYER, "Who do they work for?"),
    (POSITION, "Those of a company, army or government: where do they stand?"),
    (INSTITUTION, "And the institution itself, when it takes part in the genetic work?"),
)


def _make_row(block: str, value: Affiliation | Position, label: str, level: Level = Level.GROUP) -> Row:
    return Row(block=block, key=value, label=label, values=frozenset({value}), level=level)


ROWS: tuple[Row, ...] = (
    Row(block=EMPLOYER, key="university_or_hospital", label="University or hospital", values=KNOWLEDGE),
    _make_row(EMPLOYER, Affiliation.ACADEMIA, "University", Level.PART),
    _make_row(EMPLOYER, Affiliation.MEDICAL, "Hospital or clinic", Level.PART),
    _make_row(EMPLOYER, Affiliation.INDEPENDENT, "On their own"),
    Row(block=EMPLOYER, key="powerful", label="Company, army or government", values=POWERFUL),
    _make_row(EMPLOYER, Affiliation.CORPORATION, "Company", Level.PART),
    _make_row(EMPLOYER, Affiliation.MILITARY, "Army", Level.PART),
    _make_row(EMPLOYER, Affiliation.GOVERNMENT, "Government", Level.PART),
    _make_row(POSITION, Position.FORCED, "Forced to do the work"),
    _make_row(POSITION, Position.AGAINST, "Against it from the start"),
    _make_row(POSITION, Position.TURNS, "Serves it, then turns against it"),
    Row(
        block=POSITION,
        key="serves_then_against_last_verdict",
        label="The same, by the story's last verdict",
        values=frozenset({Position.TURNS}),
        level=Level.PART,
        verdict=Verdict.LAST,
    ),
    _make_row(POSITION, Position.OWN_AIMS, "On their own account, not for its goals"),
    _make_row(POSITION, Position.SERVES, "Serves it, never against it"),
    _make_row(POSITION, Position.HEADS, "Heads it"),
    _make_row(INSTITUTION, Affiliation.GOVERNMENT, "Government"),
    _make_row(INSTITUTION, Affiliation.MILITARY, "Army"),
    _make_row(INSTITUTION, Affiliation.CORPORATION, "Company"),
)
# In the table and not in the panel, so that every case of a block is in some row of it.
NOT_DRAWN: tuple[Row, ...] = (
    *(
        _make_row(EMPLOYER, value, "")
        for value in Affiliation
        if value not in POWERFUL | KNOWLEDGE | {Affiliation.INDEPENDENT}
    ),
    _make_row(POSITION, Position.NOT_SHOWN, ""),
    _make_row(POSITION, Position.NOT_APPLICABLE, ""),
    *(_make_row(INSTITUTION, value, "") for value in Affiliation if value not in POWERFUL),
)


@dataclass(frozen=True, slots=True, kw_only=True)
class Bar:
    row: Row
    tally: bars_of.Tally


def _count_bar(row: Row, valued: Iterable[tuple[str, Case]]) -> Bar:
    judged = [
        bars_of.Judged(
            imdb_id=case.imdb_id,
            participant=case.participant,
            framing=case.framing if row.verdict is Verdict.START else case.framing_end,
        )
        for value, case in valued
        if value in row.values
    ]
    return Bar(row=row, tally=bars_of.count_tally(judged))


def count_bars(
    rows: Iterable[Row], scientists: Sequence[Case], institutions: Sequence[Case]
) -> tuple[Bar, ...]:
    """The bar of each row, over the cases of its block."""
    valued = {
        EMPLOYER: [(str(case.affiliation), case) for case in scientists],
        POSITION: [(str(case.position), case) for case in scientists if case.affiliation in POWERFUL],
        INSTITUTION: [(str(case.affiliation), case) for case in institutions],
    }
    return tuple(_count_bar(row, valued[row.block]) for row in rows)


# ---- drawing ----

LEFT, BAR_WIDTH, BAR_HEIGHT, ROW_HEIGHT, WIDTH = 330, 400, 20, 30, 960
FIRST_BLOCK, INDENT = 106, 18


def _format_row(bar: Bar, y: int) -> list[str]:
    """The label, the bar between the villains' share and the heroes', and the cases behind it."""
    row, tally, line = bar.row, bar.tally, y + 15
    is_part = row.level is Level.PART
    label = format_text(20 + INDENT * is_part, line, row.label, Style(colour=MUTED) if is_part else Style())
    if tally.n_works < bars_of.MIN_WORKS:
        return [label, bars_of.format_too_few(tally, LEFT, line)]
    box = bars_of.Box(x=LEFT, y=y, width=BAR_WIDTH, height=BAR_HEIGHT)
    counted = bars_of.format_counted(tally)
    return [
        label,
        *bars_of.format_segments(tally, box, row.label),
        format_text(LEFT - 10, line, f"{tally.shares[Framing.VILLAIN]:.0%}", Style(weight=600, anchor="end")),
        format_text(LEFT + BAR_WIDTH + 8, line, f"{tally.shares[Framing.HERO]:.0%}", Style(weight=600)),
        format_text(WIDTH - 24, line, counted, Style(size=11, colour=MUTED, anchor="end")),
    ]


def _count_judged(bars: Iterable[Bar], block: str) -> int:
    return sum(bar.tally.n_judged for bar in bars if bar.row.block == block)


def format_panel_svg(bars: Sequence[Bar], not_drawn: Sequence[Bar]) -> str:
    parts = bars_of.format_head(
        "Heroes or villains? Who the scientists work for, and where they stand",
        "Left of each bar: villains; right: heroes.",
    )
    y = FIRST_BLOCK
    for block, heading in HEADINGS:
        parts.append(f"<line x1='20' x2='{WIDTH - 24}' y1='{y}' y2='{y}' stroke='{RULE}'/>")
        parts.append(format_text(20, y + 24, heading, Style(size=14, weight=600)))
        y += 38
        for bar in bars:
            if bar.row.block == block:
                parts += _format_row(bar, y)
                y += ROW_HEIGHT
        y += 10
    small = Style(size=11, colour=MUTED)
    n_employer, n_position, n_institution = (_count_judged(not_drawn, block) for block, _ in HEADINGS)
    notes = (
        "One vote per work in each bar, over the cases judged, by the story's verdict at the start unless the label says otherwise.",
        (
            f"Not drawn: {n_employer} who work for criminals, cults, communities, families or an organisation unnamed "
            f"or not stated; {n_position} whose position is not shown"
        ),
        f"or who do no genetic work; {n_institution} institutions of other kinds.",
    )
    parts += [format_text(20, y + 10 + 15 * i, note, small) for i, note in enumerate(notes)]
    return bars_of.format_svg(parts, width=WIDTH, height=y + 57)


# ---- writing ----


def format_shares(bars: Iterable[Bar], not_drawn: Iterable[Bar]) -> str:
    """The table of the bars, then of the rows not drawn."""
    lines = [",".join(("block", "row", "drawn", *bars_of.TALLY_COLUMNS))]
    for drawn, group in (("yes", bars), ("no", not_drawn)):
        lines += [
            ",".join((bar.row.block, bar.row.key, drawn, *bars_of.format_tally_cells(bar.tally)))
            for bar in group
        ]
    return "\n".join(lines) + "\n"


def format_judged_shares(cases: Iterable[Case]) -> str:
    """The villains' and the heroes' shares of the cases, by the verdict at the start."""
    tally = bars_of.count_tally(
        [
            bars_of.Judged(imdb_id=case.imdb_id, participant=case.participant, framing=case.framing)
            for case in cases
        ]
    )
    if not tally.n_judged:
        return "none judged"
    return f"{tally.shares[Framing.VILLAIN]:.0%} villains, {tally.shares[Framing.HERO]:.0%} heroes"


def format_readme(
    practitioners: pd.DataFrame,
    scientists: Sequence[Case],
    institutions: Sequence[Case],
    works: Iterable[str],
) -> str:
    """The README of the analysis folder; `works` are the lines of `scientist_deeds.count_works`."""
    n_people = len({(case.imdb_id, case.participant) for case in scientists})
    n_powerful = sum(case.affiliation in POWERFUL for case in scientists)
    n_not_judged, n_institutions_not_judged = (
        sum(case.framing == NA for case in cases) for cases in (scientists, institutions)
    )
    n_scientist_rows = int(practitioners["expertise"].map(scientist_deeds.is_scientist).sum())
    n_changed = sum(case.framing_end != case.framing for case in scientists)
    alone = [case for case in scientists if case.affiliation is Affiliation.INDEPENDENT]
    with_none = [case for case in alone if case.affiliation_in_facts == NA]
    others = [case for case in alone if case.affiliation_in_facts != NA]
    serving = {Position.SERVES, Position.TURNS, Position.FORCED, Position.AGAINST}
    n_serving = sum(case.position in serving for case in alone)
    lines = [
        "# Heroes or villains, by who the scientists work for",
        "",
        "Written by `code/analysis/scientist_institutions.py`; do not edit. Inputs: `works.csv`, `practitioners.csv`,",
        "`scientists.csv`, `participants.csv` and `traits.csv` in `../inputs/codings/`; their runs and rules versions are in",
        "`../README.md`, except those of `traits.csv`: the practitioners sheet was coded apart, and the trial's works have an",
        "earlier draft of it (`runs/codification/practitioners_trial2/`), settled before the rule of 2026-12-22 that someone",
        "who serves an organisation outwardly for a private aim is on their own account.",
        "",
        "- A case is one scientist or clinician, a single person, in one storyline, among the practitioners: those who do,",
        f"  order, pay or argue for genetic work. {len(scientists)} cases, {n_people} people.",
        "- The works at each step:",
        *works,
        f"- Of the {len(practitioners)} rows of the practitioners table, {len(practitioners) - n_scientist_rows} are not scientists or clinicians and",
        f"  {n_scientist_rows - len(scientists)} are groups of them, organisations or populations: not cases (organisations are in the third part).",
        f"- {n_not_judged} cases are not judged in the coding: counted, not in the shares.",
        "- There are more cases than in `../deeds/`, which needs an act of their own on a being.",
        f"- How they are shown is the story's verdict at the start; it changes later in {n_changed} cases. Those who serve a",
        "  powerful institution and turn against it have a second bar, by the last verdict (the curator, 2026-12-25); the last",
        "  verdict of every case is in `scientist_cases.csv` (`framing_end`).",
        "- Who they work for is their affiliation at the start of the work, one for the whole work even if it changes. The",
        f"  powerful institutions are companies, the army and the government: {n_powerful} cases, the ones of the second part.",
        f"- On their own: {len(alone)} cases with no institution. {len(with_none)} of them are people for whom the question hardly arises (the",
        f"  facts sheet says they act for none): {format_judged_shares(with_none)}; the other {len(others)}: {format_judged_shares(others)}.",
        f"  {n_serving} of the {len(alone)} serve, are forced by or oppose someone all the same, a patron for example.",
        "- Where they stand is their relation to whoever the genetic work is done for, at the start of the storyline",
        "  (practitioners sheet, `organisation`). It can be someone other than the employer: some are forced by an armed band,",
        "  and some of those on their own account have left the institution or work apart from it; others use it for aims of",
        "  their own. Those who serve it are split by whether they ever turn against it; other changes are not shown.",
        f"- The institutions of the third part are the organisations among the practitioners: {len(institutions)} cases, {len({case.imdb_id for case in institutions})} works",
        f"  ({n_institutions_not_judged} not judged). They do, order, pay or argue for genetic work; others in the stories are not counted.",
        "- Shares: one vote per work in each bar, shared among its cases there. Not weighted by the draws. A work can be in",
        "  several bars, so the works of the bars add up to more than the works.",
        f"- Bars of fewer than {bars_of.MIN_WORKS} works are not drawn, and those of fewer than {bars_of.FEW} are pale (guessed, not measured).",
        "- The curator asked the question and chose this panel from a draft (2026-12-25). The groups are the session's.",
        "",
        "How to read it:",
        "",
        "- Where they stand is close to the verdict itself: a story that excuses a scientist may do it by making them a",
        "  captive or a rebel. The second part shows how the blame is placed, not what causes it.",
        "- `institution_shares.csv`: one row per bar, and with `drawn` no the affiliations and positions left out of the",
        "  panel (`n_people`, `n_works` and the shares are of the cases judged). `scientist_cases.csv` and",
        "  `institution_cases.csv`: the cases, sorted by work, unit and participant.",
    ]
    return "\n".join(lines) + "\n"


def run(*, codings: Path, out: Path) -> None:
    """Make the cases, count the bars, write the panel, the tables and the README."""
    practitioners = read_practitioners(codings)
    traits = codings / "traits.csv"
    scientists = make_scientists(practitioners, read_positions(traits), traits)
    institutions = make_institutions(practitioners)
    if not scientists or not institutions:
        msg = f"{codings}: {len(scientists)} scientists and {len(institutions)} institutions: nothing to compare"
        raise ValueError(msg)
    bars = count_bars(ROWS, scientists, institutions)
    not_drawn = count_bars(NOT_DRAWN, scientists, institutions)
    out.mkdir(parents=True, exist_ok=True)
    (out / "institutions_panel.svg").write_text(format_panel_svg(bars, not_drawn), encoding="utf-8")
    (out / "institution_shares.csv").write_text(format_shares(bars, not_drawn), encoding="utf-8")
    for name, cases in (("scientist_cases.csv", scientists), ("institution_cases.csv", institutions)):
        pd.DataFrame([asdict(case) for case in cases]).to_csv(out / name, index=False, lineterminator="\n")
    works = scientist_deeds.count_works(
        scientist_deeds.read_coded_works(codings / "works.csv"),
        practitioners,
        [case.imdb_id for case in scientists],
        [case.imdb_id for case in scientists if case.framing != NA],
    )
    (out / "README.md").write_text(
        format_readme(practitioners, scientists, institutions, works), encoding="utf-8"
    )
    print(f"institutions: {len(scientists)} cases of scientists, {len(institutions)} of institutions")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(codings=args.codings, out=args.out)


if __name__ == "__main__":
    main()
