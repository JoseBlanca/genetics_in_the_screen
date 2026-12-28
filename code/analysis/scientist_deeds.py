"""How the stories show their scientists, by what they do to a being, what it costs the being and what it
is for: a panel of bars (the curator, 2026-12-25).

A case is one scientist or clinician (a single person, `collectivity`; `expertise` of the scientists table)
of the practitioners table in one storyline. Their acts are the actions of that storyline they are an agent
of, but not those that never happened (`success` stopped: prevented, abandoned or declined; the curator,
2026-12-25); an act carried out that failed in its aim counts. Ordering an act is not doing it. Their
subjects are the beings (`BEING_KINDS`: not germs, plants, machines or things) their genetic acts are done to
or about (`SUBJECT_ROLES`: not those only told), other than themselves.

- What they do: the strongest of their genetic acts on a subject: create (the subject is made) > alter
  (`modify`, or a `care` that changes its genes, of the subject itself) > use > treat (a genetic `care` that changes
  no gene: other biological treatments, and medicine guided by genetics) > observe (`discover`, or a `care` that only
  tests). What each care does is read by hand (the curator, 2026-12-28; the table of `--care`); one that is not medicine
  (hiding a child) is no such act. Making a germ or a serum from someone's cells creates no being. To modify alters whom it changes or was meant to change, not who is only
  reached by the change of another, as a mother by that of her child; and who only loses or gains by it, untouched,
  is no subject of the act (the curator, 2026-12-28; `code/changed_beings.py`, the table of `--parts`). Nor is
  who only loses or gains money or goods by the making or use of something else (`THIRD_PARTY_ACTS`; the curator, 2026-12-28).
- What it costs: the worst harm to a subject in any of their acts, genetic or not: injury or death (harm to
  life, body, genome or reproduction) > distress or captivity (any other harm, or an act `confine`) >
  nothing. The pain of being told something does not count (the curator, 2026-12-25), nor what others do to
  the subject, nor what happens to anyone else.
- What it is for, from the purposes of those genetic acts, the first that applies: a tool > to heal or
  protect > a child or a copy > other (`AIMS`), those with no purpose stated among the other.
- How they are shown: `framing` of the practitioners table. Cases not judged in the coding
  (`not_applicable`) are left out of the shares, and counted.

Left out, by reason, and counted: see `LeftOut`. The panel leaves out the cases whose strongest act is `use` or
`treat`.
Shares: one vote per work in each bar, shared equally among its cases there. Not weighted by the draws.
The groupings were made by the session and seen by the curator in the draft of 2026-12-25; `AIMS` was
thought of after reading some of the cases.

Reads `works.csv`, `practitioners.csv`, `scientists.csv`, `participants.csv`, `actions.csv` and `patients.csv` of the
codings tables, and what the acts that modify are to those they affect (`--parts`) and what each genetic care does (`--care`). Writes:
- `deeds_panel.svg`: the panel;
- `deed_shares.csv`: one row per bar, and the same for `use` and `treat`: its cases, people, works and shares;
- `deed_cases.csv`: each case, sorted by work, unit and participant;
- `README.md`.

Run: uv run code/analysis/scientist_deeds.py --codings DIR --parts FILE --care FILE --out DIR
"""

import argparse
from collections import Counter
from collections.abc import Collection, Iterable, Mapping, Sequence
from dataclasses import asdict, dataclass, replace
from enum import StrEnum
from pathlib import Path

import pandas as pd

import framing_bars as bars_of
from framing_bars import MUTED, NA, RULE, Framing, Style, format_text

YES = "yes"
KEY = ("imdb_id", "unit", "participant")
SCIENTISTS = frozenset({"scientist", "clinician"})
SINGLE = "single"
# `not_stated`: a concrete participant whose kind the sources do not say; every one coded so far is a person or
# a creature (34 in 19 works, 2026-12-25).
BEING_KINDS = frozenset({"human", "animal", "alien", "supernatural", "not_stated"})
SUBJECT_ROLES = frozenset({"product", "affected", "source", "topic", "prevented", "carrier"})
MADE_ROLES = frozenset({"product"})
CHANGED_ROLES = frozenset({"product", "affected"})
# What an act that modifies is to those it affects (code/changed_beings.py).
EXPOSED, BYSTANDER = "exposed", "bystander"
PARTS = frozenset({"changed", "aimed_at", EXPOSED, BYSTANDER})
ADDRESSEE = "addressee"
CARE, CONFINE, CREATE, HARM, STOPPED = "care", "confine", "create", "harm", "stopped"
# An act done to something else in which somebody only loses or gains money or goods (a robbed firm, a cheated buyer):
# they are a third party, not a being it is done to (the curator, 2026-12-28).
THIRD_PARTY_ACTS = frozenset({CREATE, "use"})
WEALTH = "wealth"
GRAVE_DOMAINS = frozenset({"life", "body", "genome", "reproduction"})
VALENCES = frozenset({"harm", "benefit", "none", "not_stated"})
NO_PURPOSE = frozenset({"not_stated", NA})
# The values of each column read (facts sheet, sections 4 and 5): any other is an error, so that a value renamed
# or added in the sheet cannot move cases in silence.
DOMAINS = GRAVE_DOMAINS | {"mind", "liberty", "standing", "bonds", "wealth"}
ROLES = SUBJECT_ROLES | {ADDRESSEE}
GENETIC = frozenset({YES, "no"})
KINDS = BEING_KINDS | {"plant", "microbe", "machine", "environment", "thing", "contested", NA}
COLLECTIVITIES = frozenset({SINGLE, "group", "population", "organisation", "not_stated", NA})
EXPERTISE = SCIENTISTS | {
    "engineer",
    "authority",
    "operative",
    "investigator",
    "legal",
    "lay",
    "not_stated",
    NA,
}
SUCCESSES = frozenset({"achieved", "partly", "failed", STOPPED, "unresolved", "not_stated", NA})
ACTS = frozenset(
    [
        "create",
        "transmit",
        "prevent",
        "modify",
        "damage",
        "care",
        "discover",
        "reveal",
        "conceal",
        "substitute",
        "argue",
        "use",
        "confine",
        "free",
        "rule",
        "raise",
        "accept",
        "reject",
        "halt",
    ]
)
PURPOSES = NO_PURPOSE | frozenset(
    [
        "heal",
        "enhance",
        "relieve",
        "reproduce",
        "replicate",
        "shape_heredity",
        "spare_parts",
        "labour",
        "food",
        "spectacle",
        "material",
        "weapon",
        "control",
        "protect",
        "punish",
        "reward",
        "reform",
        "bond",
        "mastery",
        "contain",
        "know",
        "identify",
        "inform",
        "acquire",
        "preserve",
        "evade",
        "prove",
    ]
)


