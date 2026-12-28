"""Whether creating life is shown worse, whoever the scientist works for: a panel in three parts.

The curator asked (2026-12-25) whether the negative portrayal of creation persists among university scientists,
whether the companies' scientists are condemned even when they heal or protect, and whether the affiliation
explains part of the penalty for creating life.

A case is one of `scientist_deeds` (a scientist or clinician with a genetic act on a being, in one storyline),
with who they work for from `scientist_institutions`. The deed, the cost, the aim, the employers and the verdict
(the one at the start) are theirs.

- Part 1: the shares by employer (university or hospital, on their own, powerful) and deed.
- Part 2: the companies' scientists, by whether their aim is to heal or protect and, for these, by the cost.
- Part 3: those who create against those who alter, as they are and with those who alter reweighted to the
  creators' mix of employers, costs or aims (direct standardisation); then only those who heal or protect.

Shares: one vote per work in each bar (`framing_bars`); in part 3, one per work among those who create and one
among those who alter. Not weighted by the draws. Cases not judged in the coding are counted apart.

Reads the codings tables of both analyses. Writes `creation_panel.svg`, `creation_shares.csv` (parts 1 and 2, and
the shares by aim and deed),
`creation_comparisons.csv` (part 3), `creation_cases.csv` and `README.md`.

Run: uv run code/analysis/scientist_creation.py --codings DIR --parts FILE --care FILE --out DIR
"""

import argparse
from collections import Counter
from collections.abc import Callable, Collection, Iterable, Sequence
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import pandas as pd

import framing_bars as bars_of
import scientist_deeds
import scientist_institutions
from framing_bars import MUTED, NA, RULE, Framing, Style, format_text
from scientist_deeds import Aim, Cost, Deed
from scientist_institutions import KNOWLEDGE, POWERFUL, Affiliation


class Employer(StrEnum):
    """Who they work for, in the groups of the institutions panel."""

    KNOWLEDGE = "university_or_hospital"
    OWN = "independent"
    POWERFUL = "powerful"
    OTHER = "other"  # criminals, cults, communities, families, unnamed or not stated


@dataclass(frozen=True, slots=True, kw_only=True)
class Case:
    imdb_id: str
    unit: str
    participant: str
    name: str
    affiliation: Affiliation
    deed: Deed
    cost: Cost
    aim: Aim
    purposes: tuple[str, ...]
    framing: str


def find_employer(affiliation: Affiliation) -> Employer:
    if affiliation in KNOWLEDGE:
        return Employer.KNOWLEDGE
    if affiliation in POWERFUL:
        return Employer.POWERFUL
    return Employer.OWN if affiliation is Affiliation.INDEPENDENT else Employer.OTHER


def make_cases(
    deeds: Iterable[scientist_deeds.Case], scientists: Iterable[scientist_institutions.Case]
) -> tuple[Case, ...]:
    """The cases of the deeds with their affiliation, in their order; one that has none is an error."""
    affiliations = {(case.imdb_id, case.unit, case.participant): case.affiliation for case in scientists}
    return tuple(
        Case(
            imdb_id=case.imdb_id,
            unit=case.unit,
            participant=case.participant,
            name=case.name,
            affiliation=affiliations[case.imdb_id, case.unit, case.participant],
            deed=case.profile.deed,
            cost=case.profile.cost,
            aim=case.profile.aim,
            purposes=case.profile.purposes,
            framing=case.framing,
        )
        for case in deeds
    )


# ---- counting ----


@dataclass(frozen=True, slots=True, kw_only=True)
class Bar:
    part: str
    row: str
    tally: bars_of.Tally


BY_EMPLOYER, IN_COMPANIES, BY_AIM = "employer_and_deed", "company_aim", "aim_and_deed"
NOT_HEALTH = "any_other_aim"


def make_row_key(group: Employer | Aim, deed: Deed) -> str:
    return f"{group}/{deed}"


