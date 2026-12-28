"""The table of what the practitioners mean and how the work of their field turns out, for nature, medicine and genetics
(the curator, 2026-12-28).

The cells and the stories are those of `code/harm_cells.py`. A row per practitioner, story and cell, for the practitioners
of the field who do or order an act of the cell that happened.

`aims`: what the person seeks in the acts of the cell that they do or order, and only in those: a researcher who makes a
weapon in another act is not selfish in research for it (the curator, 2026-12-28). Acts that were stopped are not read. They come from the purposes and the
motives of the acts, as in the settled codings (`code/codification/derive_common.py`), but for what is made, which does
not tell what its maker seeks (the curator, 2026-12-28):

- food, labour, spectacle, material or spare parts are no aim: it is money (`commercial`) only with the motive `wealth`;
- a weapon made by somebody of an army is `military`; by others it is to harm (`malevolent`), unless it is also to protect
  or contain, or they only follow orders (their one motive); `cruelty` always is.

`intention`, from the practitioner's own point of view (the curator, 2026-12-28: a eugenicist who believes he helps
humanity means well, and so does somebody who wants to cure a loved one):

- `good`: to help (`benevolent`), for knowledge (`curiosity`) or for a cause (`ideological`);
- `selfish`, to harm too: money, power, revenge, harm, or prestige: `reputation` or `ambition` among the motives of the
  acts of the cell they do themselves (ambition is `curiosity` too, by the sheets: knowledge and fame are one aim there);
- a private goal (`personal`) is good when it is for a loved one: with `benevolent` in the cell, or with `love` or
  `compassion` among the motives of any act they do in the story; else it is selfish (the session's reading of the ruling);
- an army that defends means well and one that invades is selfish (the curator, 2026-12-28). Which it is was read in the
  plots by a session (`--armies`); `not_told`: not in that table, as the plot does not tell or was not read for it; then
  the other aims decide;
- `mixed`: both; `not_stated`: neither. Self-preservation, jealousy and pleasure are not counted as either.

The motives are coded by act: when several people do it together, each has all of them.

`turns_out`: how the work of the field turns out in the whole work, as the coders judged it (`intervention_outcome`). It is
one judgement for a work, also for a series told in several storylines, and the same for both cells of genetics.

Reads what `code/harm_cells.py` reads, the practitioners and works tables, each work's `derived.json` in nature and medicine,
and the stances of the armies. Writes one CSV, in the order of `harm_cells.Cell`, each cell sorted by work, storyline and person.

Run: uv run code/practitioner_intentions.py --tables DIR --medicine FILE --nature FILE --armies FILE --out FILE
     [--codings DIR] [--medical-codings DIR]
"""

import argparse
import csv
import json
from collections import Counter, defaultdict
from collections.abc import Collection, Iterable, Mapping
from collections.abc import Set as AbstractSet
from dataclasses import astuple, dataclass, fields
from enum import StrEnum
from pathlib import Path
from typing import cast

import harm_cells as C
import research_storylines as R


class Intention(StrEnum):
    GOOD = "good"
    MIXED = "mixed"
    SELFISH = "selfish"
    NOT_STATED = "not_stated"


class Stance(StrEnum):
    """Of a practitioner with a military aim; the last two are not in the table of the armies."""

    DEFENDS = "defends"
    INVADES = "invades"
    NOT_TOLD = "not_told"
    NOT_ARMY = "not_applicable"