class Deed(StrEnum):
    """What they do, from the weakest to the strongest."""

    OBSERVE = "observe"
    TREAT = "treat"
    USE = "use"
    ALTER = "alter"
    CREATE = "create"


class Care(StrEnum):
    """What a genetic care does to the being (the curator, 2026-12-28)."""

    GENOME = "genome"  # changes its genetic material
    BODY = "body"  # another biological intervention: cells, blood, a vaccine, a hormone
    INFORMED = "informed"  # ordinary medicine, done for what genetics tells
    DIAGNOSTIC = "diagnostic"
    SHELTER = "shelter"  # not medicine
    NOT_SHOWN = "not_shown"
    NOT_CARE = NA


class Cost(StrEnum):
    """What it costs the being, from the least to the worst."""

    NOTHING = "nothing"
    DISTRESS = "distress_or_captivity"
    INJURY = "injury_or_death"


class Aim(StrEnum):
    HEALTH = "heal_or_protect"
    CHILD = "child_or_copy"
    TOOL = "tool"
    OTHER = "other"


class LeftOut(StrEnum):
    """Why a row of the practitioners table is not a case, in the order the reasons are asked."""

    NOT_SCIENTIST = "neither a scientist nor a clinician"
    NOT_SINGLE = "a group, a population or an organisation"
    NO_GENETIC_ACT = "no genetic act of making, altering, using, treating or observing of their own"
    ONLY_STOPPED = "genetic acts all prevented, abandoned or declined"
    NO_BEING = "genetic acts that observe, treat, use, alter or make no being (only germs, plants, things, ideas), or take goods from somebody"
    ONLY_THEMSELVES = "themselves the only being"
    ORDINARY_IVF = "makes beings only by ordinary IVF, not genetic by the facts sheet"


DEED_OF_ACT: frozendict[str, Deed] = frozendict(
    {
        "create": Deed.CREATE,
        "modify": Deed.ALTER,
        "use": Deed.USE,
        "discover": Deed.OBSERVE,
    }
)
# Of the care: one whose doing is not shown is a treatment, not a change of the genes.
DEED_OF_CARE: frozendict[Care, Deed] = frozendict(
    {
        Care.GENOME: Deed.ALTER,
        Care.BODY: Deed.TREAT,
        Care.INFORMED: Deed.TREAT,
        Care.NOT_SHOWN: Deed.TREAT,
        Care.DIAGNOSTIC: Deed.OBSERVE,
    }
)
# In the order they are asked: an act both to heal and to use the being as a tool is for a tool.
AIMS: tuple[tuple[Aim, frozenset[str]], ...] = (
    (Aim.TOOL, frozenset({"spare_parts", "labour", "food", "spectacle", "material", "weapon", "control"})),
    (Aim.HEALTH, frozenset({"heal", "relieve", "protect"})),
    (Aim.CHILD, frozenset({"reproduce", "bond", "replicate"})),
)


@dataclass(frozen=True, slots=True)
class Outcome:
    domain: str
    valence: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Patient:
    """`is_altered`: false for one an act that modifies affects without changing them or meaning to.
    `is_third_party`: they only lose or gain goods by an act done to something else."""

    participant: str
    role: str
    outcomes: tuple[Outcome, ...]
    is_altered: bool = True
    is_third_party: bool = False


@dataclass(frozen=True, slots=True, kw_only=True)
class Action:
    unit: str
    act: str
    genetic: str
    success: str
    purposes: frozenset[str]
    agents: frozenset[str]
    patients: tuple[Patient, ...]
    care: Care = Care.NOT_CARE