def count_bars(cases: Sequence[Case]) -> tuple[Bar, ...]:
    """The bars of parts 1 and 2, and the rows of the table that the panel does not draw."""
    by_employer = [
        Bar(
            part=BY_EMPLOYER,
            row=make_row_key(employer, deed),
            tally=bars_of.count_tally(
                [case for case in cases if case.deed is deed and find_employer(case.affiliation) is employer]
            ),
        )
        for employer in Employer
        for deed in Deed
    ]
    company = [case for case in cases if case.affiliation is Affiliation.CORPORATION]
    healers = [case for case in company if case.aim is Aim.HEALTH]
    groups = [
        (Aim.HEALTH, healers),
        *((f"{Aim.HEALTH}/{cost}", [case for case in healers if case.cost is cost]) for cost in Cost),
        (NOT_HEALTH, [case for case in company if case.aim is not Aim.HEALTH]),
    ]
    in_companies = [
        Bar(part=IN_COMPANIES, row=row, tally=bars_of.count_tally(group)) for row, group in groups
    ]
    by_aim = [
        Bar(
            part=BY_AIM,
            row=make_row_key(aim, deed),
            tally=bars_of.count_tally([case for case in cases if case.deed is deed and case.aim is aim]),
        )
        for aim in Aim
        for deed in Deed
    ]
    return (*by_employer, *in_companies, *by_aim)


@dataclass(frozen=True, slots=True, kw_only=True)
class Comparison:
    """Those who create and those who alter: how many are judged, and the shares, those of who alter reweighted."""

    key: str
    creators: bars_of.Tally
    alterers: bars_of.Tally
    creator_shares: frozendict[Framing, float]
    alterer_shares: frozendict[Framing, float]


def _calc_weights(cases: Collection[Case]) -> list[tuple[Case, float]]:
    """Each case with its part of the one vote of its work."""
    cases_of_work = Counter(case.imdb_id for case in cases)
    return [(case, 1 / cases_of_work[case.imdb_id]) for case in cases]


def _count_votes(
    weighted: Iterable[tuple[Case, float]], find_stratum: Callable[[Case], str]
) -> dict[str, float]:
    votes: dict[str, float] = {}
    for case, weight in weighted:
        stratum = find_stratum(case)
        votes[stratum] = votes.get(stratum, 0.0) + weight
    return votes


def make_comparison(key: str, cases: Iterable[Case], find_stratum: Callable[[Case], str]) -> Comparison:
    """Creators against alterers, these reweighted so that each stratum weighs what it does among the creators.
    A stratum with creators and no alterer has nothing to be compared with: an error."""
    judged = [case for case in cases if case.framing != NA]
    creators = [case for case in judged if case.deed is Deed.CREATE]
    alterers = [case for case in judged if case.deed is Deed.ALTER]
    creators_in = _count_votes(_calc_weights(creators), find_stratum)
    alterers_in = _count_votes(_calc_weights(alterers), find_stratum)
    if not creators:
        msg = f"{key}: no creator is judged"
        raise ValueError(msg)
    alone = creators_in.keys() - alterers_in.keys()
    if alone:
        works = sorted(
            {(str(find_stratum(case)), case.imdb_id) for case in creators if find_stratum(case) in alone}
        )
        msg = f"{key}: no one who alters is judged to compare with the creators of {works}"
        raise ValueError(msg)
    n_creator_works = sum(creators_in.values())
    shares = dict.fromkeys(Framing, 0.0)
    for case, weight in _calc_weights(alterers):
        stratum = find_stratum(case)
        mix = creators_in.get(stratum, 0.0) / n_creator_works  # no creator there: it weighs nothing
        shares[Framing(case.framing)] += mix * weight / alterers_in[stratum]
    creators_tally = bars_of.count_tally(creators)
    return Comparison(
        key=key,
        creators=creators_tally,
        alterers=bars_of.count_tally(alterers),
        creator_shares=creators_tally.shares,
        alterer_shares=frozendict(shares),
    )


AS_THEY_ARE, SAME_EMPLOYER, SAME_COST, SAME_AIM = "as_they_are", "same_employers", "same_costs", "same_aims"
ONLY_HEALTH = "only_heal_or_protect"
COMPARISON_LABELS: tuple[tuple[str, str], ...] = (
    (AS_THEY_ARE, "As they are"),
    (SAME_EMPLOYER, "If they had the same employers"),
    (SAME_COST, "If it cost the being the same"),
    (SAME_AIM, "If it were for the same aims"),
    (ONLY_HEALTH, "Only those who heal or protect"),
)


def make_comparisons(cases: Sequence[Case]) -> tuple[Comparison, ...]:
    return (
        make_comparison(AS_THEY_ARE, cases, lambda _: "all"),
        make_comparison(SAME_EMPLOYER, cases, lambda case: find_employer(case.affiliation)),
        make_comparison(SAME_COST, cases, lambda case: case.cost),
        make_comparison(SAME_AIM, cases, lambda case: case.aim),
        make_comparison(ONLY_HEALTH, [case for case in cases if case.aim is Aim.HEALTH], lambda _: "all"),
    )


