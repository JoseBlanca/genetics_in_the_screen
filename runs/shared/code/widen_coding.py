"""A coding made with the genetics-only sheets, read in the shape of the shared sheets: its genetic
acts get the field `genetic`, its other acts none, and every new slot its default or `not_stated`.
Nothing is written: the callers (the regression check, the tests) work on the result."""

from collections.abc import Mapping
from typing import Any

import validate_coding
from story_fields import NO_FIELD, Field, Relevance

NOT_APPLICABLE = "not_applicable"
NOT_STATED = "not_stated"


def _widen_participant(participant: Mapping[str, Any]) -> dict[str, Any]:
    if "abstract" in participant:
        return {**participant, "field": [NOT_STATED]}
    profession = NOT_STATED if "clinician" in participant["expertise"] else NOT_APPLICABLE
    return {**participant, "profession": [profession]}


def _widen_action(action: Mapping[str, Any], participants: Mapping[str, Any]) -> dict[str, Any]:
    is_genetic = validate_coding.is_genetic(action, participants)
    wide = {
        **action,
        "field": [str(Field.GENETIC) if is_genetic else NO_FIELD],
        "technique_reproduction": [NOT_APPLICABLE],
        "technique_care": [NOT_APPLICABLE],
        "technique_mind": [NOT_APPLICABLE],
        "animal_experiment": "no",
        "plant_experiment": "no",
        "cost_to_animal": NOT_APPLICABLE,
        "practice_kind": [NOT_APPLICABLE],
    }
    takes_status = validate_coding.takes_practice_status(wide)
    return {**wide, "practice_status": NOT_STATED if takes_status else NOT_APPLICABLE}


def widen_facts(facts: Mapping[str, Any]) -> dict[str, Any]:
    """The fact coding with genetics driving the story of the work, or of each of its units: the
    genetic sheets coded it in every work. Whether it was central is in the work's scope, not here."""
    labels = [unit["label"] for unit in facts["units"]] or [NOT_APPLICABLE]
    participants = [_widen_participant(participant) for participant in facts["participants"]]
    by_id = {participant["id"]: participant for participant in participants}
    fields = [
        {
            "field": str(Field.GENETIC),
            "unit": label,
            "relevance": str(Relevance.RELEVANT),
            "identification": "no",
        }
        for label in labels
    ]
    return {
        **facts,
        "fields": fields,
        "defends_nature": NOT_APPLICABLE,
        "participants": participants,
        "actions": [_widen_action(action, by_id) for action in facts["actions"]],
    }


def widen_judgements(judgements: Mapping[str, Any]) -> dict[str, Any]:
    """The judgements, with every direction, portrayal and practitioner toward genetics."""
    genetic = str(Field.GENETIC)
    scientists = [
        {**row, "fields": [NO_FIELD if row["weighs_people_first"] == NOT_APPLICABLE else genetic]}
        for row in judgements["scientists"]
    ]
    return {
        **judgements,
        "directions": [{**row, "field": genetic} for row in judgements["directions"]],
        "scientists": scientists,
        "intervention_outcome": [{"field": genetic, **judgements["intervention_outcome"]}],
        "portrayal": [{**row, "field": genetic} for row in judgements["portrayal"]],
    }
