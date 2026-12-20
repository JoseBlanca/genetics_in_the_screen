"""Grouping of the stories by their plot moves.

Reads `results/plots/story_moves.csv` and `story_order.csv` (written by `code/plot_marks.py`) and
groups the stories by the moves they share. Two stories are as far apart as one minus the moves both
have over the moves either has (Jaccard), counted over the moves marked "yes" or "no" in both: a move
a reader was unsure of is not compared, and two stories are never alike for moves both lack. The tree
joins first the two groups whose joining least raises the spread within groups (Ward's linkage; the
mean distance, as for the practitioners, is in `stability.csv` too); ties make it depend on the order of
the stories, and the grouping kept is the most common over random orders. A group's stability is how well it
comes back when the works are drawn again with replacement, the storylines of a series together
(Hennig 2007). These are the methods of the grouping of the practitioners (`practitioner_groups.py`).

Checks: the same grouping on stories whose moves were shuffled among them, each move kept as common
(`chance.csv`), and without the long series (`without_long_series.csv`).

Writes to `results/plots/groups/`:

- `stability.csv`: for each number of groups, each group's size and stability;
- `members.csv`: each story, its group and its mean distance to each group;
- `group_moves.csv`: each group's share of stories with each move, and where the move falls in them;
- `chance.csv`, `without_long_series.csv`: the checks.

A group's place of a move is the mean of its relative rank in the stories that have it (0 first, 1 last,
0.5 when it is the story's only move); its share counts an unsure mark as not yes.

This is analysis: nothing here goes into the coding (the curator, 2026-12-20).

Run: uv run code/plot_groups.py [--moves FILE] [--order FILE] [--out DIR] [--n-groups N]
"""

import argparse
import csv
from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np

import plot_marks
from plot_marks import NOT_GIVEN, Key, Mark, Move
from practitioner_groups import (
    Linkage,
    Partition,
    calc_stability,
    count_kept,
    find_usual_partition,
    sort_groups,
)

MOVES = plot_marks.OUT / "story_moves.csv"
ORDER = plot_marks.OUT / "story_order.csv"
OUT = plot_marks.OUT / "groups"

# Ward's linkage, not the mean of the practitioners: with the mean, most stories form one mass and the
# rest are pairs (stability.csv has both). Chosen by the curator, with four groups, 2026-12-20.
LINKAGE = Linkage.WARD
NO_SHARED_YES = 1.0  # guessed: two stories with no "yes" move to compare share nothing
TRIED_N_GROUPS = (2, 3, 4, 5, 6, 7, 8, 9, 10)  # guessed
MIN_STORIES_LONG = 4  # guessed: a work with this many storylines or more is a long series
# Guessed, large enough for two digits; fewer for each shuffle.
N_ORDERS = 1000
N_DRAWS = 1000
N_SHUFFLES = 100
N_REPEATS_PER_SHUFFLE = 100
SEED = 20261223  # any fixed number, so that a run gives the same tables again


@dataclass(frozen=True, slots=True, kw_only=True)
class Story:
    imdb_id: str
    title: str
    story: str
    marks: frozendict[Move, Mark]

    @property
    def key(self) -> Key:
        return (self.imdb_id, self.story)


@dataclass(frozen=True, slots=True, kw_only=True)
class MoveRow:
    """One move in one group: how many of its stories have it."""

    move: Move
    n_yes: int
    n_sure: int  # marked yes or no
    n_stories: int
    n_works_yes: int
    share: float  # n_yes over n_stories: unsure counts as not yes


@dataclass(frozen=True, slots=True, kw_only=True)
class Chance:
    group: int
    stability: float
    shuffled_n_stories: int  # the median size of the shuffled group of this rank
    shuffled_median: float
    shuffled_high: float  # 95%
    share_reaching: float  # of the shuffles whose group of this rank is as stable


def _parse_value[T: (Mark, Move)](kind: type[T], text: str, where: str) -> T:
    try:
        return kind(text)
    except ValueError as err:
        message = f"{where}: unknown {kind.__name__.lower()} {text!r}"
        raise ValueError(message) from err


