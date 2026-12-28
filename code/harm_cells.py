"""The table of the harm and the problems in the stories of seeking knowledge and of applying it, for nature, medicine
and genetics (the curator, 2026-12-28).

Five cells. Seeking knowledge: the study of nature, medical research, genetic research. Applying it: medical practice,
genetic technology (applied knowledge of nature was not collected). The stories, and the acts of their field that
happened, are those of `code/research_storylines.py`: the works of the naturalists' and the medical lists driven by the
activity, and the rated storylines of genetics. An own act of genetics is research when it is an experiment or aims to
learn (`know`), and technology when it is not, so a storyline can be in both cells. A story without an act of the cell
is not `counted` and has no answers.

What a harm is, for the work of the field (`Kind`):

- in the acts of the field done or ordered by somebody who practises it, stopped or not, their foresight says it: `sought` (meant, or the
  chosen means: quarantine takes away liberty), `accepted` (foreseen, as in a painful treatment), `unforeseen`, or
  `unclear` (contested or not stated);
- what nobody does, an animal does, or a being the field made or changed does without a practitioner, is `unforeseen`;
  but what a being made as a weapon does to others was `sought` when it means the harm, or when it comes straight from
  somebody's using it or setting it loose as a weapon; a weapon that gets loose or out of control is as any other being
  (the curator, 2026-12-28). Made or changed: a product of the field's acts, a being people altered, somebody modified or
  experimented on; a patient who is only treated is neither;
- harm meant or accepted in any other act is `outside` the work: a court that punishes a doctor, a thief of the
  invention, a practitioner's own crimes. Not meant, it is `unforeseen` too, or `unclear`.

Those who practise: in nature and medicine, the practitioners of the settled coding; in genetics, whoever does or orders
the storyline's own acts.

Which harms count:

- `by_own_acts`: those of the cell's own acts, to people. `harm`: also those of what the acts caused, however far, when
  the story blames them on the work: the act is among those the coders gave for a warning about the field, not counting
  the warnings the story shows to be unfounded (`rejected`). `harm_to_animals`: the same, to animals, plants, microbes,
  things and creatures that are not persons;
- not in medical practice what nobody does after a treatment (an illness, a complication), as in `code/story_harms.py`;
- not harm to life, body or liberty done only to protect or contain, to somebody who had done harm before; but what a
  being that was made does to its makers counts.

`problems`: the story's warnings about the field, each with what its harm is, `code:kind`. In genetics, those for which
the coders gave an act of the cell or one it caused; one can be in both cells, or in neither. An act given for it that
is told in another storyline of the series is not seen, as the acts are the storyline's. The kind is that of the harm in the
acts given for the warning, by the rules above, the most deliberate when there are several; in nature and medicine also
in acts that were stopped, as refused care is coded so. `not_told`: only voiced, or no harm in those acts, or only
harm of unclear intention or outside the work.

Reads what `code/research_storylines.py` reads, the naturalists' table (`code/nature_portrayals.py`), the table of the
warnings and the `warnings.json` of the works of nature and medicine. Writes one CSV, a row per story and cell, in the
order of `Cell`, each sorted by work and storyline; the several values of a slot are joined with `|`.

Run: uv run code/harm_cells.py --tables DIR --medicine FILE --nature FILE --out FILE [--codings DIR] [--medical-codings DIR]
"""

import argparse
import csv
import json
from collections import Counter, defaultdict
from collections.abc import Collection, Iterable, Mapping, Sequence
from collections.abc import Set as AbstractSet
from dataclasses import astuple, dataclass, fields
from enum import StrEnum
from pathlib import Path
from typing import cast

import research_storylines as R


class Cell(StrEnum):
    """Seeking knowledge, then applying it."""

    NATURE_RESEARCH = "nature_research"
    MEDICAL_RESEARCH = "medical_research"
    GENETIC_RESEARCH = "genetic_research"
    MEDICAL_PRACTICE = "medical_practice"
    GENETIC_TECHNOLOGY = "genetic_technology"


