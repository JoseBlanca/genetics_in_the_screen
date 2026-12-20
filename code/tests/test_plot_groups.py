"""Tests of the grouping of the stories by their plot moves (code/plot_groups.py)."""

import csv
import sys
from pathlib import Path

import numpy as np
import pytest

import plot_groups as G
from plot_marks import Mark, Move


def _story(imdb_id: str, yes: tuple[Move, ...], unsure: tuple[Move, ...] = (), story: str = "u") -> G.Story:
    marks = {move: Mark.YES if move in yes else Mark.UNSURE if move in unsure else Mark.NO for move in Move}
    return G.Story(imdb_id=imdb_id, title=imdb_id, story=story, marks=frozendict(marks))


MADE, LOOSE, HARMS, TRUTH, TIE, ORIGIN = (
    Move.BEING_MADE,
    Move.CREATION_LOOSE,
    Move.CREATION_HARMS,
    Move.TRUTH_OUT,
    Move.BLOOD_TIE_TESTED,
    Move.ORIGIN_LEARNT,
)


def test_the_distance_is_one_minus_the_shared_yes_moves_over_those_either_has() -> None:
    first, second = _story("tt1", (MADE, LOOSE, HARMS)), _story("tt2", (MADE, LOOSE, TRUTH))
    distances = G.calc_distances([first, second])
    assert distances[0, 1] == pytest.approx(1 - 2 / 4)  # shared: made, loose; either: those and harms, truth
    assert distances[1, 0] == pytest.approx(0.5)
    assert distances[0, 0] == 0


def test_a_move_unsure_in_either_story_is_not_compared() -> None:
    first, second = _story("tt1", (MADE, LOOSE, HARMS)), _story("tt2", (MADE, LOOSE), unsure=(HARMS,))
    assert G.calc_distances([first, second])[0, 1] == pytest.approx(0)
    assert G.calc_distances([second, first])[0, 1] == pytest.approx(0)


def test_two_stories_without_a_yes_move_to_compare_are_as_far_apart_as_can_be() -> None:
    first, second = _story("tt1", (MADE,)), _story("tt2", (), unsure=(MADE,))
    assert G.calc_distances([first, second])[0, 1] == pytest.approx(1)


def test_shuffling_keeps_how_many_stories_have_each_mark_of_each_move() -> None:
    stories = [_story("tt1", (MADE, LOOSE)), _story("tt2", (TRUTH,), unsure=(MADE,)), _story("tt3", (MADE,))]
    shuffled = G.shuffle_moves(stories, np.random.default_rng(1))
    for move in Move:
        before = sorted(story.marks[move] for story in stories)
        assert sorted(story.marks[move] for story in shuffled) == before
    assert [story.imdb_id for story in shuffled] == ["tt1", "tt2", "tt3"]


def test_stories_with_different_moves_fall_in_different_groups() -> None:
    escape = [_story(f"tt{i}", (MADE, LOOSE, HARMS)) for i in range(4)]
    kin = [_story(f"tt{i}", (TRUTH, TIE, ORIGIN)) for i in range(4, 8)]
    usual = G.find_usual_partition(
        G.calc_distances([*escape, *kin]), 2, seed=1, n_orders=10, linkage=G.LINKAGE
    )
    assert usual.partition == frozenset({frozenset(range(4)), frozenset(range(4, 8))})


def test_a_group_is_described_by_the_share_of_its_stories_with_each_move() -> None:
    stories = [
        _story("tt1", (MADE, LOOSE)),
        _story("tt1", (MADE,), unsure=(LOOSE,), story="v"),
        _story("tt2", (MADE, TRUTH)),
    ]
    rows = {row.move: row for row in G.describe_group(stories)}
    assert (rows[MADE].n_yes, rows[MADE].n_sure, rows[MADE].n_works_yes) == (3, 3, 2)
    assert (rows[LOOSE].n_yes, rows[LOOSE].n_sure) == (1, 2)
    assert rows[LOOSE].share == pytest.approx(1 / 3)  # of all the group's stories; unsure counts as not yes
    assert rows[TIE].n_yes == 0


def test_the_place_of_a_move_is_its_mean_relative_rank_where_it_happens() -> None:
    orders = {
        ("tt1", "u"): (MADE, LOOSE, HARMS),  # made first (0), harms last (1)
        ("tt2", "u"): (LOOSE, MADE),  # made last (1)
        ("tt3", "u"): (MADE,),  # a single move is in the middle (0.5)
    }
    places = G.calc_places(orders)
    assert places[MADE] == pytest.approx((0 + 1 + 0.5) / 3)
    assert places[HARMS] == pytest.approx(1)


def test_the_long_series_are_the_works_with_many_stories() -> None:
    stories = [_story("tt1", (), story=f"s{i}") for i in range(G.MIN_STORIES_LONG)] + [_story("tt2", ())]
    assert G.select_without_long_series(stories) == (stories[-1],)


def test_stories_are_read_from_the_merged_table(tmp_path: Path) -> None:
    path = tmp_path / "story_moves.csv"
    rows = ["imdb_id,title,story,move,mark,source"]
    rows += [f"tt1,T,u,{move},{'yes' if move is MADE else 'no'},x" for move in Move]
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")
    (story,) = G.read_stories(path)
    assert story.marks[MADE] is Mark.YES
    assert sum(mark is Mark.YES for mark in story.marks.values()) == 1


def test_a_story_missing_a_move_in_the_table_is_an_error(tmp_path: Path) -> None:
    path = tmp_path / "story_moves.csv"
    path.write_text("imdb_id,title,story,move,mark,source\ntt1,T,u,being_made,yes,x\n", encoding="utf-8")
    with pytest.raises(ValueError, match="tt1"):
        G.read_stories(path)