@dataclass(frozen=True, slots=True, kw_only=True)
class Profile:
    """What a person does in a storyline. `harm_on_deed_being`: whether the cost falls on a being of the
    strongest act (`not_applicable` when it costs nothing); `harmed_by_news`: whether something they tell a
    subject is coded as a harm, which is not a cost. `cares`: what their genetic cares of a subject do.
    `third_party_loss`: whether somebody only loses goods by their acts, genetic or not, which is not a cost."""

    deed: Deed
    cost: Cost
    aim: Aim
    purposes: tuple[str, ...]
    harm_on_deed_being: str
    harmed_by_news: str
    cares: tuple[Care, ...]
    third_party_loss: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Case:
    imdb_id: str
    unit: str
    participant: str
    name: str
    profile: Profile
    framing: str


# ---- reading ----


def read_table(path: Path, columns: Sequence[str], key: Sequence[str]) -> pd.DataFrame:
    """The columns asked for, every cell as written; one row per key."""
    table = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in columns if column not in table.columns]
    if missing:
        msg = f"{path}: missing columns {missing}"
        raise ValueError(msg)
    twice = table[table.duplicated(list(key))]
    if not twice.empty:
        msg = f"{path}: listed twice: {twice[list(key)].to_numpy().tolist()}"
        raise ValueError(msg)
    return table[list(columns)]


def check_values(values: Iterable[str], allowed: Collection[str], where: str) -> None:
    unknown = sorted(set(values) - set(allowed))
    if unknown:
        msg = f"{where}: {unknown} not in {sorted(allowed)}"
        raise ValueError(msg)


def _parse_outcomes(text: str, where: str) -> tuple[Outcome, ...]:
    if text == "none":
        return ()
    outcomes = []
    for part in text.split("|"):
        domain, _, valence = part.partition(":")
        if valence not in VALENCES:
            msg = f"{where}: outcome {part!r} is not domain:valence with a valence in {sorted(VALENCES)}"
            raise ValueError(msg)
        check_values([domain], DOMAINS, f"{where}: outcome {part!r}")
        outcomes.append(Outcome(domain, valence))
    return tuple(outcomes)


def read_patients(path: Path) -> frozendict[tuple[str, str], tuple[Patient, ...]]:
    """The patients of each action, by work and order."""
    table = read_table(
        path, ("imdb_id", "order", "patient", "role", "outcomes"), ("imdb_id", "order", "patient")
    )
    patients: dict[tuple[str, str], tuple[Patient, ...]] = {}
    for imdb_id, order, participant, role, outcomes in table.itertuples(index=False):
        where = f"{path}: {imdb_id}, action {order}, {participant}"
        check_values([role], ROLES, f"{where}: role")
        parsed = _parse_outcomes(outcomes, where)
        patient = Patient(participant=participant, role=role, outcomes=parsed)
        patients[imdb_id, order] = (*patients.get((imdb_id, order), ()), patient)
    return frozendict(patients)


def read_parts(path: Path) -> frozendict[tuple[str, str, str], str]:
    """What each act that modifies is to each of those it affects, by work, order and participant."""
    table = read_table(path, ("imdb_id", "order", "being", "part"), ("imdb_id", "order", "being"))
    parts = {}
    for imdb_id, order, being, part in table.itertuples(index=False):
        check_values([part], PARTS, f"{path}: {imdb_id}, action {order}, {being}: part")
        parts[imdb_id, order, being] = part
    return frozendict(parts)


def _get_part(patient: Patient, key: tuple[str, str], parts: Mapping[tuple[str, str, str], str]) -> str:
    """What the act that modifies `key` (work and order) is to somebody it affects."""
    of_patient = (*key, patient.participant)
    if of_patient not in parts:
        msg = (
            f"{key[0]}, action {key[1]}, {patient.participant}: affected by an act that modifies, and no part"
        )
        raise ValueError(msg)
    return parts[of_patient]


def read_care(path: Path) -> frozendict[tuple[str, str], Care]:
    """What each genetic care does, by work and order."""
    table = read_table(path, ("imdb_id", "order", "kind"), ("imdb_id", "order"))
    kinds = {str(kind) for kind in Care if kind is not Care.NOT_CARE}
    cares = {}
    for imdb_id, order, kind in table.itertuples(index=False):
        check_values([kind], kinds, f"{path}: {imdb_id}, action {order}: kind")
        cares[imdb_id, order] = Care(kind)
    return frozendict(cares)


def _mark_third_parties(act: str, patients: Iterable[Patient]) -> tuple[Patient, ...]:
    if act not in THIRD_PARTY_ACTS:
        return tuple(patients)
    return tuple(
        replace(p, is_third_party=p.role == "affected" and {o.domain for o in p.outcomes} == {WEALTH})
        for p in patients
    )


def _select_touched(
    patients: Iterable[Patient], key: tuple[str, str], parts: Mapping[tuple[str, str, str], str]
) -> tuple[Patient, ...]:
    """The patients of an act that modifies without its bystanders, those only exposed to it marked as not altered."""
    touched = []
    for patient in patients:
        part = _get_part(patient, key, parts) if patient.role == "affected" else "changed"
        if part != BYSTANDER:
            touched.append(replace(patient, is_altered=part != EXPOSED))
    return tuple(touched)


