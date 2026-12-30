"""Run: uv run pytest runs/treatments/main/private/test_analyse.py. Every expected value is counted by hand."""
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "round")]
import analyse as N  # noqa: E402
from test_round import t  # noqa: E402


def s(i="T1", value="positive", **more):
    return t(i, **more) | {"value": value, "value_1": value, "value_2": value, "signs": ("silent", "silent"), "own": (t(i, **more), t(i, **more))}


def work(*ts, acts=(1,), series=False):
    return {"title": "x", "acts": list(acts), "series": series, "treatments": list(ts)}


@pytest.mark.parametrize(("change", "want"), [({}, [True, True, True]), ({"given": "refused"}, [False] * 3), ({"given": "not_told"}, [False] * 3), ({"benefit": "not_told"}, [False] * 3),
                                              ({"harm": "yes", "harm_from": "remedy"}, [True, False, False]), ({"pay_supply": "given"}, [True, True, False]), ({"pay_test": "unclear"}, [True, True, False]), ({"pay_crime": "taken"}, [True, True, False])])
def test_each_circumstance_is_added_in_turn(change, want):
    assert [N.qualifies(t(**change), k) for k in range(3)] == want


def test_the_options_change_only_their_own_condition():
    assert N.qualifies(t(harm="yes", harm_from="carer"), carer=False)
    assert not N.qualifies(t(harm="yes", harm_from="both"), carer=False)
    assert N.qualifies(t(pay_crime="taken"), crimes=False)
    assert not N.qualifies(t(pay_crime="taken", pay_test="given"), crimes=False)
    assert N.qualifies(t(pay_supply="taken", pay_note=["mindless_only"]), mindless=False)
    assert not N.qualifies(t(pay_supply="taken", pay_note=["mindless_only"]))


def test_a_death_asked_for_qualifies_and_can_be_left_out():
    works = {("medicine", "a"): work(s(died="yes", death_meant="asked"))}
    assert N.select(works)[0] == {("medicine", "a"): 1.0}
    assert N.select(works, **N.VIEWS["without requested deaths"])[0] == {}


@pytest.mark.parametrize(("how", "want"), [("share", 0.5), ("worst", 0.0), ("score", 0.75)])
def test_one_value_per_work(how, want):
    assert N.value_of([s(), s("T2", "mixed"), s("T3", "cannot_tell")], how) == want


def test_a_work_nobody_could_judge_is_counted_and_not_valued():
    got, _, silent = N.select({("genetics", "a"): work(s(value="cannot_tell")), ("genetics", "b"): work(s(value="negative"))})
    assert got == {("genetics", "b"): 0.0}
    assert silent["genetics"] == 1


def test_only_treatments_of_the_field_count_unless_asked():
    works = {("genetics", "a"): work(s(), s("T2", "negative", orders=[2], care=["genetic"]), s("T3", "negative", orders=[3], care=["other"]))}
    assert [N.select(works, pool=p)[0]["genetics", "a"] for p in ("listed", "care", "all")] == [1.0, 0.5, 1 / 3]


def test_works_with_a_harmful_treatment_of_the_field_leave_the_second_side_only():
    bad = s("T2", "negative", harm="yes", harm_from="remedy")
    works = {("medicine", "a"): work(s(), bad), ("medicine", "b"): work(s(), bad | {"orders": [2]})}
    assert N.select(works)[0] == {("medicine", "a"): 1.0, ("medicine", "b"): 1.0}
    assert N.select(works, harmless_work=True)[0] == {("medicine", "b"): 1.0}


@pytest.mark.parametrize(("view", "change"), [("films and episodes only", None), ("main treatment only", {"weight": "minor"}), ("without punishment, discipline, abuse or control", {"other_end": ["control"]}),
                                              ("without unmentioned donors", {"pay_note": ["implied_donor"]}), ("patient or guardian agreed", {"stance": "not_stated"}), ("shown unharmed, for both coders", {"signs": ("unharmed", "silent")}),
                                              ("both facts coders find it comparable", {"own": (t(), "not_listed")})])
def test_each_view_leaves_out_its_own_case_and_nothing_else(view, change):
    fine = s() | {"signs": ("unharmed", "unharmed")}
    works = {("medicine", "a"): work(fine), ("medicine", "b"): work(fine | (change or {}), series=change is None)}
    assert set(N.select(works, **N.VIEWS[view])[0]) == {("medicine", "a")}
    assert len(N.select(works)[0]) == 2