_BENEVOLENT, _PERSONAL, _MILITARY = "benevolent", "personal", "military"
_NOT_STATED = "not_stated"
_DEFENCE = frozenset({"protect", "contain"})
_WEAPON, _ORDERS = "weapon", "orders"
# The aims of the settled codings (PURPOSE_CLASS and MOTIVE_CLASS of code/codification/derive_common.py) without those of
# the products, and without the weapons, which `find_aims` judges.
_AIM_OF_PURPOSE = frozendict(
    heal=_BENEVOLENT, relieve=_BENEVOLENT, protect=_BENEVOLENT, contain=_BENEVOLENT, punish="revenge",
    control="power", mastery="power", know="curiosity", bond=_PERSONAL, reproduce=_PERSONAL, replicate=_PERSONAL,
    shape_heredity="ideological",
)  # fmt: skip
_AIM_OF_MOTIVE = frozendict(
    compassion=_BENEVOLENT, cruelty="malevolent", redress="revenge", wealth="commercial", power="power",
    curiosity="curiosity", ambition="curiosity", love=_PERSONAL, belief="ideological",
)  # fmt: skip
_GOOD_AIMS = frozenset({_BENEVOLENT, "curiosity", "ideological"})
_SELFISH_AIMS = frozenset({"commercial", "power", "revenge", "malevolent"})
_PRESTIGE = frozenset({"reputation", "ambition"})
_LOVED = frozenset({"love", "compassion"})
# The sheets' values (runs/shared/sheets/facts.md, section 5.8).
_MOTIVES = _PRESTIGE | _LOVED | {
    "wealth", "power", "curiosity", "pleasure", "self_preservation", "liberty", "jealousy", "redress", "cruelty",
    "belief", "orders", "obligation", "conscience", "drive", "not_stated", R.NA,
}  # fmt: skip
_OUTCOMES = frozenset({"positive", "mixed", "neutral", "negative"})
_YES_NO = frozenset({R.YES, R.NO})
_FIELD_OF_CELL = frozendict(
    {
        C.Cell.NATURE_RESEARCH: R.FIELD_OF["nature"],
        C.Cell.MEDICAL_RESEARCH: R.FIELD_OF["research"],
        C.Cell.MEDICAL_PRACTICE: R.FIELD_OF["treating"],
    }
)

type Armies = Mapping[tuple[str, str], Stance]


@dataclass(frozen=True, slots=True, kw_only=True)
class Practitioner:
    participant: str
    central: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Motives:
    """Of one person: in their acts of the cell, and in all their acts in the story."""

    of_cell: frozenset[str]
    of_story: frozenset[str]


@dataclass(frozen=True, slots=True, kw_only=True)
class Row:
    cell: str
    imdb_id: str
    unit: str
    title: str
    participant: str
    central: str
    aims: str
    prestige: str
    for_loved_one: str
    army: str
    intention: str
    turns_out: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ActMotives:
    """Who does an act (without who orders it) and why."""

    agents: frozenset[str]
    motives: frozenset[str]


@dataclass(frozen=True, slots=True, kw_only=True)
class Facts:
    """What the table needs of a work's facts: the motives of its acts, by their order, and who is of an army."""

    acts: frozendict[int, ActMotives]
    in_army: frozenset[str]


@dataclass(frozen=True, slots=True, kw_only=True)
class _Work:
    """A story of a cell with its practitioners, the folder of its facts and how the work turns out."""

    story: C.Story
    practitioners: tuple[Practitioner, ...]
    facts: Path
    turns_out: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Sources:
    tables: Path
    medicine: Path
    nature: Path
    armies: Path
    codings: Path
    medical_codings: Path


# ---- the intention ----


def find_aims(purposes: AbstractSet[str], motives: AbstractSet[str], *, in_army: bool) -> frozenset[str]:
    """What somebody seeks in an act, from its purposes and motives."""
    aims = {aim for purpose, aim in _AIM_OF_PURPOSE.items() if purpose in purposes}
    aims |= {aim for motive, aim in _AIM_OF_MOTIVE.items() if motive in motives}
    if _WEAPON in purposes:
        if in_army:
            aims.add(_MILITARY)
        elif not purposes & _DEFENCE and motives != {_ORDERS}:
            aims.add("malevolent")
    return frozenset(aims)


def is_for_loved_one(aims: AbstractSet[str], motives: Motives) -> bool:
    """Whether a private goal is for somebody else."""
    return _PERSONAL in aims and (_BENEVOLENT in aims or bool(motives.of_story & _LOVED))


def find_intention(aims: AbstractSet[str], motives: Motives, stance: Stance) -> Intention:
    for_loved_one = is_for_loved_one(aims, motives)
    good = bool(aims & _GOOD_AIMS) or for_loved_one or stance is Stance.DEFENDS
    selfish = (
        bool(aims & _SELFISH_AIMS)
        or bool(motives.of_cell & _PRESTIGE)
        or (_PERSONAL in aims and not for_loved_one)
        or stance is Stance.INVADES
    )
    if good and selfish:
        return Intention.MIXED
    if good:
        return Intention.GOOD
    return Intention.SELFISH if selfish else Intention.NOT_STATED


def find_motives(
    who: str, acts: Mapping[int, ActMotives], story: Collection[int], cell: AbstractSet[int]
) -> Motives:
    """The motives of somebody in the acts they do themselves, of the story and of the cell."""
    done = [order for order in story if who in acts[order].agents]
    return Motives(
        of_cell=frozenset(motive for order in done if order in cell for motive in acts[order].motives),
        of_story=frozenset(motive for order in done for motive in acts[order].motives),
    )


