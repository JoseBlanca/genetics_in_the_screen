"""The table of the storylines of medical research and of genetics research, with what may go against them: people
misused, someone hurt, nobody who wants to help, nobody who benefits (the curator's question of 2026-12-27).

One rule for both fields, over the research's own acts, those that happened (not `stopped`):

- `misused`: a subject of these acts, other than whoever does or orders the act, was forced, deceived or not told
  (a consent of `_MISUSED`);
- `hurt`: harm to the body, life, mind or genome of somebody in these acts, or in the acts they caused, however
  far down the chain (`caused_by`); harm to a being these acts made is told apart, in `made_hurt`, unless one of them
  also uses the being (a role of `_USED`: then it is a subject like any other);
- `benefit`: the same as `hurt`, for benefits, whoever has them;
- `wants_to_help`: somebody who practises the field in the storyline, trained or not, has the aim `benevolent` among
  theirs.

What the answers leave open, to be counted by the analysis: `misused_in_research` (the misuse is in an act that is
itself research: in genetics the own acts include uses, attacks and releases), `consent_not_stated` (of some subject
of the own acts), `aims_not_stated` (of everybody who practises the field).

What the own acts caused is counted as the coders chained it: with what others did in response, what nobody does (an
illness, an accident) and the acts that were stopped, whose outcomes are at times real (care refused, and the death).

The own acts and the storylines (`read_listed_storylines` and `read_genetics_storylines`, which `code/story_harms.py`
uses too):

- medical research: the works of `code/medical_portrayals.py` judged by it; own acts, those of the field
  `medical_research` in `runs/shared/codings/<id>/facts.json`, whoever does them. Treating patients, for the harms only:
  the same, with the field `medical`; the naturalists' works (`code/harm_cells.py`): with `nature_study`;
- genetics: every rated storyline (a work, or each unit of a series coded in units); own acts, the genetic ones a
  practitioner of the storyline does or orders. One without them is `no_practice`; one where nobody trained (scientist
  or clinician) does an act that is experimental, seeks to know, makes or changes something is `no_research`.
  Neither is counted by the analysis. In a series coded in units each unit has its own acts only: what they cause in
  another unit, and research told in another, are not seen, as the portrayal is the unit's.

An `experimental` that is `not_stated` is read as no (3 acts of genetics on 2026-12-27).

Reads the codings tables (`works`, `units`, `actions`, `participants`, `practitioners`), the settled codings (the tables
do not have which act caused which) and the medical works' table. Writes one CSV, a row per storyline.

Run: uv run code/research_storylines.py --tables DIR --medicine FILE --out FILE [--codings DIR] [--medical-codings DIR]
"""

import argparse
import csv
import json
from collections import Counter, defaultdict
from collections.abc import Collection, Iterable, Mapping, Sequence
from collections.abc import Set as AbstractSet
from dataclasses import astuple, dataclass, fields
from pathlib import Path
from typing import cast

ROOT = Path(__file__).resolve().parent.parent
CODINGS = ROOT / "works" / "codings"
MEDICAL_CODINGS = ROOT / "runs" / "shared" / "codings"

NA, YES, NO = "not_applicable", "yes", "no"
MEDICAL, GENETICS = "medical_research", "genetics"
# Of the activities of the medical works' table and of the naturalists' (code/nature_portrayals.py).
FIELD_OF = frozendict(treating="medical", research=MEDICAL, nature="nature_study")
NO_PRACTICE, NO_RESEARCH = "no_practice", "no_research"
_NOT_COUNTED_WORKS = frozenset({"not_driving", "not_coded"})  # of the tables of the lists
_NOT_RATED = "not_rated"
_STOPPED = "stopped"  # an act that did not happen
_PRODUCT = "product"  # the role of a being the act makes
_USED = frozenset({"affected", "source", "carrier", "prevented"})  # the roles of those an act is done to
_NOT_STATED = "not_stated"
_BENEVOLENT = "benevolent"