def _get_care(key: tuple[str, str], agents: Collection[str], cares: Mapping[tuple[str, str], Care]) -> Care:
    """What the genetic care `key` (work and order), carried out by practitioners, does."""
    if key not in cares:
        msg = (
            f"{key[0]}, action {key[1]}: a genetic care by {sorted(agents)}, and not in the table of care; "
            "read it (runs/care/sheet.md) and decide in source_data/genetic_care.csv"
        )
        raise ValueError(msg)
    return cares[key]


def read_actions(folder: Path, parts_path: Path, care_path: Path) -> frozendict[str, tuple[Action, ...]]:
    """Each work's actions with their patients, without the bystanders of the acts that modify; the patients of an
    action not listed are an error, and so is a genetic care by a practitioner that nobody has read."""
    patients, parts = dict(read_patients(folder / "patients.csv")), read_parts(parts_path)
    cares = read_care(care_path)
    unread = set(cares)
    practitioners = set(
        read_table(folder / "practitioners.csv", KEY, KEY)[["imdb_id", "participant"]].itertuples(
            index=False, name=None
        )
    )
    path = folder / "actions.csv"
    columns = ("imdb_id", "order", "unit", "act", "genetic", "success", "purpose", "agents", "patients")
    actions: dict[str, list[Action]] = {}
    affected: set[tuple[str, str, str]] = set()
    for row in read_table(path, columns, ("imdb_id", "order")).itertuples(index=False):
        imdb_id, order, unit, act, genetic, success, purpose, agents, listed = row
        where = f"{path}: {imdb_id}, action {order}"
        check_values([act], ACTS, f"{where}: act")
        check_values([genetic], GENETIC, f"{where}: genetic")
        check_values([success], SUCCESSES, f"{where}: success")
        check_values(purpose.split("|"), PURPOSES, f"{where}: purpose")
        of_action = patients.pop((imdb_id, order), ())
        if "|".join(patient.participant for patient in of_action) != listed:
            msg = f"{where}: its patients {listed!r} are not those of patients.csv"
            raise ValueError(msg)
        if act == "modify":
            affected |= {(imdb_id, order, p.participant) for p in of_action if p.role == "affected"}
            of_action = _select_touched(of_action, (imdb_id, order), parts)
        doers = {agent for agent in agents.split("|") if (imdb_id, agent) in practitioners}
        is_read = act == CARE and genetic == YES and success != STOPPED and bool(doers)
        care = _get_care((imdb_id, order), doers, cares) if is_read else Care.NOT_CARE
        if is_read:
            unread.discard((imdb_id, order))
        actions.setdefault(imdb_id, []).append(
            Action(
                unit=unit,
                act=act,
                genetic=genetic,
                success=success,
                purposes=frozenset(purpose.split("|")),
                agents=frozenset(agents.split("|")),
                patients=_mark_third_parties(act, of_action),
                care=care,
            )
        )
    if unread:
        msg = f"{care_path}: not genetic cares carried out by a practitioner: {sorted(unread)}"
        raise ValueError(msg)
    if patients:
        msg = f"{folder / 'patients.csv'}: patients of actions not in actions.csv: {sorted(patients)}"
        raise ValueError(msg)
    unmatched = sorted(parts.keys() - affected)
    if unmatched:
        msg = f"{parts_path}: parts of nobody affected by an act that modifies: {unmatched}"
        raise ValueError(msg)
    return frozendict({imdb_id: tuple(of_work) for imdb_id, of_work in actions.items()})


def read_practitioners(folder: Path) -> pd.DataFrame:
    """One row per practitioner and unit, with their expertise, name and whether they are one person."""
    path = folder / "practitioners.csv"
    practitioners = read_table(path, (*KEY, "framing"), KEY)
    bad = practitioners[~practitioners["framing"].isin([*Framing, NA])]
    if not bad.empty:
        msg = f"{path}: {bad.iloc[0].to_list()}: framing not in {[*map(str, Framing), NA]}"
        raise ValueError(msg)
    scientists = read_table(folder / "scientists.csv", (*KEY, "expertise"), KEY)
    people = read_table(
        folder / "participants.csv", ("imdb_id", "id", "name", "collectivity"), ("imdb_id", "id")
    ).rename(columns={"id": "participant"})
    joined = practitioners.merge(scientists, on=list(KEY), how="left", validate="one_to_one").merge(
        people, on=["imdb_id", "participant"], how="left", validate="many_to_one"
    )
    unmatched = joined[joined["expertise"].isna() | joined["collectivity"].isna()]
    if not unmatched.empty:
        msg = f"{path}: not in scientists.csv or participants.csv: {unmatched[list(KEY)].to_numpy().tolist()}"
        raise ValueError(msg)
    for row in joined.to_dict("records"):
        where = f"{folder}: {row['imdb_id']}, {row['unit']}, {row['participant']}"
        check_values(_split_expertise(row["expertise"]), EXPERTISE, f"{where}: expertise")
        check_values([row["collectivity"]], COLLECTIVITIES, f"{where}: collectivity")
    return joined


def read_coded_works(path: Path) -> frozenset[str]:
    return frozenset(read_table(path, ("imdb_id",), ("imdb_id",))["imdb_id"])


def read_beings(path: Path) -> frozenset[tuple[str, str]]:
    """The participants (work, id) that are beings."""
    table = read_table(path, ("imdb_id", "id", "kind"), ("imdb_id", "id"))
    beings = []
    for imdb_id, participant, kind in table.itertuples(index=False):
        kinds = set(kind.split("|"))
        check_values(kinds, KINDS, f"{path}: {imdb_id}, {participant}: kind")
        if BEING_KINDS & kinds:
            beings.append((imdb_id, participant))
    return frozenset(beings)


