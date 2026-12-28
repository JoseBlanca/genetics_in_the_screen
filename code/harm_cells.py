"""The table of the harm and the problems in the stories of seeking knowledge and of applying it, for nature, medicine
and genetics (the curator, 2026-12-28).

Five cells. Seeking knowledge: the study of nature, medical research, genetic research. Applying it: medical practice,
genetic technology (applied knowledge of nature was not collected). The stories, and the acts of their field that
happened, are those of `code/research_storylines.py`: the works of the naturalists' and the medical lists driven by the
activity, and the rated storylines of genetics. An own act of genetics is research when it is an experiment or aims to
learn (`know`), and technology when it is not, so a storyline can be in both cells. A story without an act of the cell
is not `counted` and has no answers.

What a harm is, for the work of the field (`Kind`):

- in the acts of the field done or ordered by somebody who practises it, their foresight says it: `sought` (meant, or
  the chosen means: quarantine takes away liberty), `accepted` (foreseen, as in a painful treatment), `unforeseen`, or
  `unclear` (contested or not stated); also in the acts of the field that were stopped;
- what nobody does, an animal does, or a being the field made or changed does without a practitioner, is `unforeseen`;
  but what a being made as a weapon does to others than those who practise the field was `sought` when it means the harm,
  also after it escaped, or when the harm comes straight from somebody's using it or setting it loose as a weapon;
  without either, a weapon that gets loose or out of control is as any other being (the curator, 2026-12-28). Made or
  changed: a product of the field's acts, a being people altered, somebody modified or experimented on, from that act
  on; not a patient who is only treated. One who practises the field and was changed counts so too, for what they do
  afterwards that is not the work of the field, unless with another who was not changed;
- being affected by an act that modifies is not enough to be changed (the curator, 2026-12-28): the coding lists there
  also those the change of another harms or helps, as a mother whose unborn child is infected. The coding shows a change
  by the origin (made by people, or born with their help), by being made in the story, by a change of origin, kind or
  genes, or by an altered genome, anywhere in the work. The rest were read one by one (`--changed-beings`), as were acts
  that failed or were stopped; what was read goes before what the coding shows, and somebody neither shown nor read
  raises. Whoever an experiment is done on counts whether or not it changed them;
- harm meant or accepted in any other act is `outside` the work: a court that punishes a doctor, a thief of the
  invention, a practitioner's own crimes. Not meant, it is `unforeseen` too, or `unclear`.

Those who practise: in nature and medicine, the practitioners of the settled coding; in genetics, whoever does or orders
the storyline's own acts.

Which harms count:

- in genetics, the harm of an act of the field counts only in the cell of the act, research or technology, not also in
  the other whose acts caused it (the curator, 2026-12-28);
- `by_own_acts`: those of the cell's own acts, to people. `harm`: also those of what the acts caused, however far, when
  the story blames them on the work: the act is among those the coders gave for a warning about the field, not counting
  the warnings the story shows to be unfounded (`rejected`). `harm_to_animals`: the same, to animals, plants, microbes,
  things and creatures that are not persons;
- not in medical practice what nobody does after a treatment (an illness, a complication), as in `code/story_harms.py`;
- not harm to life, body or liberty done only to protect or contain, to somebody who had done harm before, also when it
  is an act of the field (locking up a creature that killed); but what a being that was made does to its makers counts.

`problems`: the story's warnings about the field, each with what its harm is, `code:kind`. In genetics, those for which
the coders gave an act of the cell or one it caused; one can be in both cells, or in neither. An act given for it that
is told in another storyline of the series is not seen, as the acts are the storyline's. The kind is that of the harm in the
acts given for the warning, to people or to animals, by the rules above, the most deliberate when there are several; in
nature and medicine whatever act somebody does is seen, also when the field's acts did not cause it or it was stopped,
as refused care is coded so. `no_kind`: only voiced, or no harm that counts in those acts, or only harm of unclear
intention or outside the work. `n_warnings`: all the warnings of the story but the unfounded; `n_left_out`: those that
are not in `problems`, for they are about another field or have no act of the cell nor one it caused.

An `experimental` that is `not_stated` is read as no, and a purpose that is `not_stated` as technology.

Reads what `code/research_storylines.py` reads, the naturalists' table (`code/nature_portrayals.py`), the table of the
warnings, the `warnings.json` of the works of nature and medicine, and who was changed in the acts the coding leaves
open (`source_data/changed_beings.csv`, by work, being and act, with the reason). Writes one CSV, a row per story and cell, in the
order of `Cell`, each sorted by work and storyline; the several values of a slot are joined with `|`.

Run: uv run code/harm_cells.py --tables DIR --medicine FILE --nature FILE --changed-beings FILE --out FILE
    [--codings DIR] [--medical-codings DIR]
"""