# The sheets' values (runs/shared/sheets/facts.md, sections 5.6 and 5.7; the same in the genetics sheet).
_MISUSED = frozenset({"overridden", "unaware", "deceived", "coerced", "proxy_deceived"})
_CONSENTS = _MISUSED | {"agreed", "no_one", "proxy", _NOT_STATED, NA}
_ROLES = _USED | {_PRODUCT, "topic", "addressee"}
_BODILY = frozenset(
    {"body", "life", "mind", "genome"}
)  # the domains where a harm hurts (the session, 2026-12-27)
_DOMAINS = _BODILY | {"liberty", "bonds", "standing", "wealth", "reproduction", "none"}
_VALENCES = frozenset({"harm", "benefit", "none", _NOT_STATED})
_TRAINED = frozenset({"scientist", "clinician"})
_EXPERTISE = _TRAINED | {
    "investigator", "authority", "operative", "legal", "engineer", "lay", _NOT_STATED, NA,
}  # fmt: skip
_MAKING = frozenset({"create", "modify"})
_ACTS = _MAKING | {
    "transmit", "prevent", "damage", "care", "discover", "reveal", "conceal", "substitute", "argue", "use",
    "confine", "free", "rule", "raise", "accept", "reject", "halt",
}  # fmt: skip
_PURPOSES = frozenset(
    {
        "heal", "enhance", "relieve", "reproduce", "replicate", "shape_heredity", "spare_parts", "labour", "food",
        "spectacle", "material", "weapon", "control", "protect", "punish", "reward", "reform", "bond", "mastery",
        "contain", "know", "identify", "inform", "acquire", "preserve", "evade", "prove", _NOT_STATED, NA,
    }
)  # fmt: skip
_SUCCESSES = frozenset({"achieved", "partly", "failed", _STOPPED, "unresolved", _NOT_STATED, NA})
_YES_NO = frozenset({YES, NO})
FIELDS = frozenset(
    {
        "genetic", "medical", MEDICAL, "reproductive", "psychiatric", "psychological", "mind_not_stated",
        "veterinary", "nature_study", "none",
    }
)  # fmt: skip
_AIMS = frozenset(
    {
        _BENEVOLENT, "curiosity", "personal", "ideological", "power", "malevolent", "commercial", "revenge",
        "military", _NOT_STATED,
    }
)  # fmt: skip


@dataclass(frozen=True, slots=True, kw_only=True)
class Patient:
    participant: str
    role: str
    consent: str
    outcomes: frozenset[tuple[str, str]]

    def has_outcome(self, valence: str) -> bool:
        """Whether the act has an outcome of this valence for the body, life, mind or genome."""
        return any(domain in _BODILY and found == valence for domain, found in self.outcomes)


@dataclass(frozen=True, slots=True, kw_only=True)
class Act:
    order: int
    unit: str
    kind: str
    doers: frozenset[str]
    purposes: frozenset[str]
    experimental: bool
    happened: bool
    causes: frozenset[int]
    patients: tuple[Patient, ...]


@dataclass(frozen=True, slots=True, kw_only=True)
class Faults:
    misused: bool
    hurt: bool
    made_hurt: bool
    benefit: bool


@dataclass(frozen=True, slots=True, kw_only=True)
class Row:
    field: str
    imdb_id: str
    unit: str
    title: str
    portrayal: str
    counted: str
    misused: str
    hurt: str
    made_hurt: str
    wants_to_help: str
    benefit: str
    misused_in_research: str
    consent_not_stated: str
    aims_not_stated: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Storyline:
    """A story of a field, with its acts. `own`: the orders of the acts of the field that happened, and `stopped` those
    that did not; `research`: of
    those that are themselves research; `aims`: of everybody who practises the field in it."""

    field: str
    imdb_id: str
    unit: str
    title: str
    portrayal: str
    acts: tuple[Act, ...]
    own: frozenset[int]
    stopped: frozenset[int]
    research: frozenset[int]
    aims: frozenset[str]


# ---- reading the codings ----