def test_the_work_of_two_fields_is_drawn_once_and_every_field_keeps_its_size():
    keys = [("medicine", "a"), ("medicine", "b"), ("psychology", "c"), ("psychology", "x"), ("psychiatry", "x"), ("psychiatry", "d"), ("psychiatry", "e")]
    w = N.draw_weights(keys, draws=200, seed=1)
    assert set(w) == {"a", "b", "c", "d", "e", "x"}
    assert (w["a"] + w["b"] == 2).all()
    assert (w["d"] + w["e"] == 2).all()
    assert (w["x"] == 1).all()
    assert len(set(w["a"])) > 1


def test_a_draw_without_works_is_no_number_and_a_mean_is_weighted():
    got = {("medicine", "a"): 1.0, ("medicine", "b"): 0.0}
    m = N.draw_means(got, "medicine", {"a": np.array([2, 0, 1]), "b": np.array([1, 0, 1])})
    assert m[0] == pytest.approx(2 / 3)
    assert np.isnan(m[1])
    assert m[2] == 0.5


def test_the_resampling_interval_of_a_mean_against_the_normal_one():
    """100 works, half of them 1: standard error 0.05, so 0.402 to 0.598."""
    got = {("medicine", f"w{n:03d}"): float(n < 50) for n in range(100)}
    lo, hi = N.limits(N.draw_means(got, "medicine", N.draw_weights(got)))
    assert (lo, hi) == (pytest.approx(0.402, abs=0.015), pytest.approx(0.598, abs=0.015))


def test_newcombe_against_the_published_example():
    """Newcombe 1998, 56 of 70 against 48 of 80, method 10: 0.0524 to 0.3339."""
    assert N.newcombe(56 / 70, 70, 48 / 80, 80) == (pytest.approx(0.0524, abs=5e-4), pytest.approx(0.3339, abs=5e-4))


def test_the_change_of_a_gap():
    w = {i: np.ones(3) for i in "abcd"}
    before = {("genetics", "a"): 0.0, ("genetics", "b"): 1.0, ("medicine", "c"): 1.0, ("medicine", "d"): 1.0}
    after = {k: v for k, v in before.items() if k[1] != "a"}
    assert N.describe_change("x", "A", before, after, w) == [("x", "A", "genetics - medicine", "50", "50", "50")]


def test_coders_are_matched_to_the_settled_treatments_by_acts():
    settled = [t("T1", [1]), t("T2", [2])]
    facts = ([t("T1", [2], no_harm_sign="unharmed"), t("T2", [1])], [t("T1", [1])])
    views = ([{"id": "T2", "value": "mixed"}, {"id": "T1", "value": "positive"}], [{"id": "T1", "value": "neutral"}, {"id": "T2", "value": "mixed"}])
    one, two = N.add_coders(settled, facts, views)
    assert (one["signs"], [x["id"] for x in one["own"]], one["value_1"], one["value_2"]) == (("silent", "silent"), ["T2", "T1"], "positive", "neutral")
    assert (two["signs"], two["own"][0]["id"], two["own"][1]) == (("unharmed", "not_listed"), "T1", "not_listed")


def test_agreement_is_counted_for_the_whole_work_and_for_the_field():
    """T1 is of the field and differs in harm; T2, of one coder only, is not."""
    a, b = t(harm="yes", harm_from="remedy", no_harm_sign="not_applicable"), t(pay_crime="taken")
    w = work(s()) | {"facts": ([a, t("T2", [2])], [b]), "views": ([{"id": "T1", "value": "mixed"}], [{"id": "T1", "value": "mixed"}])}
    got = {(f, g, m): (k, n, bar) for f, g, m, k, n, _, _, bar in N.describe_agreement({("genetics", "a"): w})}
    assert got["genetics", "all of the work", "listed by both"] == (1, 2, "below the bar")
    assert got["genetics", "of the field", "listed by both"] == (1, 1, "")
    assert got["genetics", "of the field", "harm"] == (0, 1, "below the bar")
    assert got["genetics", "of the field", "others pay"] == (0, 1, "below the bar")
    assert got["genetics", "of the field", "portrayal"] == (1, 1, "")
    assert got["medicine", "of the field", "benefit"] == (0, 0, "below the bar")