import argparse
import csv
import json
from collections import Counter, defaultdict
from collections.abc import Collection, Iterable, Mapping, Sequence
from collections.abc import Set as AbstractSet
from dataclasses import astuple, dataclass, fields, replace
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


_ALWAYS = -1  # before every act of the story
_NONE, _NO_KIND = "none", "no_kind"
_KINDS_OF_PROBLEMS = (Kind.SOUGHT, Kind.ACCEPTED, Kind.UNFORESEEN)  # the most deliberate first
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
_OPEN = frozenset({"contested", "not_stated"})
_KINDS = _NOT_PEOPLE | _OPEN | {"human", "alien", "machine", "supernatural"}
_MINDS = _OPEN | {"person", "sentient", "non_sentient", R.NA}
_CHANGED = frozenset({"cloned", "engineered", "altered", "selected", "assembled"})  # origins made by people
_ORIGINS = _CHANGED | _OPEN | {"natural", "assisted", R.NA}
# What shows, in the coding, that a being was itself changed: made by people or born with their help, or a change of what it is.
_EVIDENT_ORIGINS = _CHANGED | {"assisted"}
_EVIDENT_TRAITS = frozenset({"origin", "kind", "genetic_status", "variant_origin"})
_EVERY_ACT = "all"  # a decision about a being in the whole work, not in one act
_DECISIONS = frozendict(yes=True, no=False)
_NOBODY_KNOWN = _OPEN | {"the_work"}  # doers that are no participant
_MAKING = frozenset({"create", "modify"})  # the acts that make a weapon, without using it
_DEFENCE = frozenset({"protect", "contain"})  # the only purposes of an act of defence
_FORCE = frozenset({"life", "body", "liberty"})  # what defending oneself takes from the other (the curator)
_REJECTED, _VOICED = "rejected", "voiced"
_STANCES = frozenset({"endorsed", "open", _REJECTED})
_WAYS = frozenset({"shown", "both", _VOICED})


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
    how: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Story:
    """A story in a cell. `harms`: of each act, by its order; `animals`, `changed` (by people) and `workers` (those who
    practise the field): ids of participants; `unchanged`: those an act of changing affects without changing them, by act
    and id (as read, those the coding does not show as changed; `merge_decisions` settles them); `own`: the cell's acts;
    `of_field`: those of the whole field, with the ones that were stopped; `of_other_cell`: of these, in genetics, the
    ones of the other cell; `warnings`: those about the field, and `n_of_other_fields` the rest."""

    cell: Cell
    imdb_id: str
    unit: str
    title: str
    acts: tuple[R.Act, ...]
    harms: frozendict[int, tuple[Harm, ...]]
    animals: frozenset[str]
    changed: frozenset[str]
    unchanged: frozenset[tuple[int, str]]
    workers: frozenset[str]
    own: frozenset[int]
    of_field: frozenset[int]
    of_other_cell: frozenset[int]
    warnings: tuple[Warning, ...]
    n_of_other_fields: int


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
    n_warnings: int
    n_left_out: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Sources:
    tables: Path
    medicine: Path
    nature: Path
    codings: Path
    medical_codings: Path
    changed_beings: Path


# ---- the kinds of harm ----


@dataclass(frozen=True, slots=True, kw_only=True)
class _Found:
    """A harm that counts: its act, what it is, and whether an animal has it."""

    order: int
    kind: Kind
    to_animal: bool


@dataclass(frozen=True, slots=True, kw_only=True)
class _Beings:
    """Who is who in what follows the work: the beings it made or changed, with the act that first did (`_ALWAYS` when
    people had changed them already), and those made as weapons."""

    made: frozendict[str, int]
    weapons: frozenset[str]


def _find_reach(acts: Collection[R.Act], start: AbstractSet[int]) -> frozenset[int]:
    """These acts and what they caused, however far."""
    return frozenset(start) | R.find_effects(acts, start)


def _is_made(act: R.Act, patient: R.Patient, story: Story) -> bool:
    """Whether an act of the field makes this being, experiments on it or turns it into something else."""
    if patient.role != "affected":
        return patient.role == "product"
    if patient.participant in story.changed or act.experimental:
        return True
    return act.kind == "modify" and (act.order, patient.participant) not in story.unchanged