def _get_stance(key: tuple[str, str], aims: AbstractSet[str], armies: Armies) -> Stance:
    """Of a person (work and participant)."""
    if _MILITARY not in aims:
        return Stance.NOT_ARMY
    return armies.get(key, Stance.NOT_TOLD)


def make_rows(
    story: C.Story, practitioners: Iterable[Practitioner], facts: Facts, armies: Armies, turns_out: str
) -> tuple[Row, ...]:
    """The practitioners of a story who do or order an act of its cell."""
    rows = []
    for one in practitioners:
        who = one.participant
        mine = [act for act in story.acts if act.order in story.own and who in act.doers]
        if not mine:
            continue
        aims = frozenset(
            aim
            for act in mine
            for aim in find_aims(act.purposes, facts.acts[act.order].motives, in_army=who in facts.in_army)
        )
        motives = find_motives(who, facts.acts, [act.order for act in story.acts], story.own)
        stance = _get_stance((story.imdb_id, who), aims, armies)
        rows.append(
            Row(
                cell=story.cell.value,
                imdb_id=story.imdb_id,
                unit=story.unit,
                title=story.title,
                participant=who,
                central=one.central,
                aims="|".join(sorted(aims)) or _NOT_STATED,
                prestige=R.YES if motives.of_cell & _PRESTIGE else R.NO,
                for_loved_one=R.YES if is_for_loved_one(aims, motives) else R.NO,
                army=stance.value,
                intention=find_intention(aims, motives, stance).value,
                turns_out=turns_out,
            )
        )
    return tuple(rows)


# ---- reading ----


def read_armies(path: Path) -> dict[tuple[str, str], Stance]:
    """Whether each person of an army defends or invades, by work and person, where the plot tells it."""
    armies: dict[tuple[str, str], Stance] = {}
    for row in R.read_table(path, ("imdb_id", "who", "stance")):
        where = f"{path}: {row['imdb_id']}"
        stance = Stance(
            R.check_value(row["stance"], {Stance.DEFENDS.value, Stance.INVADES.value}, f"{where}: stance")
        )
        for who in row["who"].split("|"):
            if (row["imdb_id"], who) in armies:
                msg = f"{where}: {who} listed twice"
                raise ValueError(msg)
            armies[row["imdb_id"], who] = stance
    return armies


def _parse_practitioner(who: str, central: object, where: str) -> Practitioner:
    return Practitioner(
        participant=who, central=R.check_value(str(central), _YES_NO, f"{where}: {who}: central")
    )


def read_facts(path: Path) -> Facts:
    with path.open(encoding="utf-8") as handle:
        facts = cast("dict[str, list[Mapping[str, object]]]", json.load(handle))  # the settled files' format
    return Facts(
        acts=frozendict(
            {
                cast("int", act["order"]): ActMotives(
                    agents=R.parse_set(act["agents"]),
                    motives=frozenset(
                        R.check_values(
                            R.parse_set(act["motive"]), _MOTIVES, f"{path}, act {act['order']}: motive"
                        )
                    ),
                )
                for act in facts["actions"]
            }
        ),
        in_army=frozenset(  # an abstract participant (a law, a science) has no affiliation
            str(being["id"])
            for being in facts["participants"]
            if "abstract" not in being and _MILITARY in R.parse_set(being["affiliation"])
        ),
    )


def read_field(path: Path, field: str) -> tuple[tuple[Practitioner, ...], str]:
    """The practitioners of a field in a work of nature or medicine and how its work turns out, from its `derived.json`."""
    with path.open(encoding="utf-8") as handle:
        derived = cast(
            "dict[str, list[Mapping[str, object]]]", json.load(handle)
        )  # the settled files' format
    practitioners = tuple(
        _parse_practitioner(str(one["participant"]), one["central"], str(path))
        for one in derived["practitioners"]
        if one["field"] == field
    )
    R.check_unique((one.participant for one in practitioners), f"{path}: practitioners of {field}")
    outcomes = [str(one["intervention_outcome"]) for one in derived["by_field"] if one["field"] == field]
    if len(outcomes) != 1:
        msg = f"{path}: {len(outcomes)} outcomes of {field}, not one"
        raise ValueError(msg)
    return practitioners, R.check_value(outcomes[0], _OUTCOMES, f"{path}: {field}: intervention_outcome")


