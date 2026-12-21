"""The plot moves of each story, found in the coded facts.

A story is a work, or one unit of a series coded in units. The moves and what each means are in
`runs/plots/reading/definitions.md`; each has one rule here, a function that says whether an action of the
story makes the move. Reads `works/codings/<id>/facts.json` for the works coded in full (`track` of
`results/codings/works.csv`) and writes to `results/plots/`:

- `moves.csv`: each story's moves, with the first action that makes each: its place in the story and its
  number in the coding;
- `move_counts.csv`: the stories and works that have each move.

Stories with fewer than `MIN_ACTIONS` coded actions are left out.

This is analysis: it only reads the codings, and the moves are never added to the coder sheets, the
prompts or the coding files (the curator, 2026-12-20).

Run: uv run code/analysis/plot_moves.py [--works FILE] [--codings DIR] [--out DIR]
"""

import argparse
import csv
import json
from collections.abc import Callable, Iterable, Mapping, Sequence
from collections.abc import Set as AbstractSet
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
CODINGS = ROOT / "works" / "codings"
WORKS = ROOT / "results" / "codings" / "works.csv"
OUT = ROOT / "results" / "plots"

WHOLE_WORK = "not_applicable"  # the unit of a work not coded in units
BEFORE_THE_STORY = 0  # the order given to a being made in no coded action
# Stories with little coded are left out (the curator, 2026-12-20); the number is guessed.
MIN_ACTIONS = 5
LAST_PART = 2 / 3  # guessed: a bond is an ending when it forms after this share of the story's actions

# What the coders write as the agent when it is no participant.
NOBODY = frozenset({"none", "not_stated", "contested", "the_work"})
ANIMATE = frozenset({"human", "animal", "alien", "plant", "supernatural", "machine", "contested"})
MADE_ORIGINS = frozenset({"cloned", "engineered", "altered", "assembled", "selected"})
UNDONE = frozenset({"failed", "stopped"})
CHANGES = frozenset({"harm", "benefit"})
ALTERING = frozenset({"engineering", "mutagenesis"})
KIN_TRAITS = frozenset({"ancestry", "identity", "kinship"})
BORN_DIFFERENT = frozenset({"trait_variant", "lineage"})
KINSHIP = frozenset({"genetic_parent_of", "genetic_sibling_of", "shares_genome_with", "genetic_source_of"})
LOVED = frozenset({"partner_of", "genetic_parent_of", "rearing_parent_of", "genetic_sibling_of"})
BAD_ENDS = frozenset({"death", "loss", "captivity"})
GOOD_ENDS = frozenset({"freedom", "gain"})


class Move(StrEnum):
    """In the order of the document."""

    BEING_MADE = "being_made"
    BEING_ALTERED = "being_altered"
    SELF_EXPERIMENT = "self_experiment"
    GERM_MADE = "germ_made"
    BREEDING_PLAN = "breeding_plan"
    FOR_LOVED_ONE = "for_loved_one"
    WARNING_IGNORED = "warning_ignored"
    CREATION_LOOSE = "creation_loose"
    GERM_LOOSE = "germ_loose"
    CREATION_HARMS = "creation_harms"
    TURNS_ON_MAKER = "turns_on_maker"
    CREATION_USED = "creation_used"
    CREATION_REJECTED = "creation_rejected"
    TRUTH_OUT = "truth_out"
    ORIGIN_LEARNT = "origin_learnt"
    BLOOD_TIE_TESTED = "blood_tie_tested"
    CHARACTER_ON_TRIAL = "character_on_trial"
    INHERITED_ILLNESS = "inherited_illness"
    CURE_SOUGHT = "cure_sought"
    PROJECT_DESTROYED = "project_destroyed"
    MAKER_FALLS = "maker_falls"
    CREATION_DIES = "creation_dies"
    CREATION_FREE = "creation_free"
    PERSECUTED_FOR_GENES = "persecuted_for_genes"


@dataclass(frozen=True, slots=True, kw_only=True)
class Patient:
    id: str
    role: str
    harmed: bool
    changed: bool  # some outcome for better or worse