def _parse_set(value: object) -> frozenset[str]:
    """A slot with one value or several."""
    return frozenset({value} if isinstance(value, str) else cast("list[str]", value))  # the facts' format


def _check_value(value: str, allowed: AbstractSet[str], where: str) -> str:
    if value not in allowed:
        msg = f"{where}: {value!r} not in {sorted(allowed)}"
        raise ValueError(msg)
    return value


def _check_values(values: AbstractSet[str], allowed: AbstractSet[str], where: str) -> AbstractSet[str]:
    for value in sorted(values):
        _check_value(value, allowed, where)
    return values


def _get_slot(record: Mapping[str, object], slot: str, where: str) -> object:
    if slot not in record:
        msg = f"{where}: no slot {slot!r}"
        raise ValueError(msg)
    return record[slot]


def _parse_patient(patient: Mapping[str, object], where: str) -> Patient:
    outcomes = cast("list[Mapping[str, str]]", patient["outcomes"])  # the facts' format
    if any(outcome["domain"] == "none" and outcome["valence"] in ("harm", "benefit") for outcome in outcomes):
        msg = f"{where}: {patient['id']} has a harm or a benefit of the domain none"
        raise ValueError(msg)
    return Patient(
        participant=str(patient["id"]),
        role=_check_value(str(patient["role"]), _ROLES, f"{where}: role"),
        consent=_check_value(str(patient["consent"]), _CONSENTS, f"{where}: consent"),
        outcomes=frozenset(
            (
                _check_value(outcome["domain"], _DOMAINS, f"{where}: domain"),
                _check_value(outcome["valence"], _VALENCES, f"{where}: valence"),
            )
            for outcome in outcomes
        ),
    )


def parse_act(act: Mapping[str, object], path: Path) -> Act:
    """An action of the facts at `path`."""
    where = f"{path}, act {act['order']}"
    experimental = _check_value(str(act["experimental"]), _YES_NO | {_NOT_STATED}, f"{where}: experimental")
    patients = cast("list[Mapping[str, object]]", act["patients"])  # the facts' format
    return Act(
        order=cast("int", act["order"]),  # the facts' format
        unit=str(_get_slot(act, "unit", where)),
        kind=_check_value(str(act["act"]), _ACTS, f"{where}: act"),
        doers=(_parse_set(act["agents"]) | _parse_set(act["instigator"])) - {"none"},
        purposes=frozenset(_check_values(_parse_set(act["purpose"]), _PURPOSES, f"{where}: purpose")),
        experimental=experimental == YES,
        happened=_check_value(str(act["success"]), _SUCCESSES, f"{where}: success") != _STOPPED,
        causes=frozenset(cast("list[int]", act["caused_by"])),  # the facts' format
        patients=tuple(_parse_patient(patient, where) for patient in patients),
    )


def _read_object(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8") as handle:
        return cast("dict[str, object]", json.load(handle))  # a settled file is a JSON object


def _read_actions(path: Path) -> list[Mapping[str, object]]:
    return cast("list[Mapping[str, object]]", _read_object(path)["actions"])


def _parse_acts(actions: Iterable[Mapping[str, object]], path: Path) -> tuple[Act, ...]:
    acts = tuple(parse_act(act, path) for act in actions)
    _check_unique((act.order for act in acts), f"{path}: acts")
    return acts


def _check_unique(keys: Iterable[object], where: str) -> None:
    twice = [key for key, n in Counter(keys).items() if n > 1]
    if twice:
        msg = f"{where} listed twice: {twice}"
        raise ValueError(msg)


def read_table(path: Path, columns: Sequence[str]) -> list[dict[str, str]]:
    """The rows of a CSV that has to have these columns, as text."""
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in columns if column not in (reader.fieldnames or ())]
        if missing:
            msg = f"{path}: missing columns {missing}"
            raise ValueError(msg)
        return list(reader)


def _parse_cell(cell: str, allowed: AbstractSet[str], where: str) -> frozenset[str]:
    """A cell with several values, joined with `|`."""
    return frozenset(_check_values(set(cell.split("|")), allowed, where))


