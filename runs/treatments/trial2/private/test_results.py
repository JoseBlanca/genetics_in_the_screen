"""Run: uv run pytest runs/treatments/trial2/private/test_results.py"""
import runpy
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "round"))
from test_round import t  # noqa: E402

R = SimpleNamespace(**runpy.run_path(str(HERE / "results.py")))


def test_a_treatment_left_alone_counts_once_and_portrayals_are_matched_by_id():
    facts = {"a": ([t(), t("T2", [2])], [t(pay_crime="taken", harm="yes")])}
    views = {"a": ([{"id": "T1", "value": "positive", "without_cost_to_others": "positive"}, {"id": "T2", "value": "mixed", "without_cost_to_others": "mixed"}],
                   [{"id": "T2", "value": "mixed", "without_cost_to_others": "positive"}, {"id": "T1", "value": "neutral", "without_cost_to_others": "positive"}])}
    got = R.summarise_agreement(["a"], facts, views)
    assert [got[k] for k in ("listed by both", "harm", "benefit", "others pay", "portrayal", "without cost to others")] == [(1, 2), (0, 1), (1, 1), (0, 1), (1, 2), (1, 2)]


def test_a_treatment_counts_for_the_field_by_its_acts_and_a_missed_one_by_its_care():
    assert R.classify(t(), "psychiatry", [1]) == "listed"
    assert R.classify(t(orders=[2], care=["psychiatric"]), "psychiatry", [1]) == "new"
    assert R.classify(t(orders=[2]), "psychiatry", [1]) == "outside"


def test_only_a_given_helping_harmless_treatment_nobody_pays_for_is_comparable():
    assert R.find_obstacles(t()) == []
    assert R.find_obstacles(t(given="refused", benefit="no", harm="yes", pay_test="unclear")) == ["given: refused", "benefit: no", "harm", "others pay: unclear"]
    assert R.find_obstacles(t(given="not_told", benefit="not_told")) == ["given: not_told", "benefit: not_told"]


def test_a_portrayal_on_which_the_coders_differ_is_not_settled():
    one = [{"id": "T1", "value": "positive", "without_cost_to_others": "neutral"}]
    two = [{"id": "T1", "value": "mixed", "without_cost_to_others": "neutral"}]
    [got] = R.add_views([{"id": "T1"}], (one, two))
    assert got == {"id": "T1", "value": "not_settled", "without_cost_to_others": "neutral"}
    [other] = R.add_views([{"id": "T1"}], (one, [{"id": "T1", "value": "positive", "without_cost_to_others": "mixed"}]))
    assert other == {"id": "T1", "value": "positive", "without_cost_to_others": "not_settled"}


def test_the_third_readers_changes_name_the_slot_and_how_many_coders_back_it():
    final = [t(harm="yes"), t("T2", [2], remedy="pills")]
    got = R.compare_first([t()], final, ([t(harm="yes")], [t()]))
    assert got == ["added 'pills'", "T1 harm: not_shown -> yes (given by 1 of the 2 coders)"]
