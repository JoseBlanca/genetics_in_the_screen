"""Tests of the merge of the readers' plot-move marks (code/plot_marks.py)."""

import json
from pathlib import Path

import pytest

import plot_marks as P
from plot_marks import Mark

type Item = dict[str, object]


def _story(imdb_id: str, story: str, yes: tuple[str, ...], order: tuple[str, ...] | None = None) -> Item:
    item: Item = {
        "imdb_id": imdb_id,
        "title": f"Title {imdb_id}",
        "story": story,
        "moves": {move: {"mark": "yes" if move in yes else "no", "why": "w"} for move in P.FIRST_MOVES},
        "missing_plot": "",
    }
    if order is not None:
        item["order"] = list(order)
    return item


def _layer(imdb_id: str, story: str, marks: dict[str, str], order: tuple[str, ...]) -> Item:
    return {
        "imdb_id": imdb_id,
        "title": f"Title {imdb_id}",
        "story": story,
        "moves": {move: {"mark": mark, "why": "w"} for move, mark in marks.items()},
        "order": list(order),
    }


def _write(path: Path, items: list[Item]) -> Path:
    path.write_text(json.dumps(items), encoding="utf-8")
    return path


def test_a_later_layer_replaces_the_marks_it_gives_and_the_order(tmp_path: Path) -> None:
    first = _write(
        tmp_path / "a.json",
        [_story("tt1", "u", ("being_made", "creation_used"), ("creation_used", "being_made"))],
    )
    layer = _write(
        tmp_path / "b.json",
        [
            _layer(
                "tt1",
                "u",
                {"creation_used": "no", "persecuted_for_genes": "yes"},
                ("persecuted_for_genes", "being_made"),
            )
        ],
    )
    stories = P.make_stories(P.read_marks([first]), [P.read_marks([layer])])
    (story,) = stories
    assert story.marks[P.Move.CREATION_USED] is Mark.NO
    assert story.marks[P.Move.PERSECUTED_FOR_GENES] is Mark.YES
    assert story.marks[P.Move.BEING_MADE] is Mark.YES
    assert story.order == (P.Move.PERSECUTED_FOR_GENES, P.Move.BEING_MADE)


def test_a_story_without_every_move_after_the_layers_is_an_error(tmp_path: Path) -> None:
    first = _write(tmp_path / "a.json", [_story("tt1", "u", ("being_made",), ("being_made",))])
    with pytest.raises(ValueError, match="persecuted_for_genes"):
        P.make_stories(P.read_marks([first]), [])


def test_an_order_that_is_not_the_yes_moves_is_an_error(tmp_path: Path) -> None:
    first = _write(tmp_path / "a.json", [_story("tt1", "u", ("being_made",))])
    layer = _write(tmp_path / "b.json", [_layer("tt1", "u", {"persecuted_for_genes": "no"}, ("truth_out",))])
    with pytest.raises(ValueError, match="tt1"):
        P.make_stories(P.read_marks([first]), [P.read_marks([layer])])


def test_a_layer_for_a_story_never_read_is_an_error(tmp_path: Path) -> None:
    first = _write(tmp_path / "a.json", [_story("tt1", "u", ())])
    layer = _write(tmp_path / "b.json", [_layer("tt2", "u", {"persecuted_for_genes": "no"}, ())])
    with pytest.raises(ValueError, match="tt2"):
        P.make_stories(P.read_marks([first]), [P.read_marks([layer])])


def test_a_story_read_twice_is_an_error(tmp_path: Path) -> None:
    first = _write(tmp_path / "a.json", [_story("tt1", "u", ())])
    second = _write(tmp_path / "b.json", [_story("tt1", "u", ())])
    with pytest.raises(ValueError, match="twice"):
        P.read_marks([first, second])


def test_an_unknown_mark_is_an_error(tmp_path: Path) -> None:
    item = _story("tt1", "u", ())
    item["moves"] = {"truth_out": {"mark": "maybe", "why": "w"}}
    with pytest.raises(ValueError, match="maybe"):
        P.read_marks([_write(tmp_path / "a.json", [item])])