@dataclass(frozen=True, slots=True, kw_only=True)
class Action:
    order: int  # its number in the coding, which other parts of the coding refer to
    place: int  # its place in the story, from 1
    unit: str
    act: str
    agents: frozenset[str]
    instigators: frozenset[str]
    intentional: bool
    patients: tuple[Patient, ...]
    purposes: frozenset[str]
    motives: frozenset[str]
    techniques: frozenset[str]
    traits: frozenset[str]
    by_heredity: bool
    defies: frozenset[str]
    success: str
    happened: bool

    @property
    def patient_ids(self) -> frozenset[str]:
        return frozenset(patient.id for patient in self.patients)

    @property
    def harmed_ids(self) -> frozenset[str]:
        return frozenset(patient.id for patient in self.patients if patient.harmed)

    @property
    def is_genetic(self) -> bool:
        """By its technique, which the coders leave at `not_applicable` on a non-genetic action."""
        return self.act != "argue" and (self.by_heredity or self.techniques != {"not_applicable"})

    def get_ids(self, role: str) -> frozenset[str]:
        return frozenset(patient.id for patient in self.patients if patient.role == role)


@dataclass(frozen=True, slots=True, kw_only=True)
class Participant:
    id: str
    kinds: frozenset[str]  # empty for an abstract participant (knowledge, idea, practice)
    origin: str
    genetic_status: frozenset[str]
    variant_origin: str
    knows_origin: str
    learns_origin_after: frozenset[int]
    altered_after: frozenset[int]
    roles: frozendict[str, str]  # narrative role by unit, or WHOLE_WORK
    ends: frozendict[int, str]  # fate by the action that ends their story
    claim: str
    is_tested_idea: bool
    is_knowledge: bool

    @property
    def is_animate(self) -> bool:
        return not self.kinds.isdisjoint(ANIMATE)

    @property
    def is_organisation(self) -> bool:
        """The coders give a company or a state the kind of its people, and no origin."""
        return self.is_animate and self.origin == "not_applicable"

    @property
    def is_germ(self) -> bool:
        return "microbe" in self.kinds


@dataclass(frozen=True, slots=True)
class Relation:
    a: str
    kind: str
    b: str
    is_secret: bool


@dataclass(frozen=True, slots=True, kw_only=True)
class Work:
    imdb_id: str
    title: str
    units: tuple[str, ...]
    participants: frozendict[str, Participant]
    relations: tuple[Relation, ...]
    actions: tuple[Action, ...]  # in story order
    made: frozendict[str, int]  # each being or germ made or altered: the place of the action that did it
    makers: frozendict[str, frozenset[str]]  # each of those: who made or altered it on purpose


@dataclass(frozen=True, slots=True, kw_only=True)
class MoveRow:
    imdb_id: str
    title: str
    unit: str
    move: Move
    place: int
    order: int


def _has_happened(item: Mapping[str, Any], elsewhere: AbstractSet[str]) -> bool:
    """The coders' `failed` and `stopped` say that the agent's plan came to nothing. The act happened all
    the same when it changed someone, or when the being it made is in other actions (`elsewhere`)."""
    if item["success"] not in UNDONE:
        return True
    changed = any(outcome["valence"] in CHANGES for p in item["patients"] for outcome in p["outcomes"])
    made = item["act"] == "create" and any(
        patient["role"] == "product" and patient["id"] in elsewhere for patient in item["patients"]
    )
    return bool(changed or made)


def _get_item_ids(item: Mapping[str, Any]) -> set[str]:
    return {*item["agents"], *(patient["id"] for patient in item["patients"])}


def _get_places(items: Iterable[Mapping[str, Any]]) -> frozendict[int, int]:
    """The place in the story of each action, by its order. An action added when the coding was revised
    has a high order, and `placed_after` names the action it follows."""
    anchors = {item["order"]: item["placed_after"] for item in items if "placed_after" in item}
    orders = {item["order"] for item in items}
    for order, anchor in anchors.items():
        # An added action has a higher order than the one it follows, so there are no cycles.
        if anchor not in orders | {BEFORE_THE_STORY} or anchor >= order:
            msg = f"action {order} is placed after {anchor}, which is no earlier action"
            raise ValueError(msg)

    def get_path(order: int) -> tuple[int, ...]:
        return (*get_path(anchors[order]), order) if order in anchors else (order,)

    return frozendict({order: place for place, order in enumerate(sorted(orders, key=get_path), start=1)})


