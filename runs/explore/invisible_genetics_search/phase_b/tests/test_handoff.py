"""The draw and the counts that R012 receives, on invented rows."""

import pytest

import handoff as h


def title(imdb: str, cluster: str, year: str = "2020", queries: str = "choose_parents") -> dict[str, str]:
    return {
        "imdb": imdb,
        "cluster": cluster,
        "year": year,
        "queries": queries,
        "kind": "film",
        "part": "held for R012",
    }


ROWS = [title("a1", "a"), title("a2", "a"), title("b", "b"), title("c", "c"), title("d", "d")]


def test_the_draw_takes_one_title_of_each_series_with_its_probability() -> None:
    drawn = h.draw_by_series(ROWS, 2, "test")
    assert sorted(x["cluster"] for x in drawn) == ["a", "b", "c", "d"]
    assert [x["drawn"] for x in drawn] == ["yes", "yes", "no", "no"]
    by_series = {x["cluster"]: x for x in drawn}
    assert by_series["a"]["probability_of_title"] == "0.25000000"
    assert by_series["b"]["probability_of_title"] == "0.50000000"


def test_the_draw_does_not_depend_on_the_order_of_the_rows() -> None:
    assert h.draw_by_series(ROWS, 2, "test") == h.draw_by_series(ROWS[::-1], 2, "test")


def test_a_small_pool_is_taken_whole() -> None:
    assert {x["probability_of_series"] for x in h.draw_by_series(ROWS, 9, "test")} == {"1.00000000"}


def test_a_repeated_title_is_an_error() -> None:
    with pytest.raises(ValueError, match="a title twice in b"):
        h.draw_by_series([*ROWS, title("b", "b")], 2, "test")


def test_the_pool_leaves_out_old_undated_excluded_and_other_works() -> None:
    rows = [
        title("ok", "ok", "2017", "yeast_any|cross_animals"),
        title("old", "old", "2016"),
        title("undated", "undated", "undated"),
        title("kept", "kept"),
        title("ep", "kept_series"),
        title("trade", "trade", "2020", "breeding_trade"),
        title("read", "read") | {"part": "validation"},
    ]
    pool = h.select_pool(rows, h.LIVESTOCK, frozenset({"kept", "kept_series"}))
    assert [x["imdb"] for x in pool] == ["ok"]


def test_series_probability_grows_with_its_titles() -> None:
    assert h.calc_series_probability([(10, 2, 1)]) == pytest.approx(0.2)
    assert h.calc_series_probability([(10, 2, 2)]) == pytest.approx(17 / 45)  # 1 - C(8,2)/C(10,2)
    assert h.calc_series_probability([(10, 2, 1), (4, 1, 1)]) == pytest.approx(0.4)  # 1 - 0.8 * 0.75
    assert h.calc_series_probability([(3, 3, 1)]) == pytest.approx(1)


def test_candidates_are_those_of_the_unread_half_and_keep_their_series() -> None:
    rows = h.read_candidates()
    assert {x["half"] for x in rows} == {"test"}
    assert all(x["cluster"] == (x["imdb"] if x["kind"] == "film" else x["series_id"]) for x in rows)


def test_years_agree_with_r010() -> None:
    assert {a.app_id for a in h.APPLICATIONS} <= set(h.read_applications())