def read_stories(path: Path) -> tuple[Story, ...]:
    titles: dict[Key, str] = {}
    marks: defaultdict[Key, dict[Move, Mark]] = defaultdict(dict)
    with path.open(encoding="utf-8", newline="") as file:
        for number, row in enumerate(csv.DictReader(file), start=2):
            where = f"{path}, row {number}"
            key = (row["imdb_id"], row["story"])
            if titles.setdefault(key, row["title"]) != row["title"]:
                message = f"{where}: {key} has a second title {row['title']!r}"
                raise ValueError(message)
            move = _parse_value(Move, row["move"], where)
            if move in marks[key]:
                message = f"{where}: {key} {move} given twice"
                raise ValueError(message)
            marks[key][move] = _parse_value(Mark, row["mark"], where)
    for key, given in marks.items():
        if len(given) != len(Move):
            message = f"{path}: {key} has {len(given)} of the {len(Move)} moves"
            raise ValueError(message)
    return tuple(
        Story(imdb_id=key[0], title=titles[key], story=key[1], marks=frozendict(marks[key]))
        for key in sorted(marks)
    )


def read_orders(path: Path) -> frozendict[Key, tuple[Move, ...]]:
    ranked: defaultdict[Key, dict[int, Move]] = defaultdict(dict)
    with path.open(encoding="utf-8", newline="") as file:
        for number, row in enumerate(csv.DictReader(file), start=2):
            where = f"{path}, row {number}"
            key = (row["imdb_id"], row["story"])
            rank = int(row["rank"])
            if rank in ranked[key]:
                message = f"{where}: {key} rank {rank} given twice"
                raise ValueError(message)
            ranked[key][rank] = _parse_value(Move, row["move"], where)
    return frozendict({key: tuple(moves[rank] for rank in sorted(moves)) for key, moves in ranked.items()})


def check_orders(stories: Iterable[Story], orders: Mapping[Key, Sequence[Move]]) -> None:
    """Each story with a "yes" move has an order of exactly those moves, and no other story has one."""
    yes = {story.key: {move for move, mark in story.marks.items() if mark is Mark.YES} for story in stories}
    yes = {key: moves for key, moves in yes.items() if moves}
    if set(orders) != set(yes):
        message = f"the order table and the moves table differ in {sorted(set(orders) ^ set(yes))}"
        raise ValueError(message)
    for key, order in orders.items():
        if set(order) != yes[key] or len(order) != len(yes[key]):
            message = f"{key}: the order {list(order)} is not the yes moves {sorted(yes[key])}"
            raise ValueError(message)


def calc_distances(stories: Sequence[Story]) -> np.ndarray:
    n_stories = len(stories)
    distances = np.zeros((n_stories, n_stories))
    for i, first in enumerate(stories):
        for j, second in enumerate(stories[:i]):
            sure = [
                move
                for move in Move
                if first.marks[move] is not Mark.UNSURE and second.marks[move] is not Mark.UNSURE
            ]
            either = sum(first.marks[move] is Mark.YES or second.marks[move] is Mark.YES for move in sure)
            both = sum(first.marks[move] is Mark.YES and second.marks[move] is Mark.YES for move in sure)
            distance = 1 - both / either if either else NO_SHARED_YES
            distances[i, j] = distances[j, i] = distance
    return distances


def shuffle_moves(stories: Sequence[Story], rng: np.random.Generator) -> tuple[Story, ...]:
    """Each move's marks dealt again among the stories, so that the moves are unrelated to each other
    and each is as common as before."""
    columns = {move: rng.permutation([str(story.marks[move]) for story in stories]).tolist() for move in Move}
    return tuple(
        replace(story, marks=frozendict({move: Mark(columns[move][i]) for move in Move}))
        for i, story in enumerate(stories)
    )


def describe_group(stories: Sequence[Story]) -> tuple[MoveRow, ...]:
    rows = []
    for move in Move:
        having = [story for story in stories if story.marks[move] is Mark.YES]
        rows.append(
            MoveRow(
                move=move,
                n_yes=len(having),
                n_sure=sum(story.marks[move] is not Mark.UNSURE for story in stories),
                n_stories=len(stories),
                n_works_yes=len({story.imdb_id for story in having}),
                share=len(having) / len(stories),
            )
        )
    return tuple(rows)