def _parse_action(item: Mapping[str, Any], place: int, elsewhere: AbstractSet[str]) -> Action:
    return Action(
        order=item["order"],
        place=place,
        unit=item["unit"],
        act=item["act"],
        agents=frozenset(item["agents"]) - NOBODY,
        instigators=frozenset(item["instigator"]) - NOBODY,
        intentional=item["agency"] == "intentional",
        patients=tuple(
            Patient(
                id=patient["id"],
                role=patient["role"],
                harmed=any(outcome["valence"] == "harm" for outcome in patient["outcomes"]),
                changed=any(outcome["valence"] in CHANGES for outcome in patient["outcomes"]),
            )
            for patient in item["patients"]
        ),
        purposes=frozenset(item["purpose"]),
        motives=frozenset(item["motive"]),
        techniques=frozenset(item["technique"]),
        traits=frozenset(item["trait"]) - {"none"},
        by_heredity=item["by_heredity"] == "yes",
        defies=frozenset(item["defies"]),
        success=item["success"],
        happened=_has_happened(item, elsewhere),
    )


def _get_changes(item: Mapping[str, Any], trait: str, value: str) -> frozenset[int]:
    """The orders of the actions after which the trait has the value."""
    return frozenset(
        change["after"] for change in item["changes"] if change["trait"] == trait and change["value"] == value
    )


def _parse_participant(item: Mapping[str, Any]) -> Participant:
    if "abstract" in item:
        is_idea = item["abstract"] == "idea"
        return Participant(
            id=item["id"],
            kinds=frozenset(),
            origin="not_applicable",
            genetic_status=frozenset(),
            variant_origin="not_applicable",
            knows_origin="not_applicable",
            learns_origin_after=frozenset(),
            altered_after=frozenset(),
            roles=frozendict(),
            ends=frozendict(),
            claim=item["claim"] if is_idea else "not_applicable",
            is_tested_idea=is_idea and item["built_to_test"] == "yes",
            is_knowledge=item["abstract"] == "knowledge",
        )
    role = item["narrative_role"]
    return Participant(
        id=item["id"],
        kinds=frozenset(item["kind"]),
        origin=item["origin"],
        genetic_status=frozenset(item["genetic_status"]),
        variant_origin=item["variant_origin"],
        knows_origin=item["knows_origin"],
        learns_origin_after=_get_changes(item, "knows_origin", "yes"),
        altered_after=_get_changes(item, "origin", "altered"),
        roles=frozendict(
            {WHOLE_WORK: role} if isinstance(role, str) else {r["unit"]: r["value"] for r in role}
        ),
        ends=frozendict({end["action"]: end["fate"] for end in item["story_end"]}),
        claim="not_applicable",
        is_tested_idea=False,
        is_knowledge=False,
    )


def _get_altered(action: Action) -> frozenset[str]:
    """Whom an act changes, or the treatment it applies. Where the plan failed, or the act is only the
    use of a technique, those it left as they were are not counted."""
    if not (action.intentional and action.happened):
        return frozenset()
    affected = action.get_ids("affected")
    if action.act == "modify" and action.success not in UNDONE:
        return affected
    if action.act == "modify" or (action.act == "use" and not action.techniques.isdisjoint(ALTERING)):
        return affected & frozenset(patient.id for patient in action.patients if patient.changed)
    return frozenset()


def _is_making(action: Action) -> bool:
    if action.act == "create":
        return action.intentional and action.happened
    return bool(_get_altered(action)) or (action.act == "modify" and action.intentional and action.happened)


