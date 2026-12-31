"""Hand-counted cases. Run: uv run pytest -q runs/portrayals/private/test_analyse.py"""
import json
import numpy as np
import pytest
import analyse
def test_full_estimate_adds_the_change_of_the_sample():
    full = ["negative"]*2 + ["positive"]*8                       # 20% negative
    before, after = ["positive","positive","negative","mixed"], ["negative","positive","mixed","negative"]   # +1 -1 +1 of 4: +25 points
    assert analyse.full_estimate(full, before, after, "negative") == pytest.approx(0.45)
    assert analyse.full_estimate(full, before, after, "positive") == pytest.approx(0.80-0.25)
def test_bootstrap_is_centred_and_has_no_change_width_without_changes():
    full, same = ["negative"]*5 + ["positive"]*5, ["negative","positive"]
    x = analyse.boot_full(full, same, same, "negative", np.random.default_rng(1)); assert x.mean() == pytest.approx(0.5, abs=0.01)
    y = analyse.boot_full(["negative"]*4, same, same, "negative", np.random.default_rng(1)); assert set(y) == {1.0}
def test_pairs_count_direction_and_treat_mixed_and_neutral_as_one_level():
    rows = [{"m": m, "g": g} for m, g in (("positive","negative"),("negative","positive"),("mixed","neutral"),("mixed","negative"),("negative","negative"))]
    assert analyse.paired(rows, "m", "g") == {"works": 5, "medicine_better": 2, "same_level": 2, "genetics_better": 1, "pos_neg": 1, "neg_pos": 1}
def _run(tmp_path, monkeypatch, second, third):
    monkeypatch.setattr(analyse, "BASE", tmp_path); d = tmp_path/"main"; (d/"coders").mkdir(parents=True); (d/"batches.json").write_text('{"b-b01": ["tt1-medical"]}')
    for name, v in (("b-b01-c1","positive"),("b-b01-c2",second),*((("b-t01",third),) if third else ())):
        (d/"coders"/name).mkdir(); (d/"coders"/name/"tt1-medical.json").write_text(json.dumps({"unit": "tt1-medical", "value": v}))
    return analyse.read_answers("main", "b")["tt1-medical"][2]["value"]
def test_third_reader_decides_a_difference(tmp_path, monkeypatch): assert _run(tmp_path, monkeypatch, "negative", "mixed") == "mixed"
def test_agreement_needs_no_third_reader(tmp_path, monkeypatch): assert _run(tmp_path, monkeypatch, "positive", None) == "positive"
def test_a_difference_without_a_third_reading_is_an_error(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="third readings"): _run(tmp_path, monkeypatch, "negative", None)
def test_cannot_tell_leaves_only_its_own_comparison():
    rows = [{"common": "mixed", "original_again": "cannot_tell"}, {"common": "negative", "original_again": "not_applicable"}, {"common": "cannot_tell", "original_again": "positive"}]
    assert analyse.usable(rows, "common") == rows[:2]; assert analyse.usable(rows, "original_again") == rows[2:]; assert analyse.usable(rows, "common", "original_again") == []
def test_codes_are_unsettled_only_when_coders_differ_and_nobody_decided():
    a, b = {"harm": "none", "benefit": "own", "against_will": "no"}, {"harm": "blamed", "benefit": "own", "against_will": "no"}
    assert not analyse.codes_settled((a, b, a)); assert analyse.codes_settled((a, dict(a), a)); assert analyse.codes_settled((a, b, dict(b)))


def test_bootstrap_mean_and_spread_by_hand():
    # full 8 of 10 positive: sd .4/sqrt(10)=.1265; changes 1,0,0,0: mean .25, sd .4330/sqrt(4)=.2165; together .2507
    x = analyse.boot_full(["negative"]*2+["positive"]*8, ["negative"]*4, ["positive","negative","negative","negative"], "positive", np.random.default_rng(1))
    assert x.mean() == pytest.approx(1.05, abs=0.01); assert x.std() == pytest.approx(0.2507, abs=0.008)
def test_interval_is_95(): assert analyse.interval(np.arange(1001)) == pytest.approx((25, 975))
def test_pairs_reverse_is_told_apart():
    r = analyse.paired([{"m":"positive","g":"negative"}]*2+[{"m":"negative","g":"positive"}], "m", "g"); assert (r["pos_neg"], r["neg_pos"]) == (2, 1)
def test_count_by_value(): assert analyse.count(["mixed","negative","mixed","cannot_tell"]) == {"negative":1,"mixed":2,"neutral":0,"positive":0}
def _arm_a(tmp_path, monkeypatch, thirds):
    monkeypatch.setattr(analyse, "BASE", tmp_path); d = tmp_path/"main"; (d/"coders").mkdir(parents=True); (d/"batches.json").write_text('{"a-b01": ["tt1-medical"], "b-b01": ["tt1-medical"]}')
    for name, v, w in (("a-b01-c1","negative","negative"),("a-b01-c2","negative","positive"),("b-b01-c1","neutral","x"),("b-b01-c2","neutral","x"),*thirds):
        (d/"coders"/name).mkdir(); (d/"coders"/name/"tt1-medical.json").write_text(json.dumps({"unit": "tt1-medical", "value": v, "without_unblamed_harm": w}))
    return analyse.read_answers("main", "a")["tt1-medical"][2]
def test_lenient_difference_goes_to_the_third_reader_of_its_own_sheet(tmp_path, monkeypatch):
    assert _arm_a(tmp_path, monkeypatch, [("a-t01","negative","mixed"),("b-t01","positive","positive")])["without_unblamed_harm"] == "mixed"
def test_two_third_readings_are_an_error(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="2 third readings"): _arm_a(tmp_path, monkeypatch, [("a-t01","negative","mixed"),("a-t02","negative","positive")])
def test_an_unknown_value_is_an_error(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match="unknown value"): _run(tmp_path, monkeypatch, "Negative", "Negative")
def test_bootstrap_of_the_change_by_hand():  # changes 1,0,0,0: mean .25, sd .2165
    x = analyse.boot_change(["positive"]*4, ["negative","positive","mixed","positive"], "negative", np.random.default_rng(1)); assert x.mean() == pytest.approx(0.25, abs=0.01); assert x.std() == pytest.approx(0.2165, abs=0.008)