def _split_expertise(expertise: str) -> list[str]:
    """A list of expertise, separated by "|" or by commas."""
    return expertise.replace(", ", "|").split("|")


def is_scientist(expertise: str) -> bool:
    return bool(SCIENTISTS & set(_split_expertise(expertise)))


# ---- one person in one storyline ----


def _find_subjects(action: Action, wanted: Collection[str]) -> tuple[Patient, ...]:
    return tuple(
        p
        for p in action.patients
        if p.participant in wanted and p.role in SUBJECT_ROLES and not p.is_third_party
    )


def _find_deed(action: Action) -> Deed | None:
    """What a genetic act does to a being; None for the acts that do nothing of the kind."""
    if action.act == CARE:
        return DEED_OF_CARE.get(action.care)
    return DEED_OF_ACT.get(action.act)


def _find_deed_beings(action: Action, deed: Deed, subjects: Collection[str]) -> frozenset[str]:
    """The subjects the act makes, changes or treats, or else uses or observes."""
    found = _find_subjects(action, subjects)
    match deed:
        case Deed.CREATE:
            roles = MADE_ROLES
        case Deed.ALTER:
            roles = CHANGED_ROLES
            found = tuple(patient for patient in found if patient.is_altered)
        case Deed.TREAT:
            roles = CHANGED_ROLES
        case Deed.USE | Deed.OBSERVE:
            roles = SUBJECT_ROLES
    return frozenset(p.participant for p in found if p.role in roles)


def _is_harm(outcomes: Iterable[Outcome]) -> bool:
    return any(outcome.valence == HARM for outcome in outcomes)


def find_cost(own: Iterable[Action], subjects: Collection[str]) -> Cost:
    """The worst harm to a subject in the person's acts."""
    touching = [(action, _find_subjects(action, subjects)) for action in own]
    harmed = {o.domain for _, found in touching for p in found for o in p.outcomes if o.valence == HARM}
    if harmed & GRAVE_DOMAINS:
        return Cost.INJURY
    if harmed or any(action.act == CONFINE and found for action, found in touching):
        return Cost.DISTRESS
    return Cost.NOTHING


def find_aim(purposes: Collection[str]) -> Aim:
    return next((aim for aim, of_aim in AIMS if of_aim & set(purposes)), Aim.OTHER)


def _makes_by_ordinary_ivf(own: Iterable[Action], beings: Collection[str]) -> bool:
    return any(
        action.act == CREATE
        and action.genetic != YES
        and any(patient.role in MADE_ROLES and patient.participant in beings for patient in action.patients)
        for action in own
    )


def _format_flag(*, is_true: bool) -> str:
    return YES if is_true else "no"


def make_profile(participant: str, actions: Iterable[Action], beings: Collection[str]) -> Profile | LeftOut:
    """What a person does, at what cost and what for, from the actions of a storyline; or why they are
    left out."""
    all_own = [action for action in actions if participant in action.agents]
    own = [action for action in all_own if action.success != STOPPED]
    genetic = [
        (deed, action) for action in own if action.genetic == YES and (deed := _find_deed(action)) is not None
    ]
    if not genetic:
        is_stopped = any(
            action.genetic == YES and action.success == STOPPED and action.act in {*DEED_OF_ACT, CARE}
            for action in all_own
        )
        return LeftOut.ONLY_STOPPED if is_stopped else LeftOut.NO_GENETIC_ACT
    found = {patient.participant for _, action in genetic for patient in _find_subjects(action, beings)}
    subjects = found - {participant}
    if found and not subjects:
        return LeftOut.ONLY_THEMSELVES
    deeds = [
        (deed, action, of_act)
        for deed, action in genetic
        if (of_act := _find_deed_beings(action, deed, subjects))
    ]
    if not deeds:
        return LeftOut.NO_BEING
    strongest = max((deed for deed, _, _ in deeds), key=list(Deed).index)
    if strongest in {Deed.OBSERVE, Deed.TREAT, Deed.USE} and _makes_by_ordinary_ivf(own, beings):
        return LeftOut.ORDINARY_IVF
    purposes = frozenset(purpose for _, action, _ in deeds for purpose in action.purposes)
    cost = find_cost(own, subjects)
    deed_beings = {being for deed, _, of_act in deeds if deed is strongest for being in of_act}
    on_deed_being = _format_flag(is_true=find_cost(own, deed_beings) is not Cost.NOTHING)
    told = [p for a in own for p in a.patients if p.role == ADDRESSEE and p.participant in subjects]
    return Profile(
        deed=strongest,
        cost=cost,
        aim=find_aim(purposes),
        purposes=tuple(sorted(purposes)),
        harm_on_deed_being=NA if cost is Cost.NOTHING else on_deed_being,
        harmed_by_news=_format_flag(is_true=any(_is_harm(p.outcomes) for p in told)),
        cares=tuple(sorted({action.care for _, action, _ in deeds if action.act == CARE})),
        third_party_loss=_format_flag(
            is_true=any(p.is_third_party and _is_harm(p.outcomes) for action in own for p in action.patients)
        ),
    )