def _find_beings(story: Story, start: AbstractSet[int]) -> _Beings:
    """The beings the acts of the field made or changed, and which of them an act of `start` meant as weapons."""
    made: dict[str, int] = {}
    for act in sorted(story.acts, key=lambda act: act.order):
        for patient in act.patients if act.order in story.of_field else ():
            if _is_made(act, patient, story):
                made.setdefault(
                    patient.participant, _ALWAYS if patient.participant in story.changed else act.order
                )
    return _Beings(
        made=frozendict(made),
        weapons=frozenset(
            patient.participant
            for act in story.acts
            if act.order in start and "weapon" in act.purposes
            for patient in act.patients
        ),
    )


def _find_made_doers(act: R.Act, beings: _Beings) -> frozenset[str]:
    """Those who do the act and had been made or changed before it."""
    return frozenset(doer for doer in act.doers if doer in beings.made and beings.made[doer] < act.order)


def _find_first_harms(story: Story) -> dict[str, int]:
    """The first act in which each participant harms somebody."""
    first: dict[str, int] = {}
    for act in sorted(story.acts, key=lambda act: act.order):
        if story.harms[act.order]:
            for doer in act.doers:
                first.setdefault(doer, act.order)
    return first


def _is_defence(
    act: R.Act, harm: Harm, first_harms: Mapping[str, int], story: Story, beings: _Beings
) -> bool:
    """Harm done only to protect or contain, to somebody who had done harm before; not by a made being to its makers."""
    if harm.domain not in _FORCE or not act.purposes or act.purposes - _DEFENCE:
        return False
    if harm.victim not in first_harms or first_harms[harm.victim] >= act.order:
        return False
    return not (harm.victim in story.workers and _find_made_doers(act, beings))


def _is_weapon_used(act: R.Act, story: Story) -> bool:
    """Whether the act comes straight from one that uses or sets loose something as a weapon, not only makes it."""
    return any(
        cause.order in act.causes and "weapon" in cause.purposes and cause.kind not in _MAKING
        for cause in story.acts
    )


def _find_kind(act: R.Act, harm: Harm, story: Story, beings: _Beings) -> Kind:
    """What the harm is for the work of the field."""
    kind = _KIND_OF[harm.foresight]
    workers = act.doers & story.workers
    if workers and act.order in story.of_field:
        return kind
    made = _find_made_doers(act, beings)
    if workers and workers <= made:  # changed by the work, as the scientist who tries the serum
        return Kind.UNFORESEEN
    if not workers:
        by_weapon = bool(made & beings.weapons) and harm.victim not in story.workers
        if by_weapon and (kind is Kind.SOUGHT or _is_weapon_used(act, story)):
            return Kind.SOUGHT
        if made or act.doers <= story.animals:  # nobody too
            return Kind.UNFORESEEN
    return Kind.OUTSIDE if kind in (Kind.SOUGHT, Kind.ACCEPTED) else kind


def _find_harms(story: Story, start: AbstractSet[int]) -> tuple[_Found, ...]:
    """The harms that count in the acts of `start` and in what they caused."""
    beings = _find_beings(story, start)
    first_harms, reach = _find_first_harms(story), _find_reach(story.acts, start)
    found = []
    for act in story.acts:
        by_nobody = not act.doers and act.order not in start
        if (
            act.order not in reach
            or act.order in story.of_other_cell
            or (story.cell is Cell.MEDICAL_PRACTICE and by_nobody)
        ):
            continue
        for harm in story.harms[act.order]:
            if not _is_defence(act, harm, first_harms, story, beings):
                kind = _find_kind(act, harm, story, beings)
                found.append(_Found(order=act.order, kind=kind, to_animal=harm.victim in story.animals))
    return tuple(found)


# ---- the problems ----


def _find_kinds_by_act(story: Story) -> Mapping[int, AbstractSet[Kind]]:
    """What the harms of each act are, for the warnings given for it."""
    start = story.own
    if story.cell not in _GENETIC_CELLS:  # whatever somebody does, as the warnings are the field's
        start = frozenset(act.order for act in story.acts if act.doers)
    kinds: defaultdict[int, set[Kind]] = defaultdict(set)
    for found in _find_harms(story, start):
        kinds[found.order].add(found.kind)
    return kinds


