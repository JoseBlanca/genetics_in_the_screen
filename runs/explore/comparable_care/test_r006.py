"""Checks of the rules of R006 on small cases counted by hand. Run: uv run pytest runs/explore/comparable_care/test_r006.py"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyse
from common import outcome, payers, recipients, somebody, subjects, worst

EVERYBODY = {"A", "B", "C"}


def who(i, role="affected", consent="agreed", **o):
    return {"id": i, "role": role, "consent": consent, "outcomes": [{"domain": d, "valence": v} for d, v in o.items()]}


def act(*patients, order=1, success="achieved", beneficiary=("A",), experimental="no", agents=("Z",)):
    return {"order": order, "patients": list(patients), "success": success, "beneficiary": list(beneficiary), "experimental": experimental, "purpose": ["heal"], "agents": list(agents)}


def test_a_harmed_donor_is_not_a_harmed_patient():
    a = act(who("A", body="benefit"), who("B", consent="overridden", life="harm"))
    assert outcome([a]) == "helps"
    assert payers([a], EVERYBODY) == {"B": "taken"}


def test_without_a_named_beneficiary_everybody_affected_is_a_patient():
    a = act(who("A", body="benefit"), who("B", life="harm"), beneficiary=("not_stated",))
    assert outcome([a]) == "both"


@pytest.mark.parametrize(("patient", "expected"), [
    (who("B", role="source"), "given"),
    (who("B", role="source", consent="not_stated"), "unclear"),
    (who("B", role="source", consent="no_one"), "taken"),
    (who("B", consent="agreed", body="harm"), "given"),
    (who("B", consent="agreed", standing="harm"), "nobody_coded"),
    (who("B", role="addressee", consent="not_applicable", mind="harm"), "nobody_coded"),
    (who("G", role="source", consent="not_applicable"), "nobody_coded"),
], ids=["willing source", "source, consent not told", "source without consent", "willing and hurt", "loss of standing only", "only told", "a germ"])
def test_who_pays(patient, expected):
    assert worst(payers([act(who("A", body="benefit"), patient)], EVERYBODY)) == expected


def test_somebody_also_helped_does_not_pay():
    assert payers([act(who("A", body="benefit")), act(who("A", role="source", consent="overridden"))], EVERYBODY) == {}


def test_a_stopped_act_has_no_outcome_and_no_payer():
    a = act(who("A", body="benefit"), who("B", consent="overridden", life="harm"), success="stopped")
    assert outcome([a]) == "none_coded"
    assert payers([a], EVERYBODY) == {}


def test_research_on_oneself_is_no_cost_to_others():
    a = act(who("A", body="harm"), who("B", consent="unaware"), agents=("A",))
    assert subjects([a], EVERYBODY) == {"B": "taken"}


def test_every_condition_must_hold_in_the_act():
    good = act(who("A", body="benefit"))
    assert [analyse.qualifies(good, s, clear=True) for s in range(4)] == [True] * 4
    assert not analyse.qualifies(good, 1, clear=False)
    assert analyse.qualifies(act(who("A", consent="not_stated", body="benefit")), 1, clear=True)
    assert not analyse.qualifies(act(who("A", consent="not_stated", body="benefit")), 2, clear=True)
    assert not analyse.qualifies(act(who("A", body="benefit"), experimental="yes"), 3, clear=True)
    assert not analyse.qualifies(act(who("A", body="benefit", mind="harm")), 0, clear=True)


def test_a_work_with_several_acts_counts_once_by_their_mean():
    acts = [act(who("A", body="benefit"), order=o) for o in (1, 2, 3)]
    ws = {("medicine", "x"): {"title": "x", "acts": acts, "some": EVERYBODY, "orders": dict.fromkeys((1, 2, 3), {"care"}), "J": {1: "endorsed", 2: "condemned"}},
          ("medicine", "y"): {"title": "y", "acts": acts[:1], "some": EVERYBODY, "orders": {1: {"care"}}, "J": {}}}
    got, silent = analyse.shares(ws, 0)
    assert got["medicine"] == {"x": (0.5, 0.0, 0.0, 0.5)}
    assert silent["medicine"] == 1


def test_newcombe_against_the_published_example():
    # Newcombe 1998, table II, method 10: 56/70 - 48/80 = 0.2, interval 0.0524 to 0.3339.
    assert analyse.newcombe(56 / 70, 70, 48 / 80, 80) == pytest.approx((0.2, 0.0524, 0.3339), abs=1e-4)


def test_stratified_difference_by_hand():
    # Stratum 1: 1 and 3 works, 1 - 0, weight 3/4. Stratum 2: 2 and 2, 1 - 1, weight 1. Stratum 3 has one field only. 0.75 / 1.75 = 3/7
    cells = {1: {"a": [1], "b": [0, 0, 0]}, 2: {"a": [1, 1], "b": [1, 1]}, 3: {"a": [0]}}
    assert analyse.stratified(cells, "a", "b") == pytest.approx(3 / 7)


def test_sample_for_equivalence():
    # 2 x 0.9 x 0.1 x (2.9264 / 0.1)^2 = 154.2
    assert analyse.needed(0.9, 0.1) == 155


def test_margin_testable():
    # 2.926435 x sqrt(0.9 x 0.1 x (1/50 + 1/50)) = 0.17559
    assert analyse.margin_testable(0.9, 50, 50) == pytest.approx(0.17559, abs=1e-5)


@pytest.mark.parametrize(("patient", "expected"), [
    (who("A", standing="benefit", body="harm"), "harms"), (who("A", bonds="benefit"), "none_coded"),
    (who("A", genome="harm"), "harms"), (who("A", genome="benefit"), "none_coded"),
])
def test_only_health_counts_and_the_genome_for_harm_alone(patient, expected):
    assert outcome([act(patient)]) == expected


def test_the_worst_payer_gives_the_value():
    assert worst({"B": "given", "C": "taken"}) == "taken"
    assert worst({"B": "given", "C": "unclear"}) == "unclear"
    two = [act(who("A", body="benefit"), who("B", role="source")), act(who("A", body="benefit"), who("B", role="source", consent="no_one"))]
    assert payers(two, EVERYBODY) == {"B": "taken"}


@pytest.mark.parametrize("consent", ["overridden", "deceived", "unaware", "coerced", "proxy_deceived", "no_one"])
def test_every_kind_of_missing_agreement_is_taken(consent):
    assert payers([act(who("A", body="benefit"), who("B", role="source", consent=consent))], EVERYBODY) == {"B": "taken"}


def test_somebody_helped_but_not_treated_does_not_pay():
    assert payers([act(who("A", body="benefit"), who("B", consent="overridden", body="benefit"))], EVERYBODY) == {}


def test_a_patient_only_in_a_stopped_act_can_pay_in_another():
    assert payers([act(who("B"), beneficiary=("B",), success="stopped"), act(who("A", body="benefit"), who("B", role="source", consent="no_one"))], EVERYBODY) == {"B": "taken"}


def test_things_and_abstract_participants_are_nobody():
    people = [{"id": "A", "mind": "person"}, {"id": "D", "mind": "sentient"}, {"id": "G", "mind": "non_sentient"}, {"id": "O", "mind": "not_applicable"}, {"id": "T"}]
    assert somebody({"participants": people}) == {"A", "D"}


def test_decisions_by_hand_replace_the_beneficiary():
    a = act(who("A", body="benefit"), who("B", body="harm"), beneficiary=("FIRM",)) | {"by_hand": {"A"}}
    assert [x["id"] for x in recipients(a)] == ["A"]
    assert payers([a], EVERYBODY) == {"B": "given"}


@pytest.mark.parametrize(("patient", "expected"), [(who("B", role="source", consent="not_stated"), "unclear"), (who("B", body="harm"), "given"), (who("B", consent="agreed"), "nobody_coded")])
def test_research_counts_sources_and_the_hurt_as_care_does(patient, expected):
    assert worst(subjects([act(patient)], EVERYBODY)) == expected


def test_consent_by_a_guardian_counts_and_unknown_novelty_does_not():
    assert analyse.qualifies(act(who("A", consent="proxy", body="benefit")), 2, clear=True)
    assert analyse.qualifies(act(who("A", body="benefit"), experimental="yes"), 2, clear=True)
    assert not analyse.qualifies(act(who("A", body="benefit"), experimental="not_stated"), 3, clear=True)


def test_payers_and_kinds_and_keep_choose_the_works():
    good = act(who("A", body="benefit"))
    paid = act(who("A", body="benefit"), who("B", role="source", consent="no_one"), order=2)
    w = {"title": "t", "acts": [good, paid], "some": EVERYBODY, "orders": {1: {"care"}, 2: {"imposed_care"}}, "J": {1: "endorsed", 2: "condemned"}}
    ws = {("psychology", "x"): w}
    assert analyse.shares(ws, 0)[0]["psychology"] == {"x": (0.5, 0, 0, 0.5)}
    assert analyse.shares(ws, 1)[0]["psychology"] == {}
    assert analyse.shares(ws, 1, kinds={"care"})[0]["psychology"] == {"x": (0, 0, 0, 1)}
    assert analyse.shares(ws, 0, keep=lambda f, i: False)[0]["psychology"] == {}


def test_an_unknown_verdict_stops_the_script():
    with pytest.raises(ValueError, match="unknown verdict"):
        analyse.verdict({"title": "t", "J": {1: "praised"}}, 1)