class Kind(StrEnum):
    """What a harm is for the work of the field; the first three from the most deliberate to the least."""

    SOUGHT = "sought"
    ACCEPTED = "accepted"
    UNFORESEEN = "unforeseen"
    OUTSIDE = "outside"
    UNCLEAR = "unclear"


_NONE, _NOT_TOLD = "none", "not_told"
_TOLD_KINDS = (Kind.SOUGHT, Kind.ACCEPTED, Kind.UNFORESEEN)  # the most deliberate first
_GENETIC_CELLS = frozenset({Cell.GENETIC_RESEARCH, Cell.GENETIC_TECHNOLOGY})
# The activity of the lists (`R.FIELD_OF`) of each other cell.
_ACTIVITIES = frozendict(
    {Cell.NATURE_RESEARCH: "nature", Cell.MEDICAL_RESEARCH: "research", Cell.MEDICAL_PRACTICE: "treating"}
)

# The sheets' values (runs/shared/sheets/facts.md, sections 3 and 5.7; warnings/warnings.md, section 2).
_KIND_OF = frozendict(
    intended=Kind.SOUGHT,
    foreseen=Kind.ACCEPTED,
    unforeseen=Kind.UNFORESEEN,
    not_applicable=Kind.UNFORESEEN,  # nobody meant it: an animal, an accident
    contested=Kind.UNCLEAR,
    not_stated=Kind.UNCLEAR,
)
_NOT_PEOPLE = frozenset({"animal", "plant", "microbe", "environment", "thing"})  # counted as animals
_CHANGED = frozenset({"cloned", "engineered", "altered", "selected", "assembled"})  # origins made by people
_MAKING = frozenset({"create", "modify"})  # the acts that make a weapon, without using it
_DEFENCE = frozenset({"protect", "contain"})  # the only purposes of an act of defence
_FORCE = frozenset({"life", "body", "liberty"})  # what defending oneself takes from the other (the curator)
_REJECTED, _VOICED = "rejected", "voiced"
_STANCES = frozenset({"endorsed", "open", _REJECTED})
_TOLD = frozenset({"shown", "both", _VOICED})


@dataclass(frozen=True, slots=True)
class Harm:
    victim: str
    domain: str
    foresight: str


@dataclass(frozen=True, slots=True)
class Warning:  # the sheets' word
    """A warning of a story: its code, the acts given for it, and whether it is `shown`, `voiced` or `both`."""

    code: str
    acts: frozenset[int]
    told: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Story:
    """A story in a cell. `harms`: of each act, by its order; `animals`, `changed` (by people) and `workers` (those who
    practise the field): ids of participants; `own`: the cell's acts; `of_field`: those of the whole field, in nature
    and medicine with the ones that were stopped."""

    cell: Cell
    imdb_id: str
    unit: str
    title: str
    acts: tuple[R.Act, ...]
    harms: frozendict[int, tuple[Harm, ...]]
    animals: frozenset[str]
    changed: frozenset[str]
    workers: frozenset[str]
    own: frozenset[int]
    of_field: frozenset[int]
    warnings: tuple[Warning, ...]


@dataclass(frozen=True, slots=True, kw_only=True)
class Row:
    cell: str
    imdb_id: str
    unit: str
    title: str
    counted: str
    by_own_acts: str
    harm: str
    harm_to_animals: str
    problems: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Sources:
    tables: Path
    medicine: Path
    nature: Path
    codings: Path
    medical_codings: Path


# ---- the kinds of harm ----


@dataclass(frozen=True, slots=True, kw_only=True)
class _Found:
    """A harm that counts: its act, what it is, and whether an animal has it."""

    order: int
    kind: Kind
    to_animal: bool