def _find_cell_warnings(story: Story) -> tuple[Warning, ...]:
    """The warnings of the cell: in genetics, those with an act of the cell or one it caused."""
    if story.cell not in _GENETIC_CELLS:
        return story.warnings if story.own else ()
    of_cell = _find_reach(story.acts, story.own)
    return tuple(warning for warning in story.warnings if warning.acts & of_cell)


def _find_problems(story: Story) -> dict[str, str]:
    """What the harm of each warning of the cell is, by its code, sorted."""
    kinds_by_act = _find_kinds_by_act(story)
    kinds: dict[str, set[Kind]] = defaultdict(set)
    for warning in _find_cell_warnings(story):
        shown = () if warning.how == _VOICED else warning.acts & kinds_by_act.keys()
        kinds[warning.code].update(kind for order in shown for kind in kinds_by_act[order])
    return {
        code: next((kind.value for kind in _KINDS_OF_PROBLEMS if kind in kinds[code]), _NO_KIND)
        for code in sorted(kinds)
    }


# ---- the table ----


def _format_kinds(kinds: Iterable[Kind]) -> str:
    return "|".join(sorted(set(kinds))) or _NONE


def make_row(story: Story) -> Row:
    by_own_acts = harm = harm_to_animals = problems = R.NA
    n_warnings = len(story.warnings) + story.n_of_other_fields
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
        n_warnings=n_warnings,
        n_left_out=n_warnings - len(_find_cell_warnings(story)),
    )


# ---- who an act of changing changes ----


type Decisions = Mapping[tuple[str, str, str], bool]


def merge_decisions(story: Story, decisions: Decisions) -> Story:
    """The story with who its acts of changing do not change, as decided by reading it; without a decision, as the coding
    shows, and where the coding shows nothing of somebody affected by an act of the field, it raises."""
    unchanged = set(story.unchanged)
    for act in story.acts:
        for patient in act.patients if act.kind == "modify" else ():
            who, pair = patient.participant, (act.order, patient.participant)
            keys = ((story.imdb_id, who, str(act.order)), (story.imdb_id, who, _EVERY_ACT))
            decided = next((decisions[key] for key in keys if key in decisions), None)
            if decided is not None:
                (unchanged.discard if decided else unchanged.add)(pair)
            elif pair in unchanged and act.order in story.of_field and not act.experimental:
                msg = (
                    f"{story.imdb_id}, act {act.order}: {who} is affected by a change and the coding does not show "
                    "whether it was changed; read it and decide in source_data/changed_beings.csv"
                )
                raise ValueError(msg)
    return replace(story, unchanged=frozenset(unchanged))


def _check_decisions(stories: Iterable[Story], decisions: Decisions) -> None:
    """Each decision about a work of the table has to match somebody affected by an act of changing there."""
    works, known = set[str](), set[tuple[str, str, str]]()
    for story in stories:
        works.add(story.imdb_id)
        for act in story.acts:
            for patient in act.patients if act.kind == "modify" else ():
                if patient.role == "affected":
                    known |= {
                        (story.imdb_id, patient.participant, key) for key in (str(act.order), _EVERY_ACT)
                    }
    idle = sorted(key for key in decisions if key[0] in works and key not in known)
    if idle:
        named = ", ".join(" ".join(key) for key in idle)
        msg = f"source_data/changed_beings.csv: {named}: no act of changing affects them in the stories of the work"
        raise ValueError(msg)


def read_decisions(path: Path) -> dict[tuple[str, str, str], bool]:
    """Whether a being was changed, by work, being and act (`all`: in the whole work)."""
    decisions: dict[tuple[str, str, str], bool] = {}
    for row in R.read_table(path, ("imdb_id", "being", "act", "changed")):
        key = (row["imdb_id"], row["being"], row["act"])
        where = f"{path}: {key[0]} {key[1]}"
        if key[2] != _EVERY_ACT and not key[2].isdecimal():
            msg = f"{where}: act {key[2]!r} is neither {_EVERY_ACT!r} nor a number"
            raise ValueError(msg)
        if key in decisions:
            msg = f"{where}: act {key[2]} is decided twice"
            raise ValueError(msg)
        decisions[key] = _DECISIONS[_check_value(row["changed"], _DECISIONS, f"{where}: changed")]
    return decisions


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


