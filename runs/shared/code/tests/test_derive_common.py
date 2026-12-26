"""Tests for the reading of the facts in code/codification/derive_common.py."""

import derive_common
import derive_portrayal


def _facts() -> derive_common.Facts:
    change = {"trait": "origin", "value": "altered", "after": 3, "because_of": [3]}
    other = {"trait": "knows_origin", "value": "yes", "after": 4, "because_of": [4]}
    return derive_common.Facts(
        {
            "participants": [
                {"id": "MAN", "origin": "natural", "changes": [change, other]},
                {"id": "CLONE", "origin": "cloned", "changes": []},
                {"id": "PLAIN", "origin": "natural"},
            ],
            "actions": [
                {"order": 2, "act": "use"},
                {"order": 3, "act": "modify"},
                {"order": 5, "act": "use"},
                {"order": 9, "act": "use", "placed_after": 1},
            ],
        }
    )


def test_a_being_altered_in_the_story_has_the_altered_origin_only_after_the_act() -> None:
    facts = _facts()
    assert facts.origin_at("MAN", 2) == "natural"
    assert facts.origin_at("MAN", 3) == "natural"
    assert facts.origin_at("MAN", 5) == "altered"


def test_an_action_added_later_counts_at_its_place_in_the_story() -> None:
    assert _facts().origin_at("MAN", 9) == "natural"


def test_an_origin_that_does_not_change_holds_at_every_act() -> None:
    facts = _facts()
    assert facts.origin_at("CLONE", 2) == "cloned"
    assert facts.origin_at("PLAIN", 5) == "natural"
    assert facts.origin_at("NOBODY", 5) == "not_stated"


def test_two_actions_added_at_one_point_and_one_after_them_keep_their_order() -> None:
    facts = derive_common.Facts(
        {
            "actions": [
                {"order": 1, "act": "use"},
                {"order": 2, "act": "use"},
                {"order": 8, "act": "modify", "placed_after": 1},
                {"order": 9, "act": "use", "placed_after": 1},
                {"order": 10, "act": "use", "placed_after": 8},
            ]
        }
    )
    assert sorted(facts.actions, key=facts.story_place) == [1, 8, 10, 9, 2]


def _derive_role(use_order: int) -> object:
    """Of one who alters a natural man at action 3 and uses him at `use_order`."""

    def make_act(order: int, act: str) -> dict[str, object]:
        return {
            "order": order,
            "unit": "not_applicable",
            "act": act,
            "agents": ["DOC"],
            "instigator": ["none"],
            "patients": [{"id": "MAN", "role": "affected", "outcomes": []}],
            "field": ["genetic"],
            "technique": ["engineering"],
            "trait": ["body"],
            "by_heredity": "no",
            "purpose": ["know"],
            "motive": ["curiosity"],
            "backstory": "no",
        }

    facts = derive_common.Facts(
        {
            "participants": [
                {
                    "id": "DOC",
                    "origin": "natural",
                    "affiliation": ["independent"],
                    "expertise": ["scientist"],
                },
                {
                    "id": "MAN",
                    "origin": "natural",
                    "changes": [{"trait": "origin", "value": "altered", "after": 3}],
                },
            ],
            "actions": [make_act(3, "modify"), make_act(use_order, "use")],
        }
    )
    (row,) = derive_portrayal.practitioners_B(facts, [], [], "not_applicable", "genetic", [])
    return row["role"]


def test_using_a_man_one_has_altered_is_deploying_and_using_him_before_is_not() -> None:
    assert _derive_role(5) == "creator_and_deployer"
    assert _derive_role(2) == "creator"


def _mt(answer: str) -> dict[str, object]:
    """An MT entry: CH bears both poles, act 5 and the idea ID are cited on both."""
    return {
        "code": "MT-A1",
        "answer": answer,
        "poles": [{"bearers": ["CH", "AB"], "acts": [5]}, {"bearers": ["CH"], "acts": [5, 7]}],
        "other": {
            "pole_cites": [{"relations": [], "abstract": ["ID"]}, {"relations": [], "abstract": ["ID"]}]
        },
    }


def test_an_element_cited_on_both_poles_carries_nothing_when_the_work_decides() -> None:
    # the curator, 2026-12-22 (batch-2 feedback): judged from the facts instead of `contested`
    decided, open_ = _mt("pole_1"), _mt("open")
    assert derive_common.carried_value(decided, "participant", "ID", "B") is None
    assert derive_common.carried_value(decided, "action", 5, "B") is None
    assert derive_common.carried_value(open_, "participant", "ID", "B") == "contested"
    assert derive_common.carried_value(open_, "action", 5, "B") == "contested"


def test_a_bearer_of_both_poles_stays_contested_when_the_work_decides() -> None:
    assert derive_common.carried_value(_mt("pole_1"), "participant", "CH", "B") == "contested"
    assert derive_common.carried_value(_mt("pole_1"), "participant", "AB", "B") == "endorsed"


def test_a_change_of_narrative_role_may_be_given_per_unit() -> None:
    change = {
        "trait": "narrative_role",
        "value": [{"unit": "A", "value": "protagonist"}],
        "after": 1,
        "because_of": [1],
    }
    roles = [{"unit": "A", "value": "minor"}, {"unit": "B", "value": "supporting"}]
    facts = derive_common.Facts(
        {
            "participants": [{"id": "WK", "narrative_role": roles, "changes": [change]}],
            "actions": [{"order": 1, "act": "use", "unit": "A"}],
        }
    )
    assert facts.narrative_roles("WK", "A") == {"minor", "protagonist"}
    assert facts.narrative_roles("WK", "B") == {"supporting"}
    assert facts.narrative_roles("WK") == {"minor", "supporting", "protagonist"}


def test_a_plain_change_of_narrative_role_stays_in_the_unit_of_its_act() -> None:
    change = {"trait": "narrative_role", "value": "protagonist", "after": 1, "because_of": [1]}
    roles = [{"unit": "A", "value": "minor"}, {"unit": "B", "value": "supporting"}]
    facts = derive_common.Facts(
        {
            "participants": [{"id": "WK", "narrative_role": roles, "changes": [change]}],
            "actions": [{"order": 1, "act": "use", "unit": "A"}],
        }
    )
    assert facts.narrative_roles("WK", "A") == {"minor", "protagonist"}
    assert facts.narrative_roles("WK", "B") == {"supporting"}