@dataclass(frozen=True, slots=True, kw_only=True)
class _Beings:
    """Who is who in what follows the work: the beings it made or changed, those made as weapons."""

    made: frozenset[str]
    weapons: frozenset[str]


def _find_reach(acts: Collection[R.Act], start: AbstractSet[int]) -> frozenset[int]:
    """These acts and what they caused, however far."""
    return frozenset(start) | R.find_effects(acts, start)


def _is_made(act: R.Act, patient: R.Patient, changed: AbstractSet[str]) -> bool:
    """Whether an act of the field makes this being or turns it into something else."""
    if patient.role != "affected":
        return patient.role == "product"
    return patient.participant in changed or act.kind == "modify" or act.experimental


def _find_beings(story: Story, start: AbstractSet[int]) -> _Beings:
    """The beings the acts of the field made or changed, and which of them an act of `start` meant as weapons."""
    return _Beings(
        made=frozenset(
            patient.participant
            for act in story.acts
            if act.order in story.of_field
            for patient in act.patients
            if _is_made(act, patient, story.changed)
        ),
        weapons=frozenset(
            patient.participant
            for act in story.acts
            if act.order in start and "weapon" in act.purposes
            for patient in act.patients
        ),
    )


def _find_first_harms(story: Story) -> dict[str, int]:
    """The first act in which each participant harms somebody."""
    first: dict[str, int] = {}
    for act in sorted(story.acts, key=lambda act: act.order):
        if story.harms[act.order]:
            for doer in act.doers:
                first.setdefault(doer, act.order)
    return first


def _is_defence(
    act: R.Act, harm: Harm, first_harms: Mapping[str, int], story: Story, made: AbstractSet[str]
) -> bool:
    """Harm done only to protect or contain, to somebody who had done harm before; not by a made being to its makers."""
    if harm.domain not in _FORCE or not act.purposes or act.purposes - _DEFENCE:
        return False
    if harm.victim not in first_harms or first_harms[harm.victim] >= act.order:
        return False
    return not (harm.victim in story.workers and act.doers & made)


def _is_weapon_used(act: R.Act, story: Story) -> bool:
    """Whether the act comes straight from one that uses or sets loose something as a weapon, not only makes it."""
    return any(
        cause.order in act.causes and "weapon" in cause.purposes and cause.kind not in _MAKING
        for cause in story.acts
    )


def _classify(act: R.Act, harm: Harm, story: Story, beings: _Beings) -> Kind:
    """What the harm is for the work of the field; `beings.weapons`: none unless the act follows from making them."""
    kind = _KIND_OF[harm.foresight]
    by_worker = bool(act.doers & story.workers)
    if by_worker and act.order in story.of_field:
        return kind
    if not by_worker:
        by_weapon = bool(act.doers & beings.made & beings.weapons) and harm.victim not in story.workers
        if by_weapon and (kind in (Kind.SOUGHT, Kind.ACCEPTED) or _is_weapon_used(act, story)):
            return Kind.SOUGHT
        if act.doers & beings.made or act.doers <= story.animals:  # nobody too
            return Kind.UNFORESEEN
    return Kind.OUTSIDE if kind in (Kind.SOUGHT, Kind.ACCEPTED) else kind


def _find_harms(story: Story, start: AbstractSet[int]) -> tuple[_Found, ...]:
    """The harms that count in the acts of `start` and in what they caused."""
    beings = _find_beings(story, start)
    after_weapons = _find_reach(
        story.acts, {act.order for act in story.acts if act.order in start and "weapon" in act.purposes}
    )
    unarmed = _Beings(made=beings.made, weapons=frozenset())
    first_harms, reach = _find_first_harms(story), _find_reach(story.acts, start)
    found = []
    for act in story.acts:
        by_nobody = not act.doers and act.order not in start
        if act.order not in reach or (story.cell is Cell.MEDICAL_PRACTICE and by_nobody):
            continue
        for harm in story.harms[act.order]:
            if not _is_defence(act, harm, first_harms, story, beings.made):
                known = beings if act.order in after_weapons else unarmed
                kind = _classify(act, harm, story, known)
                found.append(_Found(order=act.order, kind=kind, to_animal=harm.victim in story.animals))
    return tuple(found)