def _parse_slot(
    record: Mapping[str, object], slot: str, allowed: Collection[str], where: str
) -> frozenset[str]:
    """A slot of a participant, a practitioner or a warning; a missing one and an unknown value raise."""
    if slot not in record:
        msg = f"{where}: no slot {slot!r}"
        raise ValueError(msg)
    return frozenset(_check_value(value, allowed, f"{where}: {slot}") for value in _parse_set(record[slot]))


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
    unproven: frozenset[tuple[int, str]]


def _find_unproven(
    actions: Iterable[Mapping[str, object]], evident: Collection[str]
) -> frozenset[tuple[int, str]]:
    """Those affected by an act that modifies, by act and id, that the coding does not show as changed: somebody may only
    be harmed or helped by the change of another. Being made shows it, and so does a genome altered in the making."""
    affected: set[tuple[int, str]] = set()
    shown = set(evident)
    for act in actions:
        if act["act"] not in _MAKING:
            continue
        for patient in cast("list[Mapping[str, object]]", act["patients"]):  # the facts' format
            who = str(patient["id"])
            outcomes = cast("list[Mapping[str, str]]", patient["outcomes"])
            if patient["role"] == "product":
                shown.add(who)
            elif patient["role"] == "affected" and act["act"] == "modify":
                affected.add((cast("int", act["order"]), who))
                if any(outcome["domain"] == "genome" for outcome in outcomes):
                    shown.add(who)
    return frozenset(pair for pair in affected if pair[1] not in shown)


def _read_facts(path: Path) -> _Facts:
    """What the table needs of the facts; an abstract participant (a law, a science) has no kind and no origin."""
    actions = tuple(_read_records(path, "actions"))
    animals, changed, evident = set[str](), set[str](), set[str]()
    for being in _read_records(path, "participants"):
        if "abstract" in being:
            continue
        who, where = str(being["id"]), f"{path}, {being['id']}"
        kinds, mind = _parse_slot(being, "kind", _KINDS, where), _parse_slot(being, "mind", _MINDS, where)
        if kinds <= _NOT_PEOPLE and "person" not in mind:
            animals.add(who)
        origin = _parse_slot(being, "origin", _ORIGINS, where)
        if origin & _CHANGED:
            changed.add(who)
        traits = {change["trait"] for change in cast("list[Mapping[str, str]]", being["changes"])}
        if origin & _EVIDENT_ORIGINS or traits & _EVIDENT_TRAITS:
            evident.add(who)
    return _Facts(
        actions=actions,
        harms=parse_harms(actions, path),
        animals=frozenset(animals),
        changed=frozenset(changed),
        unproven=_find_unproven(actions, evident),
    )


def _make_warning(entry: Mapping[str, str], acts: Iterable[int], where: str) -> Warning:
    how = _check_value(entry["how"], _WAYS, f"{where}: {entry['warning']}: how")
    return Warning(code=entry["warning"], acts=frozenset(acts), how=how)


def _is_founded(entry: Mapping[str, str], where: str) -> bool:
    return _check_value(entry["stance"], _STANCES, f"{where}: {entry['warning']}: stance") != _REJECTED


def _check_acts(warnings: Iterable[Warning], facts: _Facts, where: str) -> None:
    """The acts given for the warnings have to be in the facts of the work."""
    for warning in warnings:
        missing = sorted(warning.acts - facts.harms.keys())
        if missing:
            msg = f"{where}: {warning.code} is given for acts {missing}, not in the facts"
            raise ValueError(msg)


def _read_field_warnings(path: Path, field: str) -> tuple[tuple[Warning, ...], int]:
    """The warnings of a work about a field and how many it has about others, but for those it shows to be unfounded."""
    found: list[Warning] = []
    n_of_others = 0
    for record in _read_records(path, "entries"):
        entry = cast("Mapping[str, str]", record)  # but for the two slots parsed and cast below
        about = _parse_slot(record, "field", R.FIELDS, f"{path}: {entry['warning']}")
        if not _is_founded(entry, str(path)):
            continue
        if field in about:
            found.append(_make_warning(entry, cast("list[int]", record["acts"]), str(path)))
        else:
            n_of_others += 1
    return tuple(found), n_of_others


def _read_workers(path: Path, field: str) -> frozenset[str]:
    """Those who practise the field."""
    return frozenset(
        str(one["participant"])
        for one in _read_records(path, "practitioners")
        if field in _parse_slot(one, "field", R.FIELDS, f"{path}: {one['participant']}")
    )


