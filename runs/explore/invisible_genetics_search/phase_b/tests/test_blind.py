"""The scoring of the blind validation, on invented answers."""

import json

import pytest

import blind


def test_verdicts_separate_the_three_outcomes() -> None:
    assert blind.rate({"yeast": ("real", "step")}, "yeast") == blind.CONFIRMED
    assert blind.rate({"yeast": ("figure", "step")}, "yeast") == blind.FALSE
    assert blind.rate({"yeast": ("unclear", "step")}, "yeast") == blind.INSUFFICIENT
    assert blind.rate({"insulin": ("real", "step")}, "yeast") == blind.FALSE


def test_two_of_three_decide() -> None:
    assert blind.settle([blind.CONFIRMED, blind.FALSE, blind.FALSE]) == blind.FALSE
    assert blind.settle([blind.CONFIRMED, blind.FALSE, blind.INSUFFICIENT]) == blind.INSUFFICIENT


def test_shared_absence_does_not_raise_agreement_on_presence() -> None:
    first, second = [True, True, False], [True, False, True]
    few = blind.calc_agreement(first, second)
    many = blind.calc_agreement(first + [False] * 97, second + [False] * 97)
    assert few["on_presence"] == many["on_presence"] == 0.5
    assert many["equal"] == 0.98
    assert many["equal"] > few["equal"]


def test_kappa_of_a_known_table() -> None:
    first = [True] * 25 + [False] * 25
    second = [True] * 20 + [False] * 5 + [True] * 10 + [False] * 15
    assert blind.calc_agreement(first, second)["kappa"] == 0.4


def test_weights_follow_the_hits_and_certainty_is_never_assumed() -> None:
    point, low, high = blind.calc_weighted({"a": (4, 4), "b": (0, 4)}, {"a": 90, "b": 10})
    assert point == pytest.approx(0.9)
    assert low < 0.8
    assert high < 1


def test_every_passage_needs_an_answer() -> None:
    row = json.dumps({"code": "P001", "activity": "none", "use": "none", "how_far": "none"})
    assert blind.parse_answers(row, frozenset({"P001"})) == {"P001": {}}
    with pytest.raises(ValueError, match="P002"):
        blind.parse_answers(row, frozenset({"P001", "P002"}))


def test_every_selected_name_has_a_target() -> None:
    names = {
        row["name"] for row in blind.read_key().values() if row["stratum"] in ("application", "comparison")
    }
    assert names == set(blind.TARGETS)
    assert len(blind.ACTIVITIES) == len(set(blind.ACTIVITIES)) == 26


def test_the_weighted_interval_is_the_95_percent_one() -> None:
    # The literals come from a separate simulation with gamma draws, made in the code review.
    low, high = blind.calc_weighted({"a": (4, 4), "b": (0, 4)}, {"a": 90, "b": 10})[1:]
    assert (low, high) == pytest.approx((0.509, 0.927), abs=0.015)
