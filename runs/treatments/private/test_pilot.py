"""Run: uv run pytest runs/treatments/private/test_pilot.py"""
import runpy
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
R = SimpleNamespace(**runpy.run_path(str(HERE / "results.py")))
C = SimpleNamespace(**runpy.run_path(str(HERE.parent / "check.py")))


def t(i, orders, who, **more):
    return {"id": i, "orders": orders, "recipients": who} | more


def test_the_same_act_on_two_recipients_is_paired_by_recipient():
    got, alone = R.pair([t("T1", [1], ["A"]), t("T2", [1], ["B"])], [t("T1", [1], ["B"]), t("T2", [1], ["A"])])
    assert {(a["id"], b["id"]) for a, b in got} == {("T1", "T2"), ("T2", "T1")}
    assert alone == []


def test_no_shared_act_is_no_pair():
    got, alone = R.pair([t("T1", [1], ["A"])], [t("T1", [2], ["A"])])
    assert got == []
    assert len(alone) == 2


def test_treatments_without_acts_are_paired_by_recipient():
    got, alone = R.pair([t("T1", [], ["A"])], [t("T1", [], ["A"])])
    assert len(got) == 1
    assert alone == []
    assert R.pair([t("T1", [], ["A"])], [t("T1", [], ["B"])])[0] == []


def test_a_recipient_in_the_coders_own_words_is_paired_only_by_hand():
    one, two = [t("T3", [], ["other: people of the village"])], [t("T4", [], ["other: the people of the village"])]
    assert R.pair(one, two)[0] == []
    got, alone = R.pair(one, two, [("T3", "T4")])
    assert [(a["id"], b["id"]) for a, b in got] == [("T3", "T4")]
    assert alone == []


def test_the_bar_is_reached_at_80_in_100():
    assert R.failed({"four of five": (4, 5), "three of five": (3, 5)}) == ["three of five"]


def test_criteria_count_a_pair_once_and_each_treatment_left_alone_once():
    a, b = {"benefit": "yes", "harm": "no", "others_pay": "nobody"}, {"benefit": "yes", "harm": "yes", "others_pay": "nobody"}
    got = R.criteria([(a, a), (a, b)], 1, [({"value": "mixed"}, {"value": "negative"})])
    assert got == {"paired": (2, 3), "benefit": (2, 2), "harm": (1, 2), "others_pay": (2, 2), "portrayal": (0, 1)}


def test_a_hidden_benefit_needs_both_coders_and_nothing_coded():
    assert R.is_hidden("none_coded", ["helps", "both"])
    assert not R.is_hidden("none_coded", ["helps", "none"])
    assert not R.is_hidden("harms", ["helps", "helps"])


def test_values_not_told_and_unclear():
    assert R.work_outcome([{"benefit": "not_told", "harm": "not_told"}]) == "none"
    assert R.work_outcome([{"benefit": "no", "harm": "yes"}]) == "harms"
    assert R.work_payer([{"others_pay": "unclear"}, {"others_pay": "taken"}]) == "taken"
    assert R.work_payer([{"others_pay": "nobody"}]) == "nobody"


def test_work_values():
    assert R.work_outcome([{"benefit": "yes", "harm": "no"}, {"benefit": "no", "harm": "yes"}]) == "both"
    assert R.work_payer([{"others_pay": "given"}, {"others_pay": "taken"}]) == "taken"


def full(**change):
    return {"id": "T1", "remedy": "x", "recipients": ["A"], "orders": [1], "given": "yes", "benefit": "yes", "harm": "no", "lasts": "yes", "stance": "agreed", "familiar": "new", "others_pay": "nobody", "weight": "main",
            "evidence": {"benefit": "a", "harm": "b", "others_pay": "c"}} | change


def test_check_facts():
    packet = {"participants": [{"id": "A"}], "acts": [{"order": 1}, {"order": 2}], "treatment_acts": [1, 2]}
    d = {"imdb_id": "tt1", "treatments": [full()], "left_out": [2], "doubts": []}
    assert C.find_facts_problems(d, packet) == []
    assert C.find_facts_problems(d | {"left_out": []}, packet)
    for change in ({"recipients": ["Z"]}, {"harm": "maybe"}, {"lasts": "not_applicable"}, {"weight": "minor"}, {"orders": [1, 9]}):
        assert C.find_facts_problems(d | {"treatments": [full(**change)]}, packet), change


def test_check_view():
    good = {"id": "T1", "value": "mixed", "without_cost_to_others": "positive", "reason": "r"}
    assert C.find_view_problems({"imdb_id": "tt1", "treatments": [good], "doubts": []}, [{"id": "T1"}]) == []
    assert C.find_view_problems({"imdb_id": "tt1", "treatments": [good | {"value": "cannot_tell"}], "doubts": []}, [{"id": "T1"}]) == ["T1"]
    assert C.find_view_problems({"imdb_id": "tt1", "treatments": [], "doubts": []}, [{"id": "T1"}])