def read_listed_stories(table: Path, codings: Path, cell: Cell) -> tuple[Story, ...]:
    """The works of nature or of medicine judged by the activity of the cell, sorted by work."""
    field = R.FIELD_OF[_ACTIVITIES[cell]]
    stories: list[Story] = []
    for storyline in R.read_listed_storylines(table, codings, _ACTIVITIES[cell]):
        folder = codings / storyline.imdb_id
        facts = _read_facts(folder / "facts.json")
        warnings, n_of_other_fields = _read_field_warnings(folder / "warnings.json", field)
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
                unchanged=facts.unproven,
                workers=_read_workers(folder / "derived.json", field),
                own=storyline.own,
                of_field=storyline.own | storyline.stopped,
                of_other_cell=frozenset(),
                warnings=warnings,
                n_of_other_fields=n_of_other_fields,
            )
        )
    return tuple(stories)


def _parse_orders(cell: str, where: str) -> tuple[int, ...]:
    """The acts of a cell of the table of the warnings, joined with `|`."""
    orders = cell.split("|") if cell else []
    wrong = [order for order in orders if not order.isdecimal()]
    if wrong:
        msg = f"{where}: acts {wrong} are no numbers"
        raise ValueError(msg)
    return tuple(int(order) for order in orders)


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
            found[key].append(
                _make_warning(row, _parse_orders(row["acts"], f"{where}: {row['warning']}"), where)
            )
    return found


def read_genetics_stories(tables: Path, codings: Path) -> tuple[Story, ...]:
    """Every rated storyline of genetics, in research and again in technology, sorted by cell, work and unit."""
    warnings = _read_genetic_warnings(tables)
    stories: list[Story] = []
    for storyline in R.read_genetics_storylines(tables, codings):
        facts = _read_facts(codings / storyline.imdb_id / "facts.json")
        own = [act for act in storyline.acts if act.order in storyline.own]
        of_field = storyline.own | storyline.stopped
        to_learn = frozenset(
            act.order for act in storyline.acts if act.experimental or "know" in act.purposes
        )
        research = of_field & to_learn
        key = (storyline.imdb_id, storyline.unit)
        of_storyline = tuple(warnings[key]) if key in warnings else ()
        _check_acts(of_storyline, facts, f"{tables / 'warnings.csv'}: {storyline.imdb_id} {storyline.unit}")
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
                unchanged=facts.unproven,
                workers=frozenset(doer for act in own for doer in act.doers) - _NOBODY_KNOWN,
                own=of_cell & storyline.own,
                of_field=of_field,
                of_other_cell=of_field - of_cell,
                warnings=of_storyline,
                n_of_other_fields=0,
            )
            for cell, of_cell in (
                (Cell.GENETIC_RESEARCH, research),
                (Cell.GENETIC_TECHNOLOGY, of_field - research),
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
        *read_listed_stories(sources.nature, sources.medical_codings, Cell.NATURE_RESEARCH),
        *read_listed_stories(sources.medicine, sources.medical_codings, Cell.MEDICAL_RESEARCH),
        *read_listed_stories(sources.medicine, sources.medical_codings, Cell.MEDICAL_PRACTICE),
        *read_genetics_stories(sources.tables, sources.codings),
    )
    decisions = read_decisions(sources.changed_beings)
    _check_decisions(stories, decisions)
    order = tuple(Cell)
    rows = [
        make_row(merge_decisions(story, decisions))
        for story in sorted(stories, key=lambda story: (order.index(story.cell), story.imdb_id, story.unit))
    ]
    write_rows(rows, out)
    n_outside = sum(imdb_id not in {story.imdb_id for story in stories} for imdb_id, _, _ in decisions)
    print(f"{n_outside} of the {len(decisions)} decisions are about works outside the table")
    print(f"{len(rows)} rows: {dict(sorted(Counter((row.cell, row.counted) for row in rows).items()))}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tables", type=Path, required=True)
    parser.add_argument("--medicine", type=Path, required=True)
    parser.add_argument("--nature", type=Path, required=True)
    parser.add_argument("--codings", type=Path, default=R.CODINGS)
    parser.add_argument("--medical-codings", type=Path, default=R.MEDICAL_CODINGS)
    parser.add_argument("--changed-beings", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    sources = Sources(
        tables=args.tables,
        medicine=args.medicine,
        nature=args.nature,
        codings=args.codings,
        medical_codings=args.medical_codings,
        changed_beings=args.changed_beings,
    )
    run(sources, args.out)


if __name__ == "__main__":
    main()