def make_cases(
    practitioners: pd.DataFrame,
    actions: Mapping[str, Sequence[Action]],
    beings: Collection[tuple[str, str]],
) -> tuple[tuple[Case, ...], Counter[LeftOut]]:
    """The cases, sorted by work, unit and participant, and the rows left out by reason."""
    beings_of: dict[str, set[str]] = {}
    for imdb_id, participant in beings:
        beings_of.setdefault(imdb_id, set()).add(participant)
    cases: list[Case] = []
    left_out: Counter[LeftOut] = Counter()
    for row in practitioners.sort_values(list(KEY)).to_dict("records"):
        if not is_scientist(row["expertise"]):
            left_out[LeftOut.NOT_SCIENTIST] += 1
            continue
        if row["collectivity"] != SINGLE:
            left_out[LeftOut.NOT_SINGLE] += 1
            continue
        # A practitioner is the agent or instigator of a genetic action, so their work has actions.
        of_unit = [a for a in actions[row["imdb_id"]] if row["unit"] in {NA, a.unit}]
        profile = make_profile(row["participant"], of_unit, beings_of.get(row["imdb_id"], set()))
        if isinstance(profile, LeftOut):
            left_out[profile] += 1
            continue
        cases.append(
            Case(
                imdb_id=row["imdb_id"],
                unit=row["unit"],
                participant=row["participant"],
                name=row["name"],
                profile=profile,
                framing=row["framing"],
            )
        )
    return tuple(cases), left_out


# ---- counting ----


@dataclass(frozen=True, slots=True, kw_only=True)
class Bar:
    row: str
    deed: Deed
    tally: bars_of.Tally


def count_bar(row: str, deed: Deed, cases: Collection[Case]) -> Bar:
    judged = [
        bars_of.Judged(imdb_id=case.imdb_id, participant=case.participant, framing=case.framing)
        for case in cases
    ]
    return Bar(row=row, deed=deed, tally=bars_of.count_tally(judged))


ALL_CASES = "all"


def count_bars(cases: Collection[Case]) -> tuple[Bar, ...]:
    """The bars of every row (all the cases; by cost; by aim, of those that cost nothing) and deed."""
    rows: list[tuple[str, list[Case]]] = [(ALL_CASES, list(cases))]
    rows += [(f"cost:{cost}", [case for case in cases if case.profile.cost is cost]) for cost in Cost]
    rows += [
        (
            f"no_cost_aim:{aim}",
            [case for case in cases if case.profile.cost is Cost.NOTHING and case.profile.aim is aim],
        )
        for aim in Aim
    ]
    return tuple(
        count_bar(row, deed, [case for case in of_row if case.profile.deed is deed])
        for row, of_row in rows
        for deed in Deed
    )


# ---- drawing ----

LEFT, BAR_WIDTH, GAP, BAR_HEIGHT, ROW = 250, 220, 28, 22, 50
WIDTH = LEFT + 3 * BAR_WIDTH + 2 * GAP + 24
FIRST_ROW = 134
COLUMNS = ((Deed.OBSERVE, "Observes"), (Deed.ALTER, "Alters"), (Deed.CREATE, "Creates"))
BLOCKS: tuple[tuple[str, tuple[tuple[str, str], ...]], ...] = (
    ("", ((ALL_CASES, "All cases"),)),
    (
        "What does it cost the being?",
        (
            (f"cost:{Cost.NOTHING}", "Nothing"),
            (f"cost:{Cost.DISTRESS}", "Distress or captivity"),
            (f"cost:{Cost.INJURY}", "Injury or death"),
        ),
    ),
    (
        "When it costs nothing: what is it for?",
        (
            (f"no_cost_aim:{Aim.HEALTH}", "To heal or protect"),
            (f"no_cost_aim:{Aim.CHILD}", "To have a child or copy someone"),
            (f"no_cost_aim:{Aim.TOOL}", "To use it as a tool"),
            (f"no_cost_aim:{Aim.OTHER}", "Other aims, or none stated"),
        ),
    ),
)


HEADING = Style(size=15, weight=600)


def _format_bar(bar: Bar, x: float, y: float, where: str) -> list[str]:
    """The bar, with the villains' share under its left end and the heroes' under its right."""
    tally = bar.tally
    if tally.n_works < bars_of.MIN_WORKS:
        return [bars_of.format_too_few(tally, x, y + 15)]
    under = y + BAR_HEIGHT + 14
    return [
        *bars_of.format_segments(tally, bars_of.Box(x=x, y=y, width=BAR_WIDTH, height=BAR_HEIGHT), where),
        format_text(x, under, f"{tally.shares[Framing.VILLAIN]:.0%}", Style(size=12, weight=600)),
        format_text(
            x + BAR_WIDTH / 2,
            under,
            bars_of.format_counted(tally),
            Style(size=11, colour=MUTED, anchor="middle"),
        ),
        format_text(
            x + BAR_WIDTH - 2,
            under,
            f"{tally.shares[Framing.HERO]:.0%}",
            Style(size=12, weight=600, anchor="end"),
        ),
    ]