def _find_made(
    participants: Mapping[str, Participant], relations: Iterable[Relation], actions: Sequence[Action]
) -> tuple[frozendict[str, int], frozendict[str, frozenset[str]]]:
    """The beings and germs made or altered, and by whom when it was on purpose. A being whose origin says
    it was made, in no coded action, is made before the story; so are the members of a made population."""
    places = {BEFORE_THE_STORY: BEFORE_THE_STORY} | {action.order: action.place for action in actions}
    made: dict[str, int] = {}
    makers: dict[str, set[str]] = {}
    for action in actions:
        if not _is_making(action):
            continue
        altered = {pid for pid in _get_altered(action) if not participants[pid].is_organisation}
        for pid in action.get_ids("product") | altered:
            if participants[pid].is_animate or participants[pid].is_germ:
                made.setdefault(pid, action.place)
                makers.setdefault(pid, set()).update(action.agents | action.instigators)
    products = {pid for action in actions if _is_making(action) for pid in action.get_ids("product")}
    for pid, participant in participants.items():
        if participant.is_animate and participant.origin in MADE_ORIGINS:
            made.setdefault(pid, BEFORE_THE_STORY)
            if participant.origin != "altered" and pid not in products:
                made[pid] = BEFORE_THE_STORY
        for order in participant.altered_after:
            if order not in places:
                msg = f"{pid} is altered after {order}, which is no action"
                raise ValueError(msg)
            place = places[order]
            made[pid] = min(made.get(pid, place), place)
    for relation in relations:
        if relation.kind == "member_of" and relation.b in made and participants[relation.b].is_animate:
            made.setdefault(relation.a, made[relation.b])
            makers.setdefault(relation.a, set()).update(makers.get(relation.b, set()))
    return frozendict(made), frozendict({pid: frozenset(who) for pid, who in makers.items()})


def parse_work(facts: Mapping[str, Any]) -> Work:
    try:
        return _parse_work(facts)
    except ValueError as err:
        msg = f"{facts['imdb_id']}: {err}"
        raise ValueError(msg) from err


def _parse_work(facts: Mapping[str, Any]) -> Work:
    participants = frozendict({item["id"]: _parse_participant(item) for item in facts["participants"]})
    relations = tuple(
        Relation(item["a"], item["relation"], item["b"], item["known_at_start"].startswith("secret"))
        for item in facts["relations"]
    )
    places = _get_places(facts["actions"])
    actions = tuple(
        sorted(
            (
                _parse_action(
                    item,
                    places[item["order"]],
                    {
                        pid
                        for other in facts["actions"]
                        if other["act"] != "create" and other["order"] != item["order"]
                        for pid in _get_item_ids(other)
                    },
                )
                for item in facts["actions"]
            ),
            key=lambda action: action.place,
        )
    )
    made, makers = _find_made(participants, relations, actions)
    return Work(
        imdb_id=facts["imdb_id"],
        title=facts["title"],
        units=tuple(unit["label"] for unit in facts["units"]) or (WHOLE_WORK,),
        participants=participants,
        relations=relations,
        actions=actions,
        made=made,
        makers=makers,
    )


def _get_role(work: Work, pid: str, unit: str) -> str:
    roles = work.participants[pid].roles
    return roles.get(unit, roles.get(WHOLE_WORK, "not_applicable"))


def _get_animate(work: Work, pids: Iterable[str]) -> frozenset[str]:
    return frozenset(pid for pid in pids if pid in work.participants and work.participants[pid].is_animate)


def _get_germs(work: Work, pids: Iterable[str]) -> frozenset[str]:
    return frozenset(pid for pid in pids if pid in work.participants and work.participants[pid].is_germ)


def _get_creations(work: Work, pids: Iterable[str], place: int) -> frozenset[str]:
    """Those already made or altered before the action."""
    return frozenset(pid for pid in _get_animate(work, pids) if pid in work.made and work.made[pid] < place)


def _is_being_made(work: Work, action: Action) -> bool:
    return (
        action.act == "create" and _is_making(action) and bool(_get_animate(work, action.get_ids("product")))
    )


def _is_being_altered(work: Work, action: Action) -> bool:
    """Undoing a change is a cure, not another alteration."""
    others = _get_animate(work, _get_altered(action) - action.agents)
    if "heal" in action.purposes:
        others -= _get_creations(work, others, action.place)
    return bool(others)


def _is_self_experiment(work: Work, action: Action) -> bool:
    return bool(_get_animate(work, _get_altered(action) & action.agents))


def _is_germ_made(work: Work, action: Action) -> bool:
    return action.act == "create" and _is_making(action) and bool(_get_germs(work, action.get_ids("product")))


def _is_breeding_plan(_work: Work, action: Action) -> bool:
    if action.act == "argue" or not action.intentional:
        return False
    if "shape_heredity" in action.purposes or (action.act == "prevent" and action.by_heredity):
        return True
    bred = {"natural_reproduction", "assisted_reproduction", "selection"}
    return not action.techniques.isdisjoint(bred) and (
        action.by_heredity or not action.purposes.isdisjoint({"enhance", "mastery"})
    )


