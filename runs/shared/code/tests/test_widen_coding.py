"""Tests for widen_coding.py: a genetics-only coding read in the shape of the shared sheets."""

import copy
from typing import Any

import widen_coding

NA = "not_applicable"
CLONING = {
    "order": 1,
    "unit": NA,
    "act": "create",
    "agency": "intentional",
    "agents": ["DR"],
    "technique": ["cloning"],
    "trait": ["none"],
    "by_heredity": "no",
}
CHASE = {**CLONING, "order": 2, "act": "damage", "technique": [NA]}


def _facts() -> dict[str, Any]:
    return {
        "units": [],
        "participants": [
            {"id": "DR", "kind": ["human"], "expertise": ["clinician"]},
            {"id": "LAY", "kind": ["human"], "expertise": ["lay"]},
            {"id": "ID", "abstract": "idea"},
        ],
        "actions": [CLONING, CHASE],
    }


def test_genetic_acts_get_the_genetic_field_and_the_others_none() -> None:
    facts = widen_coding.widen_facts(_facts())
    assert [action["field"] for action in facts["actions"]] == [["genetic"], ["none"]]
    assert [action["practice_status"] for action in facts["actions"]] == ["not_stated", NA]
    assert facts["actions"][0]["technique_care"] == [NA]
    assert facts["fields"] == [
        {"field": "genetic", "unit": NA, "relevance": "relevant", "identification": "no"}
    ]


def test_what_the_old_coding_does_not_say_is_not_stated() -> None:
    doctor, lay, idea = widen_coding.widen_facts(_facts())["participants"]
    assert (doctor["profession"], lay["profession"]) == (["not_stated"], [NA])
    assert idea["field"] == ["not_stated"]


def test_genetics_drives_every_unit() -> None:
    facts = {**_facts(), "units": [{"label": "A"}, {"label": "B"}]}
    assert [record["unit"] for record in widen_coding.widen_facts(facts)["fields"]] == ["A", "B"]


def test_the_judgements_are_about_genetics() -> None:
    judgements = {
        "directions": [{"element": "action", "ref": 1, "direction": 1}],
        "scientists": [
            {"participant": "DR", "weighs_people_first": "yes"},
            {"participant": "LAY", "weighs_people_first": NA},
        ],
        "intervention_outcome": {"value": "mixed", "reason": "r"},
        "portrayal": [{"unit": NA, "value": "mixed"}],
    }
    before = copy.deepcopy(judgements)
    wide = widen_coding.widen_judgements(judgements)
    assert wide["directions"][0]["field"] == "genetic"
    assert [row["fields"] for row in wide["scientists"]] == [["genetic"], ["none"]]
    assert wide["intervention_outcome"] == [{"field": "genetic", "value": "mixed", "reason": "r"}]
    assert wide["portrayal"] == [{"unit": NA, "value": "mixed", "field": "genetic"}]
    assert judgements == before