# ---- drawing ----

WIDTH, LEFT, COLUMN, COLUMN_WIDTH, BAR_HEIGHT, ROW = 960, 248, 236, 212, 20, 50
WIDE = 2 * COLUMN + COLUMN_WIDTH
HEROES_LEFT, SCALE_WIDTH, SCALE_TOP, GAP_ROW = (
    LEFT + 370,
    300,
    0.8,
    32,
)  # the lines of part 3 go from 0 to 80%
DEEDS: tuple[tuple[Deed, str], ...] = (
    (Deed.OBSERVE, "Observes"),
    (Deed.ALTER, "Alters"),
    (Deed.CREATE, "Creates"),
)
EMPLOYERS: tuple[tuple[Employer, str], ...] = (
    (Employer.KNOWLEDGE, "University or hospital"),
    (Employer.OWN, "On their own"),
    (Employer.POWERFUL, "Company, army or government"),
)
COMPANY_ROWS: tuple[tuple[str, str, int], ...] = (
    (Aim.HEALTH, "To heal or protect", 0),
    (f"{Aim.HEALTH}/{Cost.NOTHING}", "costing the being nothing", 18),
    (f"{Aim.HEALTH}/{Cost.INJURY}", "with injury or death", 18),
    (NOT_HEALTH, "For any other aim", 0),
)
COLOUR_OF: frozendict[Framing, str] = frozendict({framing: colour for framing, _, colour in bars_of.FRAMINGS})


def _format_heading(y: int, words: str) -> list[str]:
    return [
        f"<line x1='20' x2='{WIDTH - 24}' y1='{y}' y2='{y}' stroke='{RULE}'/>",
        format_text(20, y + 24, words, Style(size=14, weight=600)),
    ]


def _format_bar(tally: bars_of.Tally, box: bars_of.Box, where: str) -> list[str]:
    """The bar and, under it, the villains' share, the cases and the heroes' share."""
    if tally.n_works < bars_of.MIN_WORKS:
        return [bars_of.format_too_few(tally, box.x, box.y + 15)]
    line = box.y + 35
    counted = Style(size=11, colour=MUTED, anchor="middle")
    return [
        *bars_of.format_segments(tally, box, where),
        format_text(box.x, line, f"{tally.shares[Framing.VILLAIN]:.0%}", Style(weight=600)),
        format_text(box.x + box.width / 2, line, bars_of.format_counted(tally), counted),
        format_text(
            box.x + box.width, line, f"{tally.shares[Framing.HERO]:.0%}", Style(weight=600, anchor="end")
        ),
    ]


def _format_gap(x: int, y: int, comparison: Comparison, framing: Framing) -> list[str]:
    """The share among those who alter (hollow) and those who create (full), on a line from 0 to 80%."""
    alter, create = comparison.alterer_shares[framing], comparison.creator_shares[framing]
    x_alter, x_create = (x + share / SCALE_TOP * SCALE_WIDTH for share in (alter, create))
    side = 1 if create >= alter else -1
    anchors = {1: "start", -1: "end"}
    colour = COLOUR_OF[framing]
    pale = bars_of.PALE if min(comparison.creators.n_works, comparison.alterers.n_works) < bars_of.FEW else 1
    return [
        f"<g opacity='{pale}'>",
        f"<line x1='{x}' x2='{x + SCALE_WIDTH}' y1='{y}' y2='{y}' stroke='{RULE}'/>",
        f"<line x1='{x_alter:.1f}' x2='{x_create:.1f}' y1='{y}' y2='{y}' stroke='{colour}' stroke-width='3'/>",
        f"<circle cx='{x_alter:.1f}' cy='{y}' r='5.5' fill='#ffffff' stroke='{colour}' stroke-width='2'/>",
        f"<circle cx='{x_create:.1f}' cy='{y}' r='6.5' fill='{colour}'/>",
        "</g>",
        format_text(
            x_alter - 11 * side, y + 4, f"{alter:.0%}", Style(size=12, colour=MUTED, anchor=anchors[-side])
        ),
        format_text(
            x_create + 11 * side, y + 4, f"{create:.0%}", Style(size=12, weight=600, anchor=anchors[side])
        ),
    ]


