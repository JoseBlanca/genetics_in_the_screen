"""The fast interval against the slow one, and against a case known by hand."""

import pytest

import estimates
import retrieval as r


def test_the_fast_interval_agrees_with_drawing_each_cluster() -> None:
    rows = [
        r.Observation(f"c{i // 3}", 1.0 + i % 2, numerator=i % 7 == 0, denominator=i % 5 != 0)
        for i in range(600)
    ]
    assert estimates.calc_cluster_interval(rows, seed=1) == pytest.approx(
        r.calc_cluster_interval(rows, seed=1, n_draws=4000), abs=0.01
    )


def test_the_interval_of_a_sure_thing_has_no_width() -> None:
    rows = [r.Observation(f"c{i}", 2.0, numerator=True, denominator=True) for i in range(20)]
    assert estimates.calc_cluster_interval(rows, seed=1) == pytest.approx((1.0, 1.0))
