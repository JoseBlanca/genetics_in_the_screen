"""The plot moves of each story, as the readers marked them, merged into one table.

Readers marked 23 plot moves in each story from its dossiers and sources (`runs/plots/reading/` and
`runs/plots/hand_check/round2/r*/`). The curator then ruled that beings born genetically different are
never creations, added a 24th move, `persecuted_for_genes`, and settled who counts as a creation
(2026-12-20); later readers re-marked the moves those rulings change, in layers:

1. `runs/plots/recheck/g*/`: the creation moves 12, 13, 23 and the new move 24, in every story;
2. `runs/plots/accidental/`: the stories with beings changed by accident through human action;
3. `runs/plots/inherited/`: the stories with beings that inherit a change people made in a parent;
4. `runs/plots/creation_moves/h*/`: in the stories of layers 2 and 3, and in two more that fit those
   rulings, the nine moves that depend on what counts as a creation (7, 8, 10 to 13, 21 to 23), all
   read again because the earlier readers had not counted these beings as creations;
5. `runs/plots/overrides.json`: marks the curator ruled directly.

Each layer replaces the marks it gives and the story's order of moves. The definitions are in
`runs/plots/reading/definitions.md`. This is analysis: nothing here goes into the coding (the curator,
2026-12-20).

Writes to `results/plots/`:

- `story_moves.csv`: one row per story and move, with its mark and the layer that gave it;
- `story_order.csv`: each story's "yes" moves, in the order they first happen;
- `left_out.csv`: the stories left out, and why.

Run: uv run code/plot_marks.py [--runs DIR] [--out DIR]
"""

import argparse
import csv
import json
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "runs" / "plots"
OUT = ROOT / "results" / "plots"

NOT_GIVEN = sentinel("NOT_GIVEN")

type Key = tuple[str, str]  # imdb_id, story


class Mark(StrEnum):
    YES = "yes"
    NO = "no"
    UNSURE = "unsure"


class Move(StrEnum):
    """In the order of the definitions."""

    BEING_MADE = "being_made"
    BEING_ALTERED = "being_altered"
    SELF_EXPERIMENT = "self_experiment"
    GERM_MADE = "germ_made"
    BREEDING_PLAN = "breeding_plan"
    FOR_LOVED_ONE = "for_loved_one"
    WARNING_IGNORED = "warning_ignored"
    CREATION_LOOSE = "creation_loose"
    GERM_LOOSE = "germ_loose"
    CREATION_HARMS = "creation_harms"
    TURNS_ON_MAKER = "turns_on_maker"
    CREATION_USED = "creation_used"
    CREATION_REJECTED = "creation_rejected"
    TRUTH_OUT = "truth_out"
    ORIGIN_LEARNT = "origin_learnt"
    BLOOD_TIE_TESTED = "blood_tie_tested"
    CHARACTER_ON_TRIAL = "character_on_trial"
    INHERITED_ILLNESS = "inherited_illness"
    CURE_SOUGHT = "cure_sought"
    PROJECT_DESTROYED = "project_destroyed"
    MAKER_FALLS = "maker_falls"
    CREATION_DIES = "creation_dies"
    CREATION_FREE = "creation_free"
    PERSECUTED_FOR_GENES = "persecuted_for_genes"  # added by the curator, 2026-12-20


FIRST_MOVES = tuple(move for move in Move if move is not Move.PERSECUTED_FOR_GENES)

# Stories whose sources were too thin for the readers to judge (the curator, 2026-12-20, with the rule
# that leaves out stories with little coded).
THIN: frozenset[Key] = frozenset(
    {
        ("tt2122656", "Lost Christmas"),  # Guilty Crown: one synopsis and a review with no ending
        (
            "tt4303142",
            "not_applicable",
        ),  # Weiß Kreuz "Raubtier": no plot source, the dialogue stops before the end
        ("tt3570210", "not_applicable"),  # The Last Chance: one review and unlabelled dialogue
        ("tt0020549", "not_applicable"),  # The Very Idea: one short plot paragraph
    }
)


