"""Run: PYTHONPATH=runs/research_views/private/main uv run pytest runs/research_views/private/main/test_compare_main.py -p no:cacheprovider"""
import compare_main as c
import pytest


def entry(kind, target, work, also=()):
    return {"kind": kind, "target": target, "also": list(also), "work": work}


def test_voiced_and_backed_are_told_apart():
    a = {"main_objection": "means", "main_approval": "none", "harmless_finding": {"answer": "silent"},
         "entries": [entry("objection", "finding_out", "rejects"), entry("objection", "means", "backs", ["holding"]), entry("approval", "finding_out", "leaves_open")]}
    got = c.get_answers(a)
    assert (got["finding_out_objection_voiced"], got["finding_out_objection_backed"]) == ("yes", "no")
    assert (got["holding_objection_voiced"], got["holding_objection_backed"]) == ("yes", "yes")
    assert got["finding_out_approval_backed"] == "no"


@pytest.mark.parametrize(("one", "two", "third", "expected"), [("a", "a", "b", "a"), ("a", "b", "b", "b"), ("a", "b", "c", "unsettled"), ("a", "b", None, "disputed")])
def test_settling(one, two, third, expected):
    assert c.settle(one, two, third) == expected


# frame: cell x 30 works, cell y 10, one certain. x: 1 of 2 hit = 15 works; y: 0 of 1; certain hit = 1; 16 of 41
WORKS = [("a", "x", 30), ("b", "x", 30), ("d", "y", 10), ("e", "z", None)]


def test_share_is_weighted_by_cell_and_certain_works_count_once():
    assert c.calc_share(WORKS, {"a", "e"}) == pytest.approx(16 / 41)


def test_interval_with_no_drawn_hit_uses_the_exact_limit():
    # 0 of 3: upper 1 - 0.025 ** (1/3) = 0.70760 (R: binom.test(0, 3)$conf.int)
    low, high = c.calc_interval(WORKS, {"e"})
    assert low == pytest.approx(1 / 41)
    assert high == pytest.approx((0.70760 * 40 + 1) / 41, abs=1e-4)


def test_bootstrap_interval_spans_what_the_cells_allow():
    assert c.calc_interval(WORKS, {"a"}, n_boot=400) == pytest.approx((0, 30 / 41))


def test_kappa_against_a_hand_count():
    # same 3 of 4; chance (2*3 + 2*1)/16 = 0.5; kappa 0.5
    assert c.calc_kappa(["y", "y", "n", "n"], ["y", "y", "y", "n"]) == "0.50"


def test_the_third_agreeing_with_the_first_settles_it():
    assert c.settle("a", "b", "a") == "a"


def test_an_approval_is_not_counted_as_an_objection_and_the_main_answers_keep_their_place():
    a = {"main_objection": "none", "main_approval": "finding_out", "harmless_finding": {"answer": "silent"}, "entries": [entry("approval", "finding_out", "backs")]}
    got = c.get_answers(a)
    assert (got["finding_out_objection_voiced"], got["finding_out_objection_backed"], got["finding_out_approval_backed"]) == ("no", "no", "yes")
    assert (got["main_objection"], got["main_approval"]) == ("none", "finding_out")


def settled(voiced, backed, main):
    return {"main_objection": main, "finding_out_objection_voiced": voiced, "finding_out_objection_backed": backed, "holding_objection_voiced": "no", "holding_objection_backed": "disputed"}


@pytest.mark.parametrize(("voiced", "backed", "main", "only", "group"), [
    ("yes", "no", "means", "yes", "how_or_use"), ("yes", "yes", "finding_out", "no", "knowledge"), ("no", "no", "none", "no", "none"), ("no", "no", "hiding", "no", "other"), ("no", "no", "unsettled", "no", "unsettled")])
def test_derived_answers(voiced, backed, main, only, group):
    got = c.derive(settled(voiced, backed, main))
    assert (got["finding_out_objection_only_voiced"], got["main_objection_group"], got["holding_objection_only_voiced"]) == (only, group, "disputed")


# scipy.stats.binomtest(k, 95).proportion_ci(method="exact"): 1 -> 0.000266, 0.057257; 95 -> 0.961914, 1
DRAWN = [(str(n), "x", 95) for n in range(95)]


@pytest.mark.parametrize(("k", "low", "high"), [(0, 0, 0.038086), (1, 0.000266, 0.057257), (95, 0.961914, 1)])
def test_exact_interval(k, low, high):
    assert c.calc_exact(DRAWN, {str(n) for n in range(k)}) == pytest.approx((low, high), abs=2e-6)


def test_when_every_work_has_the_answer_the_interval_has_a_width():
    assert c.calc_interval(DRAWN, {str(n) for n in range(95)}) == pytest.approx((0.961914, 1), abs=2e-6)


def test_bootstrap_limits_against_the_binomial():
    # one cell of 100 with 30: scipy.stats.binom.ppf([.025, .975], 100, .3) = 21, 39
    works = [(str(n), "x", 100) for n in range(100)]
    assert c.calc_interval(works, {str(n) for n in range(30)}) == pytest.approx((0.21, 0.39), abs=0.011)


def test_an_answer_nobody_gave_has_its_row():
    works = {i: {"field": "genetic", "portrayal": "negative", "part": "drawn", "cell_frame": "95"} for i, _, _ in DRAWN}
    answers = {i: {q: ("silent" if q == "harmless_finding" else "none" if q in c.MAIN else "no") for q in c.QUESTIONS} for i in works}
    rows = {(r[0], r[1], r[2]): r[3:] for r in c.make_shares(works, answers, groups=("all",))}
    assert rows["all", "finding_out_objection_backed", "yes"] == (0, 95, "0.0", "0.0", "3.8", "0.0", "3.8")
    assert rows["all", "main_objection", "holding"][0] == 0


def test_an_unknown_answer_stops_it():
    works = {"a": {"field": "genetic", "portrayal": "negative", "part": "drawn", "cell_frame": "1"}}
    answers = {"a": {q: "maybe" for q in c.QUESTIONS}}
    with pytest.raises(ValueError, match="maybe"):
        c.make_shares(works, answers, groups=("all",))


def test_the_neutral_medical_work_shares_a_cell_with_the_neutral_genetic_ones():
    assert c.get_cell({"field": "medical", "portrayal": "neutral"}) == ("genetic", "neutral")