def _format_employers(y: int, tally_of: frozendict[tuple[str, str], bars_of.Tally]) -> list[str]:
    parts = _format_heading(y, "1. Who do they work for?")
    parts += [
        format_text(LEFT + i * COLUMN, y + 24, label, Style(size=14, weight=600))
        for i, (_, label) in enumerate(DEEDS)
    ]
    for j, (employer, name) in enumerate(EMPLOYERS):
        top = y + 42 + j * ROW
        parts.append(format_text(20, top + 15, name))
        for i, (deed, label) in enumerate(DEEDS):
            box = bars_of.Box(x=LEFT + i * COLUMN, y=top, width=COLUMN_WIDTH, height=BAR_HEIGHT)
            tally = tally_of[BY_EMPLOYER, make_row_key(employer, deed)]
            parts += _format_bar(tally, box, f"{name}, {label.lower()}")
    return parts


def _format_companies(y: int, tally_of: frozendict[tuple[str, str], bars_of.Tally]) -> list[str]:
    parts = _format_heading(y, "2. Company scientists: does healing or protecting save them?")
    for j, (row, name, indent) in enumerate(COMPANY_ROWS):
        top = y + 42 + j * ROW
        parts.append(format_text(20 + indent, top + 15, name, Style(colour=MUTED) if indent else Style()))
        box = bars_of.Box(x=LEFT, y=top, width=WIDE, height=BAR_HEIGHT)
        parts += _format_bar(tally_of[IN_COMPANIES, row], box, f"Company, {name.lower()}")
    return parts


def _format_comparisons(y: int, comparisons: Iterable[Comparison]) -> list[str]:
    parts = _format_heading(
        y, "3. What explains the difference between those who create and those who alter?"
    )
    line, legend = y + 50, Style(size=12, colour=MUTED)
    parts += [
        f"<circle cx='26' cy='{line - 4}' r='6' fill='{MUTED}'/>",
        format_text(38, line, "create", legend),
        f"<circle cx='92' cy='{line - 4}' r='5.5' fill='#ffffff' stroke='{MUTED}' stroke-width='2'/>",
        format_text(104, line, "alter", legend),
        format_text(LEFT, line, "Villains", Style(weight=600)),
        format_text(HEROES_LEFT, line, "Heroes", Style(weight=600)),
    ]
    by_key = {comparison.key: comparison for comparison in comparisons}
    for j, (key, label) in enumerate(COMPARISON_LABELS):
        middle = line + 28 + j * GAP_ROW
        parts.append(format_text(20, middle + 4, label))
        parts += _format_gap(LEFT, middle, by_key[key], Framing.VILLAIN)
        parts += _format_gap(HEROES_LEFT, middle, by_key[key], Framing.HERO)
    return parts


def format_panel_svg(bars: Iterable[Bar], comparisons: Sequence[Comparison]) -> str:
    tally_of = frozendict({(bar.part, bar.row): bar.tally for bar in bars})
    n_others, n_not_drawn = (
        sum(tally_of[BY_EMPLOYER, row].n_judged for row in rows)
        for rows in (
            [make_row_key(Employer.OTHER, deed) for deed, _ in DEEDS],
            [make_row_key(employer, deed) for employer in Employer for deed in (Deed.USE, Deed.TREAT)],
        )
    )
    n_distress = tally_of[IN_COMPANIES, f"{Aim.HEALTH}/{Cost.DISTRESS}"].n_judged
    by_key = {comparison.key: comparison for comparison in comparisons}
    everyone, healing = by_key[AS_THEY_ARE], by_key[ONLY_HEALTH]
    companies = 106 + 42 + len(EMPLOYERS) * ROW + 6
    gaps = companies + 42 + len(COMPANY_ROWS) * ROW + 6
    foot = gaps + 78 + len(COMPARISON_LABELS) * GAP_ROW + 6
    notes = (
        (
            "One vote per work in each bar, over the cases judged, by the story's verdict at the start. Healers who also "
            "use the being as a tool count under any other aim."
        ),
        (
            f"Not drawn: in parts 1 and 3, {n_not_drawn} cases whose strongest act is to use or treat a being; in part 1, {n_others} with "
            f"other employers (criminals, cults, families, unnamed, not stated);"
        ),
        f"in part 2, {n_distress} healing with distress or captivity.",
        (
            f"Part 3 has all employers. Rows 1 to 4: {everyone.creators.n_works} works with creators, "
            f"{everyone.alterers.n_works} with those who alter; from row 2, these are reweighted to the creators' mix."
        ),
        f"Last row: {healing.creators.n_works} works with creators, {healing.alterers.n_works} with those who alter.",
    )
    parts = [
        *bars_of.format_head(
            "Is creating life shown worse, whoever the scientist works for?",
            "Under each bar: villains at the left, heroes at the right.",
        ),
        *_format_employers(106, tally_of),
        *_format_companies(companies, tally_of),
        *_format_comparisons(gaps, comparisons),
        *(format_text(20, foot + 15 * i, note, Style(size=11, colour=MUTED)) for i, note in enumerate(notes)),
    ]
    return bars_of.format_svg(parts, width=WIDTH, height=foot + 76)