def format_panel_svg(bars: Iterable[Bar]) -> str:
    """The panel: what they do in the columns; everyone, the costs and the aims in the rows."""
    by_place = {(bar.row, bar.deed): bar for bar in bars}
    lefts = [LEFT + i * (BAR_WIDTH + GAP) for i in range(len(COLUMNS))]
    parts = bars_of.format_head(
        "Heroes or villains? What scientists do to a being, what it costs, and what it is for",
        "Under each bar: villains at the left, heroes at the right.",
    )
    parts += [format_text(x, 120, name, HEADING) for x, (_, name) in zip(lefts, COLUMNS, strict=True)]
    y = FIRST_ROW
    for heading, rows in BLOCKS:
        parts.append(f"<line x1='20' x2='{WIDTH - 24}' y1='{y}' y2='{y}' stroke='{RULE}'/>")
        if heading:
            y += 22
            parts.append(format_text(20, y, heading, Style(size=14, weight=600)))
        y += 14
        for row, label in rows:
            parts.append(format_text(20, y + 16, label))
            for x, (deed, name) in zip(lefts, COLUMNS, strict=True):
                parts += _format_bar(by_place[row, deed], x, y, f"{name}, {label.lower()}")
            y += ROW
        y += 4
    foot = "One vote per work in each bar, over the cases judged, by the verdict at the start; minor characters are often not judged."
    n_use, n_treat = (by_place["all", deed].tally.n_cases for deed in (Deed.USE, Deed.TREAT))
    not_drawn = f"Not drawn: {n_use} cases whose strongest act is to use a being, and {n_treat} whose strongest act is to treat one without changing its genes."
    parts.append(format_text(20, y + 14, foot, Style(size=11, colour=MUTED)))
    parts.append(format_text(20, y + 30, not_drawn, Style(size=11, colour=MUTED)))
    return bars_of.format_svg(parts, width=WIDTH, height=y + 46)


# ---- writing ----


def format_shares(bars: Iterable[Bar]) -> str:
    """The table of the bars."""
    lines = [",".join(("row", "deed", *bars_of.TALLY_COLUMNS))]
    lines += [",".join((bar.row, bar.deed, *bars_of.format_tally_cells(bar.tally))) for bar in bars]
    return "\n".join(lines) + "\n"


def format_cases(cases: Iterable[Case]) -> str:
    """The table of the cases, one row each; the purposes joined with "|"."""
    rows = []
    for case in cases:
        profile = {**asdict(case.profile), "purposes": "|".join(case.profile.purposes)}
        profile["cares"] = "|".join(case.profile.cares) or NA
        who = {"imdb_id": case.imdb_id, "unit": case.unit, "participant": case.participant, "name": case.name}
        rows.append({**who, **profile, "framing": case.framing})
    return pd.DataFrame(rows).to_csv(index=False, lineterminator="\n")


def count_works(
    coded: Collection[str], practitioners: pd.DataFrame, cases: Iterable[str], judged: Iterable[str]
) -> list[str]:
    """The works left at each step, from those coded to those of the cases and of the cases judged, as README lines."""
    scientists = practitioners[practitioners["expertise"].map(is_scientist)]
    steps = (
        (coded, "coded"),
        (practitioners["imdb_id"], "with a practitioner"),
        (scientists["imdb_id"], "with a scientist or clinician among them"),
        (scientists.loc[scientists["collectivity"] == SINGLE, "imdb_id"], "with a single person among these"),
        (cases, "with a case"),
        (judged, "with a case judged in the coding"),
    )
    return [f"  - {len(set(works))}: {what};" for works, what in steps]