# ---- the problems ----


def _find_kinds_by_act(story: Story) -> Mapping[int, AbstractSet[Kind]]:
    """What the harms of each act are, for the warnings given for it."""
    start = story.own
    if (
        story.cell not in _GENETIC_CELLS
    ):  # whatever somebody does, stopped or not, as the warnings are the field's
        start = frozenset(act.order for act in story.acts if act.doers)
    kinds: defaultdict[int, set[Kind]] = defaultdict(set)
    for found in _find_harms(story, start):
        kinds[found.order].add(found.kind)
    return kinds


def _find_problems(story: Story) -> dict[str, str]:
    """What the harm of each warning is, by its code, sorted."""
    of_cell = _find_reach(story.acts, story.own)
    kinds_by_act = _find_kinds_by_act(story)
    kinds: dict[str, set[Kind]] = defaultdict(set)
    for warning in story.warnings:
        if story.cell in _GENETIC_CELLS and not warning.acts & of_cell:
            continue
        told = () if warning.told == _VOICED else warning.acts & kinds_by_act.keys()
        kinds[warning.code].update(kind for order in told for kind in kinds_by_act[order])
    return {
        code: next((kind.value for kind in _TOLD_KINDS if kind in kinds[code]), _NOT_TOLD)
        for code in sorted(kinds)
    }


# ---- the table ----


def _format_kinds(kinds: Iterable[Kind]) -> str:
    return "|".join(sorted(set(kinds))) or _NONE


def make_row(story: Story) -> Row:
    by_own_acts = harm = harm_to_animals = problems = R.NA
    if story.own:
        blamed = {order for warning in story.warnings for order in warning.acts}
        found = [one for one in _find_harms(story, story.own) if one.order in story.own | blamed]
        to_people = [one for one in found if not one.to_animal]
        by_own_acts = _format_kinds(one.kind for one in to_people if one.order in story.own)
        harm = _format_kinds(one.kind for one in to_people)
        harm_to_animals = _format_kinds(one.kind for one in found if one.to_animal)
        problems = "|".join(f"{code}:{kind}" for code, kind in _find_problems(story).items()) or _NONE
    return Row(
        cell=story.cell.value,
        imdb_id=story.imdb_id,
        unit=story.unit,
        title=story.title,
        counted=R.YES if story.own else R.NO,
        by_own_acts=by_own_acts,
        harm=harm,
        harm_to_animals=harm_to_animals,
        problems=problems,
    )


# ---- reading the codings ----


def _read_records(path: Path, key: str) -> list[Mapping[str, object]]:
    """The records a settled file has under `key`."""
    with path.open(encoding="utf-8") as handle:
        return cast("dict[str, list[Mapping[str, object]]]", json.load(handle))[
            key
        ]  # the settled files' format


def _parse_set(value: object) -> frozenset[str]:
    """A slot with one value or several."""
    return frozenset({value} if isinstance(value, str) else cast("list[str]", value))  # the facts' format


def _check_value(value: str, allowed: Collection[str], where: str) -> str:
    if value not in allowed:
        msg = f"{where}: {value!r} not in {sorted(allowed)}"
        raise ValueError(msg)
    return value


def parse_harms(actions: Iterable[Mapping[str, object]], path: Path) -> frozendict[int, tuple[Harm, ...]]:
    """The harms of each act, by its order, of the facts at `path`."""
    harms = {}
    for act in actions:
        patients = cast("list[Mapping[str, object]]", act["patients"])  # the facts' format
        where = f"{path}, act {act['order']}: foresight"
        harms[cast("int", act["order"])] = tuple(
            Harm(str(patient["id"]), outcome["domain"], _check_value(outcome["foresight"], _KIND_OF, where))
            for patient in patients
            for outcome in cast("list[Mapping[str, str]]", patient["outcomes"])
            if outcome["valence"] == "harm"
        )
    return frozendict(harms)