# ---- writing ----


def format_shares(bars: Iterable[Bar]) -> str:
    lines = [",".join(("part", "row", *bars_of.TALLY_COLUMNS))]
    lines += [",".join((bar.part, bar.row, *bars_of.format_tally_cells(bar.tally))) for bar in bars]
    return "\n".join(lines) + "\n"


def format_comparisons(comparisons: Iterable[Comparison]) -> str:
    """One row per comparison: the cases and works judged of each side, and its shares."""
    columns = [f"{side}_{name}" for side in ("create", "alter") for name in ("n_judged", "n_works", *Framing)]
    lines = [",".join(("comparison", *columns))]
    for comparison in comparisons:
        cells = [comparison.key]
        for tally, shares in (
            (comparison.creators, comparison.creator_shares),
            (comparison.alterers, comparison.alterer_shares),
        ):
            cells += [
                str(tally.n_judged),
                str(tally.n_works),
                *(f"{shares[framing]:.3f}" for framing in Framing),
            ]
        lines.append(",".join(cells))
    return "\n".join(lines) + "\n"


def format_cases(cases: Iterable[Case]) -> str:
    """The cases, in their order."""
    rows = [
        {
            "imdb_id": case.imdb_id,
            "unit": case.unit,
            "participant": case.participant,
            "name": case.name,
            "affiliation": case.affiliation,
            "employer": find_employer(case.affiliation),
            "deed": case.deed,
            "cost": case.cost,
            "aim": case.aim,
            "purposes": "|".join(case.purposes),
            "framing": case.framing,
        }
        for case in cases
    ]
    return pd.DataFrame(rows).to_csv(index=False, lineterminator="\n")


def _format_shares(comparison: Comparison, framing: Framing) -> str:
    create, alter = comparison.creator_shares[framing], comparison.alterer_shares[framing]
    return f"{create:.0%} of the creators against {alter:.0%}"