# ---- the faults ----


def find_effects(acts: Iterable[Act], own: AbstractSet[int]) -> frozenset[int]:
    """The acts the own ones caused, directly or through others, without the own ones."""
    acts = tuple(acts)
    reached = set(own)
    while new := {act.order for act in acts if act.order not in reached and act.causes & reached}:
        reached |= new
    return frozenset(reached - own)


def find_made(acts: Iterable[Act], own: AbstractSet[int]) -> frozenset[str]:
    """The beings the own acts make and none of them uses."""
    patients = [patient for act in acts if act.order in own for patient in act.patients]
    used = {patient.participant for patient in patients if patient.role in _USED}
    return frozenset({patient.participant for patient in patients if patient.role == _PRODUCT} - used)


def find_faults(acts: Collection[Act], own: AbstractSet[int]) -> Faults:
    """What happens in the storyline's `own` acts of research (their orders) and in what they caused."""
    effects = find_effects(acts, own)
    in_own = [(act, patient) for act in acts if act.order in own for patient in act.patients]
    everybody = [patient for act in acts if act.order in own | effects for patient in act.patients]
    made = find_made(acts, own)
    harmed = {patient.participant for patient in everybody if patient.has_outcome("harm")}
    return Faults(
        misused=any(
            patient.consent in _MISUSED and patient.participant not in act.doers for act, patient in in_own
        ),
        hurt=bool(harmed - made),
        made_hurt=bool(harmed & made),
        benefit=any(patient.has_outcome("benefit") for patient in everybody),
    )


def _format_answer(*, answer: bool) -> str:
    return YES if answer else NO


def _make_row(storyline: Storyline) -> Row:
    acts, own, research, aims = storyline.acts, storyline.own, storyline.research, storyline.aims
    counted = YES if research else NO_RESEARCH if own else NO_PRACTICE
    faults = find_faults(acts, own)
    unstated = any(
        patient.consent == _NOT_STATED for act in acts if act.order in own for patient in act.patients
    )
    answers = (
        faults.misused,
        faults.hurt,
        faults.made_hurt,
        faults.benefit,
        find_faults(acts, research).misused,
        unstated,
    )
    cells = [NA if counted == NO_PRACTICE else _format_answer(answer=answer) for answer in answers]
    misused, hurt, made_hurt, benefit, misused_in_research, consent_not_stated = cells
    return Row(
        field=storyline.field,
        imdb_id=storyline.imdb_id,
        unit=storyline.unit,
        title=storyline.title,
        portrayal=storyline.portrayal,
        counted=counted,
        misused=misused,
        hurt=hurt,
        made_hurt=made_hurt,
        wants_to_help=_format_answer(answer=_BENEVOLENT in aims),
        benefit=benefit,
        misused_in_research=misused_in_research,
        consent_not_stated=consent_not_stated,
        aims_not_stated=_format_answer(answer=aims == {_NOT_STATED}),
    )


# ---- medicine ----


def _find_field_acts(actions: Iterable[Mapping[str, object]], field: str, path: Path) -> frozenset[int]:
    """The orders of the acts of a field."""
    orders = set()
    for act in actions:
        where = f"{path}, act {act['order']}: field"
        if field in _check_values(_parse_set(_get_slot(act, "field", where)), FIELDS, where):
            orders.add(cast("int", act["order"]))  # the facts' format
    return frozenset(orders)


def _read_medical_aims(path: Path, field: str) -> frozenset[str]:
    """The aims of everybody who practises the field."""
    aims: set[str] = set()
    for person in cast("list[Mapping[str, object]]", _read_object(path)["practitioners"]):
        if _check_value(str(person["field"]), FIELDS, f"{path}: field") == field:
            aims.update(_check_values(_parse_set(person["research_purpose"]), _AIMS, f"{path}: aim"))
    return frozenset(aims)