@pytest.mark.parametrize(("same", "bar"), [(4, ""), (3, "below the bar")])
def test_the_bar_is_eighty_per_cent(same, bar):
    one = [t(f"T{n}", [n]) for n in range(1, 6)]
    two = [t(f"T{n}", [n], benefit="yes" if n <= same else "no") for n in range(1, 6)]
    rows = N.describe_agreement({("genetics", "a"): work(acts=range(1, 6)) | {"facts": (one, two), "views": ([], [])}})
    assert next(r for r in rows if r[:3] == ("genetics", "of the field", "benefit"))[3:] == (same, 5, str(20 * same), "criterion", bar)


def test_silence_is_a_share_of_the_two_answers_and_harm_is_not_in_it():
    ts = [s(), s("T2") | {"signs": ("silent", "unharmed"), "no_harm_sign": "not_settled"}, s("T3", harm="yes", harm_from="remedy"), s("T4", given="refused") | {"signs": ("silent", "not_listed"), "no_harm_sign": "unharmed"}]
    rows = {r[1:3]: r[3:] for r in N.describe_silence({("genetics", "a"): work(*ts)}) if r[0] == "genetics"}
    assert rows["all, no harm shown", "settled"] == (3, 1, 1, 1, 0, 0, "50")
    assert rows["given, no harm shown", "coder 2"] == (2, 1, 1, 0, 0, 0, "50")
    assert rows["comparable", "settled"] == (2, 0, 1, 1, 0, 0, "100")


def test_counts_by_treatment_and_by_work():
    works = {("genetics", "a"): work(s(), s("T2", died="yes", death_meant="asked"), s("T3", orders=[9], care=["genetic"])), ("genetics", "b"): work(s(orders=[2])), ("genetics", "c"): work(), ("genetics", "d"): work(acts=())}
    got = {name: (a, b) for f, name, a, b in N.describe_counts(works) if f == "genetics"}
    assert got["of the field"] == (2, 1)
    assert got["death asked for, comparable"] == (1, 1)
    assert got["works"] == ("-", 4)
    assert got["works with no treatment at all"] == ("-", 2)
    assert got["works with treatments, whose listed acts were left out of them"] == ("-", 1)
    assert got["works without any act on the earlier list"] == ("-", 1)
    assert got["of the field by its care, missing from the earlier list"][0] >= 1


# Each view of the plan through `select`: two treatments of one work, and the value of the work in the main view and in this one.
ODD = {
    "worst treatment": (s("T2", "negative"), 0.5, 0.0),
    "mean score": (s("T2", "neutral"), 0.5, 0.75),
    "harm by the remedy only": (s("T2", "negative", harm="yes", harm_from="carer"), 1.0, 0.5),
    "crimes left out of what others pay": (s("T2", "negative", pay_crime="taken"), 1.0, 0.5),
    "bodies without a mind left out": (s("T2", "negative", pay_supply="taken", pay_note=["mindless_only"]), 1.0, 0.5),
    "with treatments of the field missing from the earlier list": (s("T2", "negative", orders=[2], care=["medical"]), 1.0, 0.5),
    "all treatments of the work": (s("T2", "negative", orders=[2], care=["other"]), 1.0, 0.5),
    "portrayal by coder 1": (s("T2") | {"value_1": "mixed"}, 1.0, 0.5),
    "portrayal by coder 2": (s("T2") | {"value_2": "mixed"}, 1.0, 0.5),
    "facts and portrayal by the first coders": (s("T2") | {"own": (t(benefit="no"), t()), "value_1": "mixed", "value": "negative"}, 0.5, 1.0),
    "facts and portrayal by the second coders": (s("T2") | {"own": ("not_listed", t()), "value_2": "mixed"}, 1.0, 0.5),
    "without requested deaths": (s("T2", "negative", died="yes", death_meant="asked"), 0.5, 1.0),
    "patient or guardian agreed": (s("T2", "negative", stance="against_will"), 0.5, 1.0),
}


@pytest.mark.parametrize("name", ODD)
def test_every_other_view_does_what_its_name_says(name):
    odd, main, here = ODD[name]
    works = {("medicine", "a"): work(s(), odd)}
    assert N.select(works)[0]["medicine", "a"] == main
    assert N.select(works, **N.VIEWS[name])[0]["medicine", "a"] == here


def test_no_view_is_left_without_a_test():
    assert set(N.VIEWS) - set(ODD) == {"main", "films and episodes only", "main treatment only", "shown unharmed, for both coders", "without punishment, discipline, abuse or control", "without unmentioned donors", "both facts coders find it comparable"}