@dataclass(frozen=True, slots=True, kw_only=True)
class Reading:
    """What one file says of a story: some or all moves, and maybe their order."""

    title: str
    marks: frozendict[Move, Mark]
    order: tuple[Move, ...] | sentinel
    source: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Story:
    imdb_id: str
    title: str
    story: str
    marks: frozendict[Move, Mark]
    sources: frozendict[Move, str]  # the layer that gave each mark
    order: tuple[Move, ...]  # the "yes" moves, in the order they first happen


def _parse_mark(text: str, where: str) -> Mark:
    try:
        return Mark(text)
    except ValueError as err:
        message = f"{where}: unknown mark {text!r}"
        raise ValueError(message) from err


def _parse_move(text: str, where: str) -> Move:
    try:
        return Move(text)
    except ValueError as err:
        message = f"{where}: unknown move {text!r}"
        raise ValueError(message) from err


def _get_field[T](item: Mapping[str, object], name: str, kind: type[T], where: str) -> T:
    """A field of a JSON object; a missing one, or one of another kind, is an error naming the file
    and the story."""
    if name not in item:
        message = f"{where}: no {name!r}"
        raise ValueError(message)
    value = item[name]
    if not isinstance(value, kind):
        message = f"{where}: {name!r} is not a {kind.__name__}: {value!r}"
        raise TypeError(message)
    return value


def _get_key(item: Mapping[str, object], source: str) -> Key:
    return (_get_field(item, "imdb_id", str, source), _get_field(item, "story", str, source))


def _parse_reading(item: Mapping[str, object], source: str) -> Reading:
    where = f"{source}: {' '.join(_get_key(item, source))}"
    marks = {
        _parse_move(move, where): _parse_mark(_get_field(value, "mark", str, f"{where} {move}"), where)
        for move, value in _get_field(item, "moves", dict, where).items()
    }
    order = (
        tuple(_parse_move(move, where) for move in _get_field(item, "order", list, where))
        if "order" in item
        else NOT_GIVEN
    )
    title = _get_field(item, "title", str, where)
    return Reading(title=title, marks=frozendict(marks), order=order, source=source)


def _get_source(path: Path) -> str:
    """The path as the tables give it: from the project's root, or the bare name outside it."""
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.name


def read_marks(paths: Iterable[Path]) -> frozendict[Key, Reading]:
    """The stories of a set of files; a story in two of them is an error."""
    readings: dict[Key, Reading] = {}
    for path in paths:
        source = _get_source(path)
        with path.open(encoding="utf-8") as file:
            items = json.load(file)
        for item in items:
            key = _get_key(item, source)
            if key in readings:
                message = f"{source}: {key} read twice, also in {readings[key].source}"
                raise ValueError(message)
            readings[key] = _parse_reading(item, source)
    return frozendict(readings)


def read_overrides(path: Path) -> frozendict[Key, Reading]:
    """The marks the curator ruled directly, each with the story's new order."""
    source = _get_source(path)
    with path.open(encoding="utf-8") as file:
        items = json.load(file)
    readings: dict[Key, Reading] = {}
    for item in items:
        key = _get_key(item, source)
        if key in readings:
            message = f"{source}: {key} given twice"
            raise ValueError(message)
        where = f"{source}: {key}"
        move = _parse_move(_get_field(item, "move", str, where), where)
        readings[key] = Reading(
            title=_get_field(item, "title", str, where),
            marks=frozendict({move: _parse_mark(_get_field(item, "mark", str, where), where)}),
            order=tuple(_parse_move(move, where) for move in _get_field(item, "order", list, where)),
            source=source,
        )
    return frozendict(readings)


def _check_story(story: Story) -> None:
    where = f"{story.imdb_id} {story.story}"
    missing = [move for move in Move if move not in story.marks]
    if missing:
        message = f"{where}: no mark for {', '.join(missing)}"
        raise ValueError(message)
    yes = {move for move, mark in story.marks.items() if mark is Mark.YES}
    if set(story.order) != yes or len(story.order) != len(yes):
        message = f"{where}: the order {list(story.order)} is not the yes moves {sorted(yes)}"
        raise ValueError(message)