def read_listed_storylines(table: Path, codings: Path, activity: str) -> tuple[Storyline, ...]:
    """The works of the medical or of the naturalists' table judged by this activity (one of `FIELD_OF`), sorted by work."""
    field = FIELD_OF[activity]
    storylines = []
    for work in read_table(table, ("activity", "imdb_id", "title", "portrayal")):
        if (
            _check_value(work["activity"], FIELD_OF.keys(), f"{table}: {work['imdb_id']}: activity")
            != activity
            or work["portrayal"] in _NOT_COUNTED_WORKS
        ):
            continue
        folder = codings / work["imdb_id"]
        facts = folder / "facts.json"
        actions = _read_actions(facts)
        acts = _parse_acts(actions, facts)
        of_field = _find_field_acts(actions, field, facts)
        own = frozenset(act.order for act in acts if act.order in of_field and act.happened)
        storylines.append(
            Storyline(
                field=field,
                imdb_id=work["imdb_id"],
                unit=NA,
                title=work["title"],
                portrayal=work["portrayal"],
                acts=acts,
                own=own,
                stopped=of_field - own,
                research=own if field == MEDICAL else frozenset(),
                aims=_read_medical_aims(folder / "derived.json", field),
            )
        )
    return tuple(sorted(storylines, key=lambda storyline: storyline.imdb_id))


def make_medical_rows(medicine: Path, codings: Path) -> tuple[Row, ...]:
    """A row per work judged by its medical research, sorted by work."""
    return tuple(_make_row(storyline) for storyline in read_listed_storylines(medicine, codings, "research"))


# ---- genetics ----


@dataclass(frozen=True, slots=True, kw_only=True)
class _Told:
    """A rated storyline, before its acts are read."""

    imdb_id: str
    unit: str
    title: str
    portrayal: str


def _is_research(act: Act, trained: AbstractSet[str]) -> bool:
    return bool(act.doers & trained) and (act.experimental or "know" in act.purposes or act.kind in _MAKING)


def _make_genetics_storyline(
    told: _Told,
    acts: Sequence[Act],
    genetic: AbstractSet[int],
    aims: Mapping[str, AbstractSet[str]],
    trained: AbstractSet[str],
) -> Storyline:
    """`acts`: the work's; `genetic`: the orders of the genetic ones; `aims`: of each practitioner of the storyline."""
    here = tuple(act for act in acts if told.unit in (NA, act.unit))
    of_field = [act for act in here if act.order in genetic and act.doers & aims.keys()]
    own = [act for act in of_field if act.happened]
    return Storyline(
        field=GENETICS,
        imdb_id=told.imdb_id,
        unit=told.unit,
        title=told.title,
        portrayal=told.portrayal,
        acts=here,
        own=frozenset(act.order for act in own),
        stopped=frozenset(act.order for act in of_field if not act.happened),
        research=frozenset(act.order for act in own if _is_research(act, trained & aims.keys())),
        aims=frozenset(aim for found in aims.values() for aim in found),
    )


def _get_told(works: Iterable[Mapping[str, str]], units: Iterable[Mapping[str, str]]) -> list[_Told]:
    """The rated works, each series coded in units replaced by its units."""
    units_of = defaultdict(list)
    for unit in units:
        units_of[unit["imdb_id"]].append((unit["unit"], unit["overall_portrayal"]))
    return [
        _Told(imdb_id=work["imdb_id"], unit=unit, title=work["title"], portrayal=portrayal)
        for work in works
        if work["overall_portrayal"] != _NOT_RATED
        for unit, portrayal in units_of[work["imdb_id"]] or [(NA, work["overall_portrayal"])]
    ]


def _read_genetic(path: Path) -> dict[tuple[str, int], bool]:
    """Whether each act, by work and order, is genetic."""
    rows = read_table(path, ("imdb_id", "order", "genetic"))
    _check_unique(((row["imdb_id"], row["order"]) for row in rows), f"{path}: acts")
    return {
        (row["imdb_id"], int(row["order"])): _check_value(
            row["genetic"], _YES_NO, f"{path}: {row['imdb_id']}, act {row['order']}: genetic"
        )
        == YES
        for row in rows
    }