def _is_for_loved_one(work: Work, action: Action) -> bool:
    makes = _is_making(action)
    if not makes and not (action.act == "use" and "replicate" in action.purposes):
        return False
    if "love" in action.motives and action.patient_ids - action.agents:
        return True
    who = action.agents | action.instigators
    healed = action.get_ids("affected") - who if "heal" in action.purposes else frozenset()
    dead = {r.b for r in work.relations if r.kind == "continues" and r.a in action.patient_ids}
    loved = dead | healed
    return any(
        relation.kind in LOVED
        and ((relation.a in who and relation.b in loved) or (relation.b in who and relation.a in loved))
        for relation in work.relations
    )


def _is_warning_ignored(work: Work, action: Action) -> bool:
    concerned = _get_creations(work, action.patient_ids, action.place) | _get_germs(work, action.patient_ids)
    return "warning" in action.defies and (action.is_genetic or bool(concerned))


def _is_creation_loose(work: Work, action: Action) -> bool:
    return (
        action.act == "free"
        and action.happened
        and bool(_get_creations(work, action.patient_ids - action.harmed_ids, action.place))
    )


def _is_germ_loose(work: Work, action: Action) -> bool:
    if action.act == "free":
        return action.happened and bool(_get_germs(work, action.patient_ids))
    spreads = bool(_get_germs(work, action.agents)) or "contagion" in action.techniques
    return spreads and bool(action.harmed_ids)


def _get_attacked(action: Action) -> frozenset[str]:
    """Whom an action attacks, even if it is stopped, or harms by using or holding them."""
    if action.act == "damage":
        return action.get_ids("affected") - action.agents
    if action.act in {"use", "confine", "modify"}:
        return action.harmed_ids - action.agents
    return frozenset()


def _get_victims(work: Work, action: Action) -> frozenset[str]:
    """Whom a creation harms or attacks in an action, its fights with an antagonist and its defence of others
    left out."""
    if "protect" in action.purposes or not _get_creations(work, action.agents, action.place):
        return frozenset()
    return frozenset(
        pid for pid in _get_attacked(action) if _get_role(work, pid, action.unit) != "antagonist"
    )


def _is_creation_harming(work: Work, action: Action) -> bool:
    return bool(_get_victims(work, action))


def _is_turning_on_maker(work: Work, action: Action) -> bool:
    """On who made it, or on those who work for or belong to who made it; an antagonist too."""
    for creation in _get_creations(work, action.agents, action.place):
        makers = work.makers.get(creation, frozenset()) - {creation}
        people = {
            relation.a
            for relation in work.relations
            if relation.kind in {"works_under", "member_of"} and relation.b in makers
        }
        if _get_attacked(action) & (makers | (people - work.made.keys())):
            return True
    return False


def _is_creation_used(work: Work, action: Action) -> bool:
    """Held, used, altered again other than to heal it, or its body taken as material."""
    if not action.happened:
        return False
    if action.act in {"use", "confine"}:
        subjects = action.patient_ids
    else:
        subjects = action.get_ids("source") | action.get_ids("carrier")
        if action.act == "modify" and "heal" not in action.purposes:
            subjects |= action.get_ids("affected")
    return bool(_get_creations(work, subjects - action.agents, action.place))


def _is_creation_rejected(work: Work, action: Action) -> bool:
    """Attacked by no other creation and without having done harm first, unless it is for its genes."""
    if action.act not in {"damage", "reject"}:
        return False
    targets = _get_creations(work, action.patient_ids - action.agents, action.place)
    if action.by_heredity:
        return bool(targets)
    if _get_creations(work, action.agents, action.place):
        return False
    harmful = {
        pid
        for earlier in work.actions
        if earlier.place < action.place and _get_victims(work, earlier)
        for pid in earlier.agents
    }
    return bool(targets if action.act == "reject" else targets - harmful)


def _is_truth_out(work: Work, action: Action) -> bool:
    """The coders often leave out the hiding, or code it in another storyline, so any knowledge found or
    told counts."""
    return action.act in {"discover", "reveal"} and any(
        work.participants[pid].is_knowledge for pid in action.get_ids("topic")
    )