def test_a_guardian_agreeing_is_enough_and_an_unasked_death_stays():
    works = {("medicine", "a"): work(s(stance="guardian_agreed")), ("medicine", "b"): work(s(died="yes", death_meant="not_asked"))}
    assert ("medicine", "a") in N.select(works, **N.VIEWS["patient or guardian agreed"])[0]
    assert ("medicine", "b") in N.select(works, **N.VIEWS["without requested deaths"])[0]


@pytest.mark.parametrize(("step", "want"), [(0, 1 / 3), (1, 0.5), (2, 1.0)])
def test_select_adds_the_circumstances_step_by_step(step, want):
    works = {("medicine", "a"): work(s(), s("T2", "negative", pay_test="given"), s("T3", "negative", harm="yes", harm_from="remedy"))}
    assert N.select(works, step=step)[0]["medicine", "a"] == pytest.approx(want)


def test_both_coders_are_asked_at_the_step_of_the_row():
    paid = t(pay_test="given")
    works = {("medicine", "a"): work(s() | {"own": (paid, paid)})}
    assert [len(N.select(works, step=k, both=True)[0]) for k in range(3)] == [1, 1, 0]


def test_harm_by_the_carer_does_not_take_a_work_out_of_the_second_side_when_only_the_remedy_counts():
    works = {("medicine", "a"): work(s(), s("T2", "negative", harm="yes", harm_from="carer"))}
    assert N.select(works, harmless_work=True)[0] == {}
    assert N.select(works, harmless_work=True, carer=False)[0] == {("medicine", "a"): 0.5}


def test_limits_leave_out_the_draws_without_works():
    assert N.limits(np.array([np.nan, 0.5, 0.5])) == (0.5, 0.5)


def test_the_rounding_has_no_minus_zero():
    assert [N.pct(x) for x in (-0.001, 0.254, float("nan"))] == ["0", "25", "-"]


def test_the_two_tables_of_a_view():
    works = {("genetics", "a"): work(s(), s("T2", "negative")), ("genetics", "b"): work(s(value="negative")), ("medicine", "c"): work(s())}
    got, used, silent = N.select(works)
    w = N.draw_weights(works, draws=50, seed=1)
    level = N.describe_levels("main", "x", "A", got, used, silent, w)[3]
    assert level[3:13] == ("genetics", 2, 0, 3, 1, 0, 0, 2, 0, "25")
    [d] = N.describe_differences("main", "x", "A", got, w)
    assert d[3:7] == ("genetics - medicine", 2, 1, "-75")
    # Genetics is 0.25 when both works are drawn, else 0.5 or 0; medicine always 1. Newcombe with Wilson 0.25 of 2 (0.0267 to 0.8022) and 1 of 1 (0.2065 to 1).
    assert d[7:] == ("-100", "-50", "-97", "22")
    assert level[13:] == ("0", "50", "3", "80")
    other = {("genetics", "a"): work(s() | {"value_1": "mixed"})}
    got, used, silent = N.select(other, key="value_1")
    assert N.describe_levels("x", "x", "A", got, used, silent, N.draw_weights(other, draws=5), "value_1")[3][7:13] == (0, 1, 0, 0, 0, "0")
    assert N.describe_levels("x", "x", "A", {}, {}, {"genetics": 3} | dict.fromkeys(N.FIELDS[:3], 0), w)[3][5] == 3


def test_the_later_table_counts_the_answer_it_names(monkeypatch):
    import after
    paid = s(pay_test="taken", value="mixed") | {"without_cost_to_others": "positive"}
    tables = {}
    monkeypatch.setattr(N, "read_run", lambda: {("genetics", "a"): work(paid), ("medicine", "b"): work(s() | {"without_cost_to_others": "positive"})})
    monkeypatch.setattr(N, "write", lambda name, header, rows: tables.update({name: [dict(zip(header, r, strict=True)) for r in rows]}))
    monkeypatch.setattr(after, "compare_verdicts", lambda _works: None)
    after.main()
    got = {r["judged"]: r for r in tables["after_payers.csv"] if (r["field"], r["others_pay"]) == ("genetics", "taken")}
    assert (got["value"]["positive"], got["value"]["mixed"], got["value"]["value"]) == (0, 1, "0")
    assert (got["without_cost_to_others"]["positive"], got["without_cost_to_others"]["mixed"], got["without_cost_to_others"]["value"]) == (1, 0, "100")