def format_readme(cases: Collection[Case], left_out: Mapping[LeftOut, int], works: Iterable[str]) -> str:
    """The README of the analysis folder; `works` are the lines of `count_works`."""
    n_people = len({(case.imdb_id, case.participant) for case in cases})
    profiles = [case.profile for case in cases]
    n_use = sum(profile.deed is Deed.USE for profile in profiles)
    n_treat = sum(profile.deed is Deed.TREAT for profile in profiles)
    n_third = sum(profile.third_party_loss == YES for profile in profiles)
    n_not_judged = sum(case.framing == NA for case in cases)
    n_elsewhere = sum(profile.harm_on_deed_being == "no" for profile in profiles)
    n_news = sum(p.cost is Cost.NOTHING and p.harmed_by_news == YES for p in profiles)
    n_no_purpose = sum(set(profile.purposes) <= NO_PURPOSE for profile in profiles)
    aims = [f"  `{aim}`: {', '.join(sorted(purposes))};" for aim, purposes in AIMS]
    lines = [
        "# Heroes or villains, by what the scientists do to a being",
        "",
        "Written by `code/analysis/scientist_deeds.py`; do not edit. Inputs: `works.csv`, `practitioners.csv`,",
        "`scientists.csv`, `participants.csv`, `actions.csv` and `patients.csv` in `../inputs/codings/`, `../inputs/act_parts.csv` and `../inputs/genetic_care.csv`; their runs and rules",
        "versions are in `../README.md`.",
        "",
        f"- A case is one scientist or clinician in one storyline: {len(cases)} cases, {n_people} people.",
        f"  {n_not_judged} cases are not judged in the coding (often minor characters): counted, not in the shares.",
        "- How they are shown is the story's verdict at the start; a later change of verdict is not in the shares.",
        "- The works at each step:",
        *works,
        f"- Of the {len(cases) + sum(left_out.values())} rows of the practitioners table, left out by the first reason that applies:",
        *(f"  - {left_out.get(reason, 0)}: {reason};" for reason in LeftOut),
        "- Acts that never happened (prevented, abandoned or declined) do not count (the curator, 2026-12-25); acts",
        "  carried out that failed do. Ordering an act is not doing it.",
        "- Beings are people, animals, aliens and supernatural creatures, and those whose kind is not stated; not germs,",
        "  plants, machines or things. Someone only told something is not a being the act is done to.",
        "- What they do is the strongest of their genetic acts on a being other than themselves: create, then alter, use,",
        "  treat, observe. Each may also do what comes later in this order. Making a germ or a serum from someone's cells creates no being.",
        f"  The strongest act of {n_use} cases is `use`: they are in the tables, not in the panel.",
        "- To alter is to change the genes, also to switch them on or off, or to undo such a change. A care that does something else is to treat: another biological treatment (cells, blood, a",
        "  vaccine, a hormone), ordinary medicine done for what genetics tells (a stomach removed for an inherited risk), or one",
        "  whose doing the sources do not show; one that only tests is to observe (the curator, 2026-12-28; `../inputs/genetic_care.csv`,",
        f"  read twice by the sheet `runs/care/sheet.md`, with the reasons and which readings differed). The strongest act of {n_treat} cases is `treat`: in the tables, not in the",
        "  panel; `cares` in `deed_cases.csv` says which. Hiding or rescuing a being is no such act.",
        "- To modify alters whom it changes or was meant to change (an attempt that failed counts), not who is only reached by the",
        "  change of another, as a mother by that of her child. Who loses or gains by it untouched, as a rival robbed of his",
        "  work or a firm, is no being the act is done to, and harm to them is no cost (the curator, 2026-12-28; `../inputs/act_parts.csv`,",
        "  from the coding and, where it does not show it, from `../inputs/changed_beings.csv`, with the reasons).",
        "- Nor is somebody who only loses or gains money or goods by the making or use of something else, as a robbed firm (the curator,",
        f"  2026-12-28). Their loss is kept in `third_party_loss` of `deed_cases.csv` ({n_third} cases here) and, for those who are no case",
        "  for that reason, in the codings. Someone whose own blood or cells are taken is a being the act is done to, whatever they lose.",
        "- What it costs is the worst harm to any being they act on, in the person's own acts, genetic or not. Injury or",
        "  death: harm to life, body, genome or reproduction. Distress or captivity: any other harm (mind, liberty, bonds,",
        "  standing, wealth), or being confined. What others do to the being, and harm to anyone else, does not count.",
        f"  In {n_elsewhere} cases with a cost it falls on another being than the one of the strongest act (the donor, not the clone).",
        f"- The pain of being told something is not a cost (the curator, 2026-12-25): {n_news} cases that cost nothing have it.",
        "- What it is for, from the purposes of those genetic acts, the first group that applies:",
        *aims,
        f"  `other`: the rest, with {n_no_purpose} cases that state no purpose.",
        "- Shares: one vote per work in each bar, shared among its cases there. Not weighted by the draws. A work can be in",
        "  several bars, so the works of the bars add up to more than the works.",
        f"- Bars of fewer than {bars_of.MIN_WORKS} works are not drawn, and those of fewer than {bars_of.FEW} are pale (guessed, not measured).",
        "- The curator asked for the three questions (2026-12-25) and chose this panel from a draft. The groups of acts,",
        "  costs and aims are the session's.",
        "",
        "How to read it:",
        "",
        "- The aims were grouped after reading some of these cases: they need testing on new works.",
        "- The sheets never count being brought into existence as a harm, so a creation that costs nothing can still wrong",
        "  the being (clones made as spare bodies).",
        "- The sheets tell coders not to endorse a scientist whose genetic work brings disaster, so part of the link between",
        "  harm and villains is in the rules.",
        "- `deed_shares.csv`: one row per bar (`n_people`, `n_works` and the shares are of the cases judged).",
        "  `deed_cases.csv`: the cases, sorted by work, unit and participant.",
    ]
    return "\n".join(lines) + "\n"


def run(*, codings: Path, parts: Path, care: Path, out: Path) -> None:
    """Make the cases, count the bars, write the panel, the tables and the README."""
    practitioners = read_practitioners(codings)
    beings = read_beings(codings / "participants.csv")
    cases, left_out = make_cases(practitioners, read_actions(codings, parts, care), beings)
    if not cases:
        msg = f"{codings}: no scientist or clinician acts on a being"
        raise ValueError(msg)
    bars = count_bars(cases)
    out.mkdir(parents=True, exist_ok=True)
    (out / "deeds_panel.svg").write_text(format_panel_svg(bars), encoding="utf-8")
    (out / "deed_shares.csv").write_text(format_shares(bars), encoding="utf-8")
    (out / "deed_cases.csv").write_text(format_cases(cases), encoding="utf-8")
    works = count_works(
        read_coded_works(codings / "works.csv"),
        practitioners,
        [case.imdb_id for case in cases],
        [case.imdb_id for case in cases if case.framing != NA],
    )
    (out / "README.md").write_text(format_readme(cases, left_out, works), encoding="utf-8")
    print(f"deeds: {len(cases)} cases of {len(practitioners)} practitioner rows; {left_out.total()} left out")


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