@dataclass(frozen=True, slots=True, kw_only=True)
class _Facts:
    actions: tuple[Mapping[str, object], ...]
    harms: frozendict[int, tuple[Harm, ...]]
    animals: frozenset[str]
    changed: frozenset[str]


def _read_facts(path: Path) -> _Facts:
    """What the table needs of the facts; an abstract participant (a law, a science) has no kind and no origin."""
    actions = tuple(_read_records(path, "actions"))
    beings = [being for being in _read_records(path, "participants") if "abstract" not in being]
    return _Facts(
        actions=actions,
        harms=parse_harms(actions, path),
        animals=frozenset(
            str(being["id"])
            for being in beings
            if _parse_set(being["kind"]) <= _NOT_PEOPLE and being["mind"] != "person"
        ),
        changed=frozenset(str(being["id"]) for being in beings if _parse_set(being["origin"]) & _CHANGED),
    )


def _make_warning(entry: Mapping[str, str], acts: Iterable[int], where: str) -> Warning:
    told = _check_value(entry["how"], _TOLD, f"{where}: {entry['warning']}: how")
    return Warning(code=entry["warning"], acts=frozenset(acts), told=told)


def _is_founded(entry: Mapping[str, str], where: str) -> bool:
    return _check_value(entry["stance"], _STANCES, f"{where}: {entry['warning']}: stance") != _REJECTED


def _check_acts(warnings: Iterable[Warning], facts: _Facts, where: str) -> None:
    """The acts given for the warnings have to be in the facts of the work."""
    for warning in warnings:
        missing = sorted(warning.acts - facts.harms.keys())
        if missing:
            msg = f"{where}: {warning.code} is given for acts {missing}, not in the facts"
            raise ValueError(msg)


def _read_field_warnings(path: Path, field: str) -> tuple[Warning, ...]:
    """The warnings of a work about a field, but for those it shows to be unfounded."""
    found = []
    for record in _read_records(path, "entries"):
        entry = cast("Mapping[str, str]", record)  # but for the two slots cast below
        if field in _parse_set(record["field"]) and _is_founded(entry, str(path)):
            found.append(_make_warning(entry, cast("list[int]", record["acts"]), str(path)))
    return tuple(found)


def _read_listed_stories(table: Path, codings: Path, cell: Cell) -> tuple[Story, ...]:
    """The works of nature or of medicine judged by the activity of the cell, sorted by work."""
    field = R.FIELD_OF[_ACTIVITIES[cell]]
    stories: list[Story] = []
    for storyline in R.read_medical_storylines(table, codings, _ACTIVITIES[cell]):
        folder = codings / storyline.imdb_id
        facts = _read_facts(folder / "facts.json")
        practitioners = _read_records(folder / "derived.json", "practitioners")
        warnings = _read_field_warnings(folder / "warnings.json", field)
        _check_acts(warnings, facts, str(folder / "warnings.json"))
        stories.append(
            Story(
                cell=cell,
                imdb_id=storyline.imdb_id,
                unit=storyline.unit,
                title=storyline.title,
                acts=storyline.acts,
                harms=facts.harms,
                animals=facts.animals,
                changed=facts.changed,
                workers=frozenset(str(one["participant"]) for one in practitioners if one["field"] == field),
                own=storyline.own,
                of_field=R.find_field_acts(facts.actions, field, folder / "facts.json"),
                warnings=warnings,
            )
        )
    return tuple(stories)