def make_stories(first: Mapping[Key, Reading], layers: Sequence[Mapping[Key, Reading]]) -> tuple[Story, ...]:
    """Each story of `first` with the layers applied in turn, sorted by imdb_id and story."""
    stories = []
    for layer in layers:
        unknown = sorted(set(layer) - set(first))
        if unknown:
            named = "; ".join(f"{layer[key].source}: {' '.join(key)}" for key in unknown)
            message = f"stories never read: {named}"
            raise ValueError(message)
    for key in sorted(first):
        reading = first[key]
        marks = dict(reading.marks)
        sources = dict.fromkeys(reading.marks, reading.source)
        order = reading.order
        for layer in layers:
            if key not in layer:
                continue  # the layer re-marked only some stories
            marks |= layer[key].marks
            sources |= dict.fromkeys(layer[key].marks, layer[key].source)
            order = layer[key].order if layer[key].order is not NOT_GIVEN else order
        story = Story(
            imdb_id=key[0],
            title=reading.title,
            story=key[1],
            marks=frozendict(marks),
            sources=frozendict(sources),
            order=order if isinstance(order, tuple) else (),
        )
        _check_story(story)
        stories.append(story)
    return tuple(stories)


def select_stories(
    stories: Iterable[Story], thin: frozenset[Key]
) -> tuple[tuple[Story, ...], tuple[Story, ...]]:
    """The stories kept, and those left out because their sources are too thin."""
    stories = tuple(stories)
    kept = tuple(story for story in stories if (story.imdb_id, story.story) not in thin)
    left_out = tuple(story for story in stories if (story.imdb_id, story.story) in thin)
    return kept, left_out


def _write_moves(path: Path, stories: Iterable[Story]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["imdb_id", "title", "story", "move", "mark", "source"])
        for story in stories:
            for move in Move:
                writer.writerow(
                    [story.imdb_id, story.title, story.story, move, story.marks[move], story.sources[move]]
                )


def _write_order(path: Path, stories: Iterable[Story]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["imdb_id", "story", "rank", "move"])
        for story in stories:
            for rank, move in enumerate(story.order, start=1):
                writer.writerow([story.imdb_id, story.story, rank, move])


def _write_left_out(path: Path, stories: Iterable[Story]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["imdb_id", "title", "story", "reason"])
        for story in stories:
            writer.writerow([story.imdb_id, story.title, story.story, "sources_too_thin"])


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge the readers' plot-move marks.")
    parser.add_argument("--runs", type=Path, default=RUNS)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    runs = Path(args.runs)
    first = read_marks(
        [
            *sorted(runs.glob("reading/b*/marks.json")),
            *sorted(runs.glob("hand_check/round2/r[123]/marks.json")),
        ]
    )
    layers = (
        read_marks(sorted(runs.glob("recheck/g*/marks.json"))),
        read_marks([runs / "accidental" / "marks.json"]),
        read_marks([runs / "inherited" / "marks.json"]),
        read_marks(sorted(runs.glob("creation_moves/h*/marks.json"))),
        read_overrides(runs / "overrides.json"),
    )
    kept, left_out = select_stories(make_stories(first, layers), THIN)
    if len(left_out) != len(THIN):
        message = f"of the thin stories only {len(left_out)} of {len(THIN)} were found"
        raise ValueError(message)
    args.out.mkdir(parents=True, exist_ok=True)
    _write_moves(args.out / "story_moves.csv", kept)
    _write_order(args.out / "story_order.csv", kept)
    _write_left_out(args.out / "left_out.csv", left_out)
    n_works = len({story.imdb_id for story in kept})
    print(f"{len(kept)} stories in {n_works} works; {len(left_out)} left out as too thin")


if __name__ == "__main__":
    main()