def _is_origin_learnt(work: Work, action: Action) -> bool:
    if action.act not in {"discover", "reveal"}:
        return False
    if any(action.order in participant.learns_origin_after for participant in work.participants.values()):
        return True
    learners = action.agents if action.act == "discover" else action.get_ids("addressee")
    return not action.traits.isdisjoint(KIN_TRAITS) and any(
        work.participants[pid].knows_origin != "not_applicable" for pid in _get_animate(work, learners)
    )


def _is_blood_tie_tested(work: Work, action: Action) -> bool:
    if action.act not in {"discover", "reveal"}:
        return False
    if action.techniques.isdisjoint({"molecular_test", "inference"}):
        return False
    if action.traits.isdisjoint(KIN_TRAITS):
        return False
    people = _get_animate(work, action.patient_ids)
    return any(
        relation.kind in KINSHIP and relation.is_secret and not people.isdisjoint({relation.a, relation.b})
        for relation in work.relations
    )


def _is_character_on_trial(work: Work, action: Action) -> bool:
    """The coders list an idea the work tests even when no action names it; in a work that is one story, it
    then counts from the first action."""
    tested = {p.id for p in work.participants.values() if p.is_tested_idea and p.claim == "mind"}
    if tested & action.patient_ids:
        return True
    named = {pid for other in work.actions for pid in other.patient_ids}
    return action is work.actions[0] and work.units == (WHOLE_WORK,) and bool(tested - named)


def _is_inherited_illness(work: Work, action: Action) -> bool:
    if "disease" not in action.traits:
        return False
    return action.act == "transmit" or any(
        "disease_variant" in work.participants[pid].genetic_status
        and work.participants[pid].variant_origin == "inherited"
        for pid in action.patient_ids
    )


def _is_cure_sought(work: Work, action: Action) -> bool:
    """By genetic means, or by any for a creation or against a germ already loose in this story."""
    if "heal" not in action.purposes or action.act not in {"care", "create", "modify", "use"}:
        return False
    if action.is_genetic or _get_creations(work, action.patient_ids, action.place):
        return True
    return any(
        _is_germ_loose(work, earlier)
        for earlier in work.actions
        if earlier.unit == action.unit and earlier.place < action.place
    )


def _is_project_destroyed(_work: Work, action: Action) -> bool:
    """The coders use `halt` only for a genetic project, its samples or its records."""
    return action.act == "halt" and action.success not in UNDONE


def _is_maker_falling(work: Work, action: Action) -> bool:
    """A maker whose creation or germ appears in this story."""
    here = {
        pid for other in work.actions if other.unit == action.unit for pid in other.patient_ids | other.agents
    }
    makers = {maker for creation, who in work.makers.items() if creation in here for maker in who}
    return any(work.participants[pid].ends.get(action.order) in BAD_ENDS for pid in makers & here)


def _is_creation_dying(work: Work, action: Action) -> bool:
    return any(
        participant.ends.get(action.order) == "death"
        and bool(_get_creations(work, (participant.id,), action.place))
        for participant in work.participants.values()
    )


def _is_creation_free(work: Work, action: Action) -> bool:
    ended = {p.id for p in work.participants.values() if p.ends.get(action.order) in GOOD_ENDS}
    if _get_creations(work, ended, action.place):
        return True
    places = [other.place for other in work.actions if other.unit == action.unit]
    is_late = places.index(action.place) + 1 > LAST_PART * len(places)
    bonded = _get_creations(work, action.patient_ids | action.agents, action.place)
    return action.act == "accept" and is_late and bool(bonded)


def _is_persecuted(work: Work, action: Action) -> bool:
    """Someone born different, or kept from having children for their heredity, and not a creation."""
    if not action.by_heredity:
        return False
    people = _get_animate(work, action.patient_ids - action.agents)
    people -= _get_creations(work, people, action.place)
    if action.act in {"prevent", "rule"}:
        return bool(people)
    return action.act in {"damage", "use", "confine", "reject"} and any(
        not work.participants[pid].genetic_status.isdisjoint(BORN_DIFFERENT) for pid in people
    )