def test_shuffling_separates_moves_that_always_go_together() -> None:
    stories = [_story(f"tt{i}", (MADE, LOOSE) if i < 4 else ()) for i in range(8)]
    shuffled = [story for seed in range(5) for story in G.shuffle_moves(stories, np.random.default_rng(seed))]
    assert any((story.marks[MADE] is Mark.YES) != (story.marks[LOOSE] is Mark.YES) for story in shuffled)


def _write_moves(path: Path, rows: list[str]) -> Path:
    path.write_text("\n".join(["imdb_id,title,story,move,mark,source", *rows]) + "\n", encoding="utf-8")
    return path


def test_a_move_given_twice_for_a_story_is_an_error(tmp_path: Path) -> None:
    rows = [f"tt1,T,u,{move},no,x" for move in Move] + ["tt1,T,u,being_made,yes,x"]
    with pytest.raises(ValueError, match="tt1.*being_made"):
        G.read_stories(_write_moves(tmp_path / "m.csv", rows))


def test_two_titles_for_one_story_are_an_error(tmp_path: Path) -> None:
    rows = [f"tt1,{'T' if move is MADE else 'U'},u,{move},no,x" for move in Move]
    with pytest.raises(ValueError, match="title"):
        G.read_stories(_write_moves(tmp_path / "m.csv", rows))


def test_an_unknown_mark_in_the_table_names_the_file_and_row(tmp_path: Path) -> None:
    rows = [f"tt1,T,u,{move},{'maybe' if move is MADE else 'no'},x" for move in Move]
    with pytest.raises(ValueError, match=r"m\.csv.*row 2.*maybe"):
        G.read_stories(_write_moves(tmp_path / "m.csv", rows))


def test_a_rank_given_twice_is_an_error(tmp_path: Path) -> None:
    path = tmp_path / "o.csv"
    path.write_text("imdb_id,story,rank,move\ntt1,u,1,being_made\ntt1,u,1,truth_out\n", encoding="utf-8")
    with pytest.raises(ValueError, match="rank"):
        G.read_orders(path)


def test_the_orders_must_be_the_yes_moves_of_each_story() -> None:
    stories = [_story("tt1", (MADE, LOOSE)), _story("tt2", ())]
    G.check_orders(stories, {("tt1", "u"): (LOOSE, MADE)})
    with pytest.raises(ValueError, match="tt1"):
        G.check_orders(stories, {("tt1", "u"): (LOOSE,)})
    with pytest.raises(ValueError, match="tt3"):
        G.check_orders(stories, {("tt1", "u"): (LOOSE, MADE), ("tt3", "u"): (MADE,)})


def test_a_story_is_not_counted_in_its_own_groups_mean_distance() -> None:
    stories = [_story("tt1", (MADE,)), _story("tt2", (MADE,)), _story("tt3", (TRUTH,))]
    means = G.calc_mean_distances((frozenset({0, 1}), frozenset({2})), G.calc_distances(stories))
    assert means[0] == (pytest.approx(0), pytest.approx(1))
    assert means[2][1] is G.NOT_GIVEN  # alone in its group: no other story to measure


def _two_kinds() -> list[G.Story]:
    escape = [_story(f"tt{i}", (MADE, LOOSE, HARMS)) for i in range(4)]
    kin = [_story(f"tt{i}", (TRUTH, TIE, ORIGIN)) for i in range(4, 8)]
    return [*escape, *kin]


def test_groups_as_stable_as_real_ones_are_rare_once_the_moves_are_shuffled(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(G, "N_SHUFFLES", 10)
    monkeypatch.setattr(G, "N_REPEATS_PER_SHUFFLE", 10)
    rows = G.calc_chance(_two_kinds(), [1.0, 1.0], seed=1, linkage=G.LINKAGE)
    assert [row.group for row in rows] == [1, 2]
    assert all(row.share_reaching < 0.5 for row in rows)


def test_a_run_writes_one_chance_row_per_group_of_the_linkage_kept(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    stories = _two_kinds()
    moves = _write_moves(
        tmp_path / "m.csv",
        [f"{s.imdb_id},{s.title},u,{move},{s.marks[move]},x" for s in stories for move in Move],
    )
    order = tmp_path / "o.csv"
    order.write_text(
        "imdb_id,story,rank,move\n"
        + "".join(
            f"{s.imdb_id},u,{rank},{move}\n"
            for s in stories
            for rank, move in enumerate((m for m in Move if s.marks[m] is Mark.YES), start=1)
        ),
        encoding="utf-8",
    )
    for name, value in (("TRIED_N_GROUPS", (2, 3)), ("N_ORDERS", 10), ("N_DRAWS", 10), ("N_SHUFFLES", 3)):
        monkeypatch.setattr(G, name, value)
    monkeypatch.setattr(G, "N_REPEATS_PER_SHUFFLE", 5)
    out = tmp_path / "out"
    argv = ["plot_groups", "--moves", str(moves), "--order", str(order), "--out", str(out), "--n-groups", "2"]
    monkeypatch.setattr(sys, "argv", argv)
    G.main()
    with (out / "chance.csv").open(encoding="utf-8") as file:
        assert [row["group"] for row in csv.DictReader(file)] == ["1", "2"]
    with (out / "stability.csv").open(encoding="utf-8") as file:
        assert {row["linkage"] for row in csv.DictReader(file)} == {"average", "ward"}
    with (out / "members.csv").open(encoding="utf-8") as file:
        groups = {row["imdb_id"]: row["group"] for row in csv.DictReader(file)}
    assert len({groups[f"tt{i}"] for i in range(4)}) == 1
    assert groups["tt0"] != groups["tt4"]