def calc_places(orders: Mapping[Key, Sequence[Move]]) -> frozendict[Move, float]:
    """Each move's mean place in the stories that have it: 0 first, 1 last, 0.5 when it is alone."""
    places: defaultdict[Move, list[float]] = defaultdict(list)
    for order in orders.values():
        for rank, move in enumerate(order):
            places[move].append(rank / (len(order) - 1) if len(order) > 1 else 0.5)
    return frozendict({move: sum(values) / len(values) for move, values in sorted(places.items())})


def select_without_long_series(stories: Iterable[Story]) -> tuple[Story, ...]:
    stories = tuple(stories)
    n_per_work = Counter(story.imdb_id for story in stories)
    return tuple(story for story in stories if n_per_work[story.imdb_id] < MIN_STORIES_LONG)


def calc_chance(
    stories: Sequence[Story], real: Sequence[float], seed: int, *, linkage: Linkage
) -> tuple[Chance, ...]:
    """The real stabilities, largest group first, against those of the shuffled moves."""
    rng = np.random.default_rng(seed)
    works = [story.imdb_id for story in stories]
    sizes: list[list[int]] = [[] for _ in real]
    stabilities: list[list[float]] = [[] for _ in real]
    for _ in range(N_SHUFFLES):
        distances = calc_distances(shuffle_moves(stories, rng))
        usual = find_usual_partition(distances, len(real), seed, N_REPEATS_PER_SHUFFLE, linkage=linkage)
        stability = calc_stability(
            distances, works, usual.partition, seed, N_REPEATS_PER_SHUFFLE, linkage=linkage
        )
        for rank, group in enumerate(sort_groups(usual.partition)):
            if rank < len(real):
                sizes[rank].append(len(group))
                stabilities[rank].append(stability[group])
    return tuple(
        Chance(
            group=rank + 1,
            stability=value,
            shuffled_n_stories=int(np.median(sizes[rank])),
            shuffled_median=float(np.median(stabilities[rank])),
            shuffled_high=float(np.percentile(stabilities[rank], 95)),
            share_reaching=sum(other >= value for other in stabilities[rank]) / len(stabilities[rank]),
        )
        for rank, value in enumerate(real)
    )


def _write_stability(path: Path, rows: Iterable[tuple[Linkage, int, int, int, int, float, float]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["linkage", "n_groups", "group", "n_stories", "n_works", "stability", "order_share"])
        for linkage, n_groups, group, n_stories, n_works, stability, share in rows:
            writer.writerow(
                [linkage, n_groups, group, n_stories, n_works, f"{stability:.3f}", f"{share:.3f}"]
            )


def calc_mean_distances(
    groups: Sequence[frozenset[int]], distances: np.ndarray
) -> frozendict[int, tuple[float | sentinel, ...]]:
    """Each story's mean distance to the other stories of each group; NOT_GIVEN when there are none."""
    means = {}
    for group in groups:
        for i in group:
            row = []
            for other in groups:
                others = [distances[i, j] for j in other if j != i]
                row.append(float(np.mean(others)) if others else NOT_GIVEN)
            means[i] = tuple(row)
    return frozendict(means)


def _format_mean(mean: float | sentinel) -> str:
    return f"{mean:.3f}" if isinstance(mean, float) else "not_applicable"


def _write_members(
    path: Path,
    stories: Sequence[Story],
    groups: Sequence[frozenset[int]],
    means: Mapping[int, Sequence[float | sentinel]],
) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(
            ["imdb_id", "title", "story", "group", *(f"distance_{n}" for n in range(1, len(groups) + 1))]
        )
        for number, group in enumerate(groups, start=1):
            for i in sorted(group, key=lambda i: stories[i].key):
                story = stories[i]
                formatted = (_format_mean(mean) for mean in means[i])
                writer.writerow([story.imdb_id, story.title, story.story, number, *formatted])


def _write_group_moves(
    path: Path,
    described: Sequence[tuple[MoveRow, ...]],
    places: Sequence[Mapping[Move, float]],
) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["group", "move", "n_yes", "n_sure", "n_stories", "n_works_yes", "share", "place"])
        for number, (rows, place) in enumerate(zip(described, places, strict=True), start=1):
            for row in rows:
                where = f"{place[row.move]:.2f}" if row.move in place else "not_applicable"
                writer.writerow(
                    [
                        number,
                        row.move,
                        row.n_yes,
                        row.n_sure,
                        row.n_stories,
                        row.n_works_yes,
                        f"{row.share:.3f}",
                        where,
                    ]
                )