type Rule = Callable[[Work, Action], bool]
RULES: frozendict[Move, Rule] = frozendict(
    {
        Move.BEING_MADE: _is_being_made,
        Move.BEING_ALTERED: _is_being_altered,
        Move.SELF_EXPERIMENT: _is_self_experiment,
        Move.GERM_MADE: _is_germ_made,
        Move.BREEDING_PLAN: _is_breeding_plan,
        Move.FOR_LOVED_ONE: _is_for_loved_one,
        Move.WARNING_IGNORED: _is_warning_ignored,
        Move.CREATION_LOOSE: _is_creation_loose,
        Move.GERM_LOOSE: _is_germ_loose,
        Move.CREATION_HARMS: _is_creation_harming,
        Move.TURNS_ON_MAKER: _is_turning_on_maker,
        Move.CREATION_USED: _is_creation_used,
        Move.CREATION_REJECTED: _is_creation_rejected,
        Move.TRUTH_OUT: _is_truth_out,
        Move.ORIGIN_LEARNT: _is_origin_learnt,
        Move.BLOOD_TIE_TESTED: _is_blood_tie_tested,
        Move.CHARACTER_ON_TRIAL: _is_character_on_trial,
        Move.INHERITED_ILLNESS: _is_inherited_illness,
        Move.CURE_SOUGHT: _is_cure_sought,
        Move.PROJECT_DESTROYED: _is_project_destroyed,
        Move.MAKER_FALLS: _is_maker_falling,
        Move.CREATION_DIES: _is_creation_dying,
        Move.CREATION_FREE: _is_creation_free,
        Move.PERSECUTED_FOR_GENES: _is_persecuted,
    }
)


def find_moves(work: Work, unit: str) -> frozendict[Move, int]:
    """Each move of the story, with the order of the first action that makes it."""
    found: dict[Move, int] = {}
    for action in work.actions:
        if action.unit != unit:
            continue
        for move, rule in RULES.items():
            if move not in found and rule(work, action):
                found[move] = action.order
    return frozendict(found)


def read_works(codings: Path, works: Path) -> tuple[Work, ...]:
    """The works coded in full."""
    with works.open(encoding="utf-8", newline="") as file:
        ids = [row["imdb_id"] for row in csv.DictReader(file) if row["track"] == "full"]
    parsed = []
    for imdb_id in sorted(ids):
        with (codings / imdb_id / "facts.json").open(encoding="utf-8") as file:
            parsed.append(parse_work(json.load(file)))
    return tuple(parsed)


def select_stories(works: Iterable[Work]) -> tuple[tuple[Work, str], ...]:
    """Each story, as its work and unit, that has enough coded actions to show its plot."""
    return tuple(
        (work, unit)
        for work in works
        for unit in work.units
        if sum(action.unit == unit for action in work.actions) >= MIN_ACTIONS
    )


def _make_rows(stories: Iterable[tuple[Work, str]]) -> tuple[MoveRow, ...]:
    """The stories in the order given, the moves of each in the order they happen."""
    rows = []
    for work, unit in stories:
        places = {action.order: action.place for action in work.actions}
        story = [
            MoveRow(
                imdb_id=work.imdb_id, title=work.title, unit=unit, move=move, place=places[order], order=order
            )
            for move, order in find_moves(work, unit).items()
        ]
        rows.extend(sorted(story, key=lambda row: (row.place, list(Move).index(row.move))))
    return tuple(rows)


def _write_moves(path: Path, rows: Iterable[MoveRow]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["imdb_id", "title", "unit", "move", "place", "order"])
        writer.writerows([row.imdb_id, row.title, row.unit, row.move, row.place, row.order] for row in rows)


def _write_counts(path: Path, rows: Sequence[MoveRow]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["move", "n_stories", "n_works"])
        for move in Move:
            having = [row for row in rows if row.move == move]
            writer.writerow([move, len(having), len({row.imdb_id for row in having})])


def main() -> None:
    parser = argparse.ArgumentParser(description="Find the plot moves of each story.")
    parser.add_argument("--works", type=Path, default=WORKS)
    parser.add_argument("--codings", type=Path, default=CODINGS)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    works = read_works(args.codings, args.works)
    stories = select_stories(works)
    rows = _make_rows(stories)
    args.out.mkdir(parents=True, exist_ok=True)
    _write_moves(args.out / "moves.csv", rows)
    _write_counts(args.out / "move_counts.csv", rows)
    n_left_out = sum(len(work.units) for work in works) - len(stories)
    n_works = len({work.imdb_id for work, _ in stories})
    print(f"{len(stories)} stories in {n_works} works; {n_left_out} stories left out; {len(rows)} moves")


if __name__ == "__main__":
    main()