def _read_trained(path: Path) -> defaultdict[str, set[str]]:
    """The scientists and clinicians of each work."""
    trained: defaultdict[str, set[str]] = defaultdict(set)
    for person in read_table(path, ("imdb_id", "id", "expertise")):
        where = f"{path}: {person['imdb_id']} {person['id']}: expertise"
        if _parse_cell(person["expertise"], _EXPERTISE, where) & _TRAINED:
            trained[person["imdb_id"]].add(person["id"])
    return trained


def _read_aims(
    path: Path, known: AbstractSet[tuple[str, str]]
) -> defaultdict[tuple[str, str], dict[str, frozenset[str]]]:
    """The aims of each practitioner of each storyline (work and unit), which must be one of the `known`."""
    rows = read_table(path, ("imdb_id", "unit", "participant", "research_purpose"))
    _check_unique(
        ((row["imdb_id"], row["unit"], row["participant"]) for row in rows), f"{path}: practitioners"
    )
    aims: defaultdict[tuple[str, str], dict[str, frozenset[str]]] = defaultdict(dict)
    for person in rows:
        where = f"{path}: {person['imdb_id']} {person['participant']}"
        storyline = (person["imdb_id"], person["unit"])
        if storyline not in known:
            msg = f"{where}: unit {person['unit']!r} is not a storyline of the work"
            raise ValueError(msg)
        aims[storyline][person["participant"]] = _parse_cell(person["research_purpose"], _AIMS, where)
    return aims


def read_genetics_storylines(tables: Path, codings: Path) -> tuple[Storyline, ...]:
    """The rated storylines of genetics, sorted by work and unit."""
    works = read_table(tables / "works.csv", ("imdb_id", "title", "overall_portrayal"))
    units = read_table(tables / "units.csv", ("imdb_id", "unit", "overall_portrayal"))
    in_units = {unit["imdb_id"] for unit in units}
    known = {(unit["imdb_id"], unit["unit"]) for unit in units} | {
        (work["imdb_id"], NA) for work in works if work["imdb_id"] not in in_units
    }
    is_genetic = _read_genetic(tables / "actions.csv")
    trained = _read_trained(tables / "participants.csv")
    aims = _read_aims(tables / "practitioners.csv", known)
    rated = _get_told(works, units)
    storylines = []
    for imdb_id in sorted({told.imdb_id for told in rated}):
        facts = codings / imdb_id / "facts.json"
        acts = _parse_acts(_read_actions(facts), facts)
        missing = [act.order for act in acts if (imdb_id, act.order) not in is_genetic]
        if missing:
            msg = f"{facts}: acts {missing} are not in {tables / 'actions.csv'}"
            raise ValueError(msg)
        genetic = {act.order for act in acts if is_genetic[imdb_id, act.order]}
        storylines += [
            _make_genetics_storyline(told, acts, genetic, aims[imdb_id, told.unit], trained[imdb_id])
            for told in rated
            if told.imdb_id == imdb_id
        ]
    return tuple(sorted(storylines, key=lambda storyline: (storyline.imdb_id, storyline.unit)))


def make_genetics_rows(tables: Path, codings: Path) -> tuple[Row, ...]:
    """A row per rated storyline of genetics, sorted by work and unit."""
    return tuple(_make_row(storyline) for storyline in read_genetics_storylines(tables, codings))


def write_rows(rows: Sequence[Row], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow([field.name for field in fields(Row)])
        writer.writerows(astuple(row) for row in rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tables", type=Path, required=True)
    parser.add_argument("--medicine", type=Path, required=True)
    parser.add_argument("--codings", type=Path, default=CODINGS)
    parser.add_argument("--medical-codings", type=Path, default=MEDICAL_CODINGS)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = (
        *make_medical_rows(args.medicine, args.medical_codings),
        *make_genetics_rows(args.tables, args.codings),
    )
    write_rows(rows, args.out)
    print(f"{len(rows)} rows: {dict(sorted(Counter((row.field, row.counted) for row in rows).items()))}")


if __name__ == "__main__":
    main()