def test_thin_stories_are_left_out_and_counted(tmp_path: Path) -> None:
    items = [_story("tt1", "u", ()), _story("tt2", "v", ())]
    layer = [_layer(i, s, {"persecuted_for_genes": "no"}, ()) for i, s in (("tt1", "u"), ("tt2", "v"))]
    stories = P.make_stories(
        P.read_marks([_write(tmp_path / "a.json", items)]),
        [P.read_marks([_write(tmp_path / "b.json", layer)])],
    )
    kept, left_out = P.select_stories(stories, frozenset({("tt2", "v")}))
    assert [story.imdb_id for story in kept] == ["tt1"]
    assert [story.imdb_id for story in left_out] == ["tt2"]


def test_the_last_layer_to_give_a_mark_wins(tmp_path: Path) -> None:
    first = _write(tmp_path / "a.json", [_story("tt1", "u", ("being_made",), ("being_made",))])
    early = _layer(
        "tt1", "u", {"creation_used": "yes", "persecuted_for_genes": "no"}, ("creation_used", "being_made")
    )
    late = _layer("tt1", "u", {"creation_used": "no"}, ("being_made",))
    layers = [
        P.read_marks([_write(tmp_path / "b.json", [early])]),
        P.read_marks([_write(tmp_path / "c.json", [late])]),
    ]
    (story,) = P.make_stories(P.read_marks([first]), layers)
    assert story.marks[P.Move.CREATION_USED] is Mark.NO
    assert story.sources[P.Move.CREATION_USED] == "c.json"
    assert story.sources[P.Move.PERSECUTED_FOR_GENES] == "b.json"
    assert story.order == (P.Move.BEING_MADE,)


def _override(imdb_id: str, move: str, mark: str, order: tuple[str, ...]) -> Item:
    return {
        "imdb_id": imdb_id,
        "title": "T",
        "story": "u",
        "move": move,
        "mark": mark,
        "why": "w",
        "order": list(order),
    }


def test_an_override_gives_one_mark_and_the_order(tmp_path: Path) -> None:
    path = _write(tmp_path / "o.json", [_override("tt1", "truth_out", "yes", ("truth_out", "being_made"))])
    reading = P.read_overrides(path)[("tt1", "u")]
    assert reading.marks == {P.Move.TRUTH_OUT: Mark.YES}
    assert reading.order == (P.Move.TRUTH_OUT, P.Move.BEING_MADE)


def test_a_story_overridden_twice_is_an_error(tmp_path: Path) -> None:
    items = [
        _override("tt1", "truth_out", "yes", ("truth_out",)),
        _override("tt1", "creation_used", "no", ()),
    ]
    with pytest.raises(ValueError, match="twice"):
        P.read_overrides(_write(tmp_path / "o.json", items))


def test_an_unknown_move_is_an_error(tmp_path: Path) -> None:
    item = _story("tt1", "u", ())
    item["moves"] = {"truth_comes_out": {"mark": "yes", "why": "w"}}
    with pytest.raises(ValueError, match="truth_comes_out"):
        P.read_marks([_write(tmp_path / "a.json", [item])])


def test_a_missing_field_names_the_file_and_the_story(tmp_path: Path) -> None:
    item = _story("tt1", "u", ())
    del item["title"]
    with pytest.raises(ValueError, match=r"a\.json.*tt1.*title"):
        P.read_marks([_write(tmp_path / "a.json", [item])])


def test_a_repeated_move_in_an_order_is_an_error(tmp_path: Path) -> None:
    first = _write(tmp_path / "a.json", [_story("tt1", "u", ("being_made",), ("being_made", "being_made"))])
    layer = _write(
        tmp_path / "b.json",
        [_layer("tt1", "u", {"persecuted_for_genes": "no"}, ("being_made", "being_made"))],
    )
    with pytest.raises(ValueError, match="tt1"):
        P.make_stories(P.read_marks([first]), [P.read_marks([layer])])


def test_a_layer_story_never_read_is_named_with_its_own_file(tmp_path: Path) -> None:
    first = _write(tmp_path / "a.json", [_story("tt1", "u", ())])
    layers = P.read_marks(
        [
            _write(tmp_path / "b.json", [_layer("tt1", "u", {"persecuted_for_genes": "no"}, ())]),
            _write(tmp_path / "c.json", [_layer("tt2", "u", {"persecuted_for_genes": "no"}, ())]),
        ]
    )
    with pytest.raises(ValueError, match=r"c\.json.*tt2"):
        P.make_stories(P.read_marks([first]), [layers])