def _read_genetic_warnings(tables: Path) -> Mapping[tuple[str, str], Sequence[Warning]]:
    """The warnings of each storyline, by work and unit, but for those it shows to be unfounded."""
    path = tables / "warnings.csv"
    storylines = {
        (row["imdb_id"], row["unit"]) for row in R.read_table(tables / "units.csv", ("imdb_id", "unit"))
    }
    works = {row["imdb_id"] for row in R.read_table(tables / "works.csv", ("imdb_id",))}
    in_units = {imdb_id for imdb_id, _ in storylines}
    storylines |= {(imdb_id, R.NA) for imdb_id in works - in_units}
    found: defaultdict[tuple[str, str], list[Warning]] = defaultdict(list)
    for row in R.read_table(path, ("imdb_id", "unit", "warning", "how", "stance", "acts")):
        key = (row["imdb_id"], row["unit"])
        where = f"{path}: {key[0]} {key[1]}"
        if key not in storylines:
            msg = f"{where}: a storyline that is not in the tables of works and units"
            raise ValueError(msg)
        if _is_founded(row, where):
            acts = [int(order) for order in row["acts"].split("|")] if row["acts"] else []
            found[key].append(_make_warning(row, acts, where))
    return found


def read_genetics_stories(tables: Path, codings: Path) -> tuple[Story, ...]:
    """Every rated storyline of genetics, in research and again in technology, sorted by cell, work and unit."""
    warnings = _read_genetic_warnings(tables)
    stories: list[Story] = []
    for storyline in R.read_genetics_storylines(tables, codings):
        facts = _read_facts(codings / storyline.imdb_id / "facts.json")
        own = [act for act in storyline.acts if act.order in storyline.own]
        research = frozenset(act.order for act in own if act.experimental or "know" in act.purposes)
        key = (storyline.imdb_id, storyline.unit)
        told = tuple(warnings[key]) if key in warnings else ()
        _check_acts(told, facts, f"{tables / 'warnings.csv'}: {storyline.imdb_id} {storyline.unit}")
        stories += [
            Story(
                cell=cell,
                imdb_id=storyline.imdb_id,
                unit=storyline.unit,
                title=storyline.title,
                acts=storyline.acts,
                harms=facts.harms,
                animals=facts.animals,
                changed=facts.changed,
                workers=frozenset(doer for act in own for doer in act.doers),
                own=acts,
                of_field=storyline.own,
                warnings=told,
            )
            for cell, acts in (
                (Cell.GENETIC_RESEARCH, research),
                (Cell.GENETIC_TECHNOLOGY, storyline.own - research),
            )
        ]
    return tuple(stories)


def write_rows(rows: Iterable[Row], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow([field.name for field in fields(Row)])
        writer.writerows(astuple(row) for row in rows)


def run(sources: Sources, out: Path) -> None:
    stories = (
        *_read_listed_stories(sources.nature, sources.medical_codings, Cell.NATURE_RESEARCH),
        *_read_listed_stories(sources.medicine, sources.medical_codings, Cell.MEDICAL_RESEARCH),
        *_read_listed_stories(sources.medicine, sources.medical_codings, Cell.MEDICAL_PRACTICE),
        *read_genetics_stories(sources.tables, sources.codings),
    )
    order = tuple(Cell)
    rows = [
        make_row(story)
        for story in sorted(stories, key=lambda story: (order.index(story.cell), story.imdb_id, story.unit))
    ]
    write_rows(rows, out)
    print(f"{len(rows)} rows: {dict(sorted(Counter((row.cell, row.counted) for row in rows).items()))}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tables", type=Path, required=True)
    parser.add_argument("--medicine", type=Path, required=True)
    parser.add_argument("--nature", type=Path, required=True)
    parser.add_argument("--codings", type=Path, default=R.CODINGS)
    parser.add_argument("--medical-codings", type=Path, default=R.MEDICAL_CODINGS)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    sources = Sources(
        tables=args.tables,
        medicine=args.medicine,
        nature=args.nature,
        codings=args.codings,
        medical_codings=args.medical_codings,
    )
    run(sources, args.out)


if __name__ == "__main__":
    main()