def format_readme(cases: Sequence[Case], comparisons: Iterable[Comparison], n_scientists: int) -> str:
    """The README of the analysis folder; `n_scientists` are the cases of the institutions analysis."""
    judged = [case for case in cases if case.framing != NA]
    n_judged_of = Counter((case.deed, case.aim) for case in judged)
    n_not_judged = Counter(case.deed for case in cases if case.framing == NA)
    n_of_deed = Counter(case.deed for case in cases)
    n_works = len({case.imdb_id for case in cases})
    n_company = sum(case.affiliation is Affiliation.CORPORATION for case in judged)
    healing = dict(scientist_deeds.AIMS)[Aim.HEALTH]
    n_heal_and_tool = Counter(
        case.deed for case in judged if case.aim is Aim.TOOL and healing & set(case.purposes)
    )
    by_key = {comparison.key: comparison for comparison in comparisons}
    raw, same_aims, only_healers = by_key[AS_THEY_ARE], by_key[SAME_AIM], by_key[ONLY_HEALTH]
    children = [case for case in judged if case.aim is Aim.CHILD]
    n_child_works = len({case.imdb_id for case in children if case.deed is Deed.ALTER})
    observe, treat, use, alter, create = (
        f"{n_not_judged[deed]} of the {n_of_deed[deed]} who {deed}" for deed in Deed
    )
    lines = [
        "# Is creating life shown worse, whoever the scientist works for?",
        "",
        "Written by `code/analysis/scientist_creation.py`; do not edit. Inputs: `../inputs/act_parts.csv`, `../inputs/genetic_care.csv` and the tables in `../inputs/codings/` that",
        "`../deeds/` and `../institutions/` read; their runs and rules versions are in `../README.md`, and the works and rows",
        "left out at each step in the READMEs of those two.",
        "",
        f"- The cases are the {len(cases)} of `../deeds/`, in {n_works} works: scientists and clinicians with a genetic act on a being. The",
        f"  other {n_scientists - len(cases)} of the {n_scientists} cases of `../institutions/` are not cases there, for the reasons the deeds README counts.",
        f"- {len(cases) - len(judged)} cases are not judged in the coding: counted, not in the shares. They are {observe}, {treat},",
        f"  {use}, {alter}, {create}.",
        "- What they do, what it costs and what it is for are defined in `../deeds/README.md`; who they work for, in",
        "  `../institutions/README.md`. How they are shown is the story's verdict at the start.",
        "- The aim is the person's, over all their genetic acts on beings: a creator who heals may heal in another act.",
        "- To heal or protect: someone who also means to use the being as a tool (a weapon, labour, spare parts...) counts",
        f"  under the tool, in any other aim: {n_heal_and_tool[Deed.CREATE]} of those who create and {n_heal_and_tool[Deed.ALTER]} of those who alter. Someone who heals",
        "  and also wants to know, or to have a child, is a healer.",
        f"- Part 2 has the {n_company} cases judged of the companies' scientists, whatever they do, `use` and `treat` included.",
        "- Part 3, rows 2 to 4: direct standardisation. The shares of those who alter are taken inside each kind of employer",
        "  (the three of part 1 and the others), cost or aim, and averaged with the weights these have among the creators. A",
        "  difference that changes much goes with that variable; it does not prove that it is caused by it.",
        "- Shares: one vote per work in each bar; in part 3, one per work among the creators and one among those who alter.",
        "  Not weighted by the draws. A work can be in several bars.",
        f"- Bars of fewer than {bars_of.MIN_WORKS} works are not drawn, and those of fewer than {bars_of.FEW} are pale (guessed, not measured).",
        "- The curator asked the three questions and chose this panel from a draft (2026-12-25). The comparisons are the",
        "  session's.",
        "",
        "How to read it:",
        "",
        f"- As they are, {_format_shares(raw, Framing.VILLAIN)} of those who alter are villains; heroes, {_format_shares(raw, Framing.HERO)}.",
        f"  With the same aims: villains, {_format_shares(same_aims, Framing.VILLAIN)}; heroes, {_format_shares(same_aims, Framing.HERO)}.",
        f"  Only those who heal or protect: villains, {_format_shares(only_healers, Framing.VILLAIN)}; heroes,",
        f"  {_format_shares(only_healers, Framing.HERO)}. The shares in each aim are in `creation_shares.csv`.",
        "- The aim is part of how a story tells creation, so holding it equal does not clear creation.",
        f"- The row of the same aims leans on few cases in one place: {n_judged_of[Deed.ALTER, Aim.CHILD]} of those who alter, in {n_child_works} works, want a child or a",
        f"  copy of someone, and stand against {n_judged_of[Deed.CREATE, Aim.CHILD]} creators. The last row has {n_judged_of[Deed.CREATE, Aim.HEALTH]} creators.",
        "- `creation_shares.csv`: parts 1 and 2, with rows the panel does not draw, and the shares by aim and deed.",
        "  `creation_comparisons.csv`: part 3. `creation_cases.csv`: the cases, sorted by work, unit and participant.",
    ]
    return "\n".join(lines) + "\n"


def run(*, codings: Path, parts: Path, care: Path, out: Path) -> None:
    """Join the cases of the two analyses, count the bars and the comparisons, write the files."""
    practitioners = scientist_institutions.read_practitioners(codings)
    traits = codings / "traits.csv"
    scientists = scientist_institutions.make_scientists(
        practitioners, scientist_institutions.read_positions(traits), traits
    )
    deeds, _ = scientist_deeds.make_cases(
        practitioners,
        scientist_deeds.read_actions(codings, parts, care),
        scientist_deeds.read_beings(codings / "participants.csv"),
    )
    cases = make_cases(deeds, scientists)
    bars, comparisons = count_bars(cases), make_comparisons(cases)
    out.mkdir(parents=True, exist_ok=True)
    (out / "creation_panel.svg").write_text(format_panel_svg(bars, comparisons), encoding="utf-8")
    (out / "creation_shares.csv").write_text(format_shares(bars), encoding="utf-8")
    (out / "creation_comparisons.csv").write_text(format_comparisons(comparisons), encoding="utf-8")
    (out / "creation_cases.csv").write_text(format_cases(cases), encoding="utf-8")
    (out / "README.md").write_text(format_readme(cases, comparisons, len(scientists)), encoding="utf-8")
    print(f"creation: {len(cases)} cases of {len(scientists)} scientists and clinicians")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--parts", type=Path, required=True)
    parser.add_argument("--care", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(codings=args.codings, parts=args.parts, care=args.care, out=args.out)


if __name__ == "__main__":
    main()