def read_genetic_practitioners(tables: Path) -> dict[tuple[str, str], list[Practitioner]]:
    """The practitioners of each storyline of genetics, by work and unit."""
    path = tables / "practitioners.csv"
    rows = R.read_table(path, ("imdb_id", "unit", "participant", "central"))
    R.check_unique(((row["imdb_id"], row["unit"], row["participant"]) for row in rows), str(path))
    found: defaultdict[tuple[str, str], list[Practitioner]] = defaultdict(list)
    for row in rows:
        where = f"{path}: {row['imdb_id']} {row['unit']}"
        found[row["imdb_id"], row["unit"]].append(
            _parse_practitioner(row["participant"], row["central"], where)
        )
    return dict(found)


def read_genetic_outcomes(tables: Path) -> dict[str, str]:
    path = tables / "works.csv"
    rows = R.read_table(path, ("imdb_id", "intervention_outcome"))
    R.check_unique((row["imdb_id"] for row in rows), str(path))
    return {row["imdb_id"]: row["intervention_outcome"] for row in rows}


def _read_listed_works(sources: Sources) -> tuple[_Work, ...]:
    """The works of nature and medicine."""
    works = []
    for cell, table in (
        (C.Cell.NATURE_RESEARCH, sources.nature),
        (C.Cell.MEDICAL_RESEARCH, sources.medicine),
        (C.Cell.MEDICAL_PRACTICE, sources.medicine),
    ):
        for story in C.read_listed_stories(table, sources.medical_codings, cell):
            folder = sources.medical_codings / story.imdb_id
            practitioners, turns_out = read_field(folder / "derived.json", _FIELD_OF_CELL[cell])
            works.append(
                _Work(
                    story=story,
                    practitioners=practitioners,
                    facts=folder / "facts.json",
                    turns_out=turns_out,
                )
            )
    return tuple(works)


def _read_genetic_works(sources: Sources) -> tuple[_Work, ...]:
    """The storylines of genetics with an act of each cell; a work without one may have no outcome."""
    practitioners = read_genetic_practitioners(sources.tables)
    outcomes = read_genetic_outcomes(sources.tables)
    works = []
    for story in C.read_genetics_stories(sources.tables, sources.codings):
        if not story.own:
            continue
        key = (story.imdb_id, story.unit)  # an own act is one a practitioner does, so there is one
        where = f"{sources.tables / 'works.csv'}: {story.imdb_id}: intervention_outcome"
        works.append(
            _Work(
                story=story,
                practitioners=tuple(practitioners[key]),
                facts=sources.codings / story.imdb_id / "facts.json",
                turns_out=R.check_value(outcomes[story.imdb_id], _OUTCOMES, where),
            )
        )
    return tuple(works)


def _check_armies(armies: Armies, rows: Iterable[Row], path: Path) -> None:
    """Each person with a stance has to be in some row; without a military aim there, the stance is not used."""
    lost = sorted(armies.keys() - {(row.imdb_id, row.participant) for row in rows})
    if lost:
        msg = f"{path}: no practitioner with an act of a cell for {lost}"
        raise ValueError(msg)


def read_rows(sources: Sources) -> tuple[Row, ...]:
    armies = read_armies(sources.armies)
    rows = [
        row
        for work in (*_read_listed_works(sources), *_read_genetic_works(sources))
        for row in make_rows(work.story, work.practitioners, read_facts(work.facts), armies, work.turns_out)
    ]
    _check_armies(armies, rows, sources.armies)
    order = [cell.value for cell in C.Cell]
    return tuple(
        sorted(rows, key=lambda row: (order.index(row.cell), row.imdb_id, row.unit, row.participant))
    )


def write_rows(rows: Iterable[Row], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow([field.name for field in fields(Row)])
        writer.writerows(astuple(row) for row in rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tables", type=Path, required=True)
    parser.add_argument("--medicine", type=Path, required=True)
    parser.add_argument("--nature", type=Path, required=True)
    parser.add_argument("--armies", type=Path, required=True)
    parser.add_argument("--codings", type=Path, default=R.CODINGS)
    parser.add_argument("--medical-codings", type=Path, default=R.MEDICAL_CODINGS)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = read_rows(
        Sources(
            tables=args.tables,
            medicine=args.medicine,
            nature=args.nature,
            armies=args.armies,
            codings=args.codings,
            medical_codings=args.medical_codings,
        )
    )
    write_rows(rows, args.out)
    print(f"{len(rows)} rows: {dict(sorted(Counter((row.cell, row.intention) for row in rows).items()))}")


if __name__ == "__main__":
    main()