def _write_chance(path: Path, rows: Iterable[Chance]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(
            ["group", "stability", "shuffled_n_stories", "shuffled_median", "shuffled_95", "share_reaching"]
        )
        for row in rows:
            writer.writerow(
                [
                    row.group,
                    f"{row.stability:.3f}",
                    row.shuffled_n_stories,
                    f"{row.shuffled_median:.3f}",
                    f"{row.shuffled_high:.3f}",
                    f"{row.share_reaching:.3f}",
                ]
            )


def _write_without_long_series(
    path: Path, stories: Sequence[Story], partition: Partition, n_groups: int
) -> None:
    """Group again without the long series, and count the stories that stay with each other."""
    short = select_without_long_series(stories)
    positions = {story.key: i for i, story in enumerate(short)}
    first = frozenset(
        frozenset(positions[stories[i].key] for i in group if stories[i].key in positions)
        for group in partition
    )
    again = find_usual_partition(calc_distances(short), n_groups, SEED, N_ORDERS, linkage=LINKAGE).partition
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["n_stories", "n_works", "n_kept", "groups_then", "groups_now"])
        writer.writerow(
            [
                len(short),
                len({story.imdb_id for story in short}),
                count_kept(frozenset(group for group in first if group), again),
                "|".join(str(len(group)) for group in sort_groups(frozenset(g for g in first if g))),
                "|".join(str(len(group)) for group in sort_groups(again)),
            ]
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Group the stories by their plot moves.")
    parser.add_argument("--moves", type=Path, default=MOVES)
    parser.add_argument("--order", type=Path, default=ORDER)
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument(
        "--n-groups", type=int, default=0, choices=(0, *TRIED_N_GROUPS), help="0: only the stability table"
    )
    args = parser.parse_args()
    stories = read_stories(args.moves)
    orders = read_orders(args.order)
    check_orders(stories, orders)
    distances = calc_distances(stories)
    works = [story.imdb_id for story in stories]
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    usuals = {}
    stabilities = {}
    for linkage in Linkage:
        for n_groups in TRIED_N_GROUPS:
            usual = find_usual_partition(distances, n_groups, SEED, N_ORDERS, linkage=linkage)
            usuals[linkage, n_groups] = usual
            stability = calc_stability(distances, works, usual.partition, SEED, N_DRAWS, linkage=linkage)
            stabilities[linkage, n_groups] = stability
            for number, group in enumerate(sort_groups(usual.partition), start=1):
                n_works = len({stories[i].imdb_id for i in group})
                rows.append((linkage, n_groups, number, len(group), n_works, stability[group], usual.share))
    _write_stability(out / "stability.csv", rows)
    print(f"{len(stories)} stories in {len(set(works))} works")
    if not args.n_groups:
        return
    usual = usuals[LINKAGE, args.n_groups]
    groups = sort_groups(usual.partition)
    members = [[stories[i] for i in group] for group in groups]
    _write_members(out / "members.csv", stories, groups, calc_mean_distances(groups, distances))
    _write_group_moves(
        out / "group_moves.csv",
        [describe_group(group) for group in members],
        [
            calc_places({story.key: orders[story.key] for story in group if story.key in orders})
            for group in members
        ],
    )
    real = [stabilities[LINKAGE, args.n_groups][group] for group in groups]
    _write_chance(out / "chance.csv", calc_chance(stories, real, SEED, linkage=LINKAGE))
    _write_without_long_series(out / "without_long_series.csv", stories, usual.partition, args.n_groups)


if __name__ == "__main__":
    main()
