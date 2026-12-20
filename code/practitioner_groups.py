"""Grouping of the main practitioners into kinds of characters.

Reads the settled practitioner codings, the works' `track` and `title` (`results/codings/works.csv`)
and the characters' `narrative_role` (`results/codings/participants.csv`), and groups the scientists
and clinicians who are a protagonist or an antagonist (the curator, 2026-12-20) by four traits:
fixation, overreach, warmth and works_with.

Two people are as far apart as the mean difference over the traits the story shows for both (Gower's
distance), so a trait not shown never makes two people alike. A trait that varies between a person's
storylines is the share of the storylines showing it that have the marked value. The tree joins the
closest people and groups first (average linkage). Many distances are tied, and the tree then depends
on the order of the people: the grouping kept is the one most random orders give. A group's stability
is how well it comes back when the works are drawn again with replacement (the mean of its best
Jaccard similarity; Hennig 2007, "Cluster-wise assessment of cluster stability").

Writes to `results/practitioners/groups/`:

- `members.csv`: each main character, with their group (or `not_grouped`) and the four traits;
- `group_traits.csv`: each group's traits, endings and narrative roles, one vote per person;
- `stability.csv`: for each set of people and number of groups, each group's size and stability;
- `chance.csv`: the stability the groups would have if the traits were unrelated to each other;
- `tree.svg`: the tree, with the four traits of each person.

Run: uv run code/practitioner_groups.py [--codings DIR] [--works FILE] [--participants FILE] [--out DIR]
"""

import argparse
import csv
import html
import json
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, replace
from enum import StrEnum
from pathlib import Path

import numpy as np
from scipy.cluster import hierarchy
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import squareform

import practitioner_counts
import practitioners

PARTICIPANTS = practitioner_counts.ROOT / "results" / "codings" / "participants.csv"
OUT = practitioner_counts.OUT / "groups"

# The traits the groups are formed from, and the value each share counts (the curator, 2026-12-20:
# the traits the third coder never contradicted).
MARKED: frozendict[str, str] = frozendict(
    {"fixation": "obsessive", "overreach": "overreaching", "warmth": "cold", "works_with": "alone"}
)
# The traits that only describe the groups: endings kept out of the grouping, so that a link between
# a kind of character and an ending is not built in.
DESCRIBING = ("method", "attitude_to_own_work", "organisation", "fate", "fate_as", "remorse", "redemption")
MIN_TRAITS = 3  # of the four, for a person to be grouped (the curator, 2026-12-20)
MIN_TRAITS_CHECK = 2  # for the check that adds the main characters described less (the curator, 2026-12-20)
N_GROUPS = (
    3  # chosen from stability.csv, not by the curator: in the 52, more only split off one or two people
)
TRIED_N_GROUPS = (2, 3, 4, 5)  # guessed
NO_SHARED_TRAIT = 0.5  # guessed: the distance of two people with no trait shown for both, halfway
# Guessed, large enough for two digits; fewer for each shuffle of the traits.
N_ORDERS = 1000
N_DRAWS = 1000
N_SHUFFLES = 200
N_REPEATS_PER_SHUFFLE = 200
SEED = 20261222
HALF = 0.5  # a group has the marked value of a trait when its mean share is above this
GROUPED = "main_3_traits"
NOT_GROUPED = "not_grouped"
WHOLE_WORK = "*"  # the storyline key of a role given for the whole work

type Partition = frozenset[frozenset[int]]


class Role(StrEnum):
    PROTAGONIST = "protagonist"
    ANTAGONIST = "antagonist"
    SUPPORTING = "supporting"
    MINOR = "minor"
    NOT_APPLICABLE = "not_applicable"


class Linkage(StrEnum):
    """How the tree measures the distance between two groups: the mean distance of their members, or
    Ward's increase in the spread within groups. The practitioners use the mean (average)."""

    AVERAGE = "average"
    WARD = "ward"


# Guessed, the usual choice; the curator accepted the three kinds it gives (2026-12-20).
LINKAGE = Linkage.AVERAGE


class Kind(StrEnum):
    """The names of the groups (the curator, 2026-12-20)."""

    RUTHLESS = "ruthless"  # cold
    CARING = "caring"  # warm, in a team
    HAUNTED = "haunted"  # warm, alone


MAIN_ROLES = frozenset({Role.PROTAGONIST, Role.ANTAGONIST})


@dataclass(frozen=True, slots=True)
class Person:
    name: str
    roles: frozendict[str, Role]  # by storyline, or WHOLE_WORK


@dataclass(frozen=True, slots=True, kw_only=True)
class Character:
    """A person in the storylines where they are a scientist or a clinician."""

    imdb_id: str
    participant: str
    name: str
    roles: tuple[Role, ...]  # one per storyline
    records: tuple[frozendict[str, str], ...]  # their traits in each storyline
    shares: frozendict[str, float]  # trait of MARKED: share of its marked value; only those shown


@dataclass(frozen=True, slots=True, kw_only=True)
class Usual:
    partition: Partition
    order: tuple[int, ...]  # an order of the people that gives it
    share: float  # of the random orders that give it
    counts: frozendict[Partition, int]  # every partition found, and the orders that give it


@dataclass(frozen=True, slots=True, kw_only=True)
class Description:
    trait: str
    value: str
    n_people: int
    n_works: int
    votes: float
    shown_people: int
    shown_works: int
    shown_votes: float


@dataclass(frozen=True, slots=True)
class Spread:
    """The 5%, 50% and 95% points."""

    low: float
    median: float
    high: float


@dataclass(frozen=True, slots=True, kw_only=True)
class GroupStability:
    people: str  # which set of people was grouped
    n_groups: int  # asked for
    group: int
    n_people: int
    n_works: int
    stability: float
    order_share: float
    kept: Spread  # over the orders: of the main characters grouped, those still in the matching group


@dataclass(frozen=True, slots=True, kw_only=True)
class Chance:
    """The stability of the group of one size rank when the traits are shuffled among the people."""

    group: int
    stability: float  # of the real group
    n_people: int  # the median size in the shuffles
    shuffled: Spread
    share_reaching: float  # of the shuffles, those at least as stable as the real group


def _parse_roles(text: str, where: str) -> frozendict[str, Role]:
    """`protagonist`, or `{"unit": ..., "value": ...}` objects joined by `|`."""
    by_storyline: dict[str, str] = {}
    if text.startswith("{"):
        decoder = json.JSONDecoder()
        start = 0
        while start < len(text):
            try:
                item, end = decoder.raw_decode(text, start)
                unit, value = item["unit"], item["value"]
            except (json.JSONDecodeError, KeyError) as err:
                msg = f"{where}: narrative_role {text!r} is not a list of unit and value"
                raise ValueError(msg) from err
            if unit in by_storyline or text[end : end + 1] not in {"", "|"}:
                msg = f"{where}: narrative_role {text!r} repeats a storyline or is not joined by `|`"
                raise ValueError(msg)
            by_storyline[unit] = value
            start = end + 1
    else:
        by_storyline[WHOLE_WORK] = text
    unknown = sorted(set(by_storyline.values()) - set(Role))
    if unknown:
        msg = f"{where}: narrative_role {unknown} not in {[str(role) for role in Role]}"
        raise ValueError(msg)
    return frozendict({unit: Role(role) for unit, role in by_storyline.items()})


def read_people(path: Path) -> frozendict[tuple[str, str], Person]:
    """Each participant's name and narrative roles, from participants.csv."""
    people: dict[tuple[str, str], Person] = {}
    with path.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            key = (row["imdb_id"], row["id"])
            where = f"{path}: {key[0]} {key[1]}"
            if key in people:
                msg = f"{where}: listed twice"
                raise ValueError(msg)
            people[key] = Person(row["name"], _parse_roles(row["narrative_role"], where))
    return frozendict(people)


def _read_titles(path: Path) -> frozendict[str, str]:
    """Each work's title. A work listed twice is an error in `practitioner_counts.read_tracks`."""
    with path.open(encoding="utf-8", newline="") as file:
        return frozendict({row["imdb_id"]: row["title"] for row in csv.DictReader(file)})


def _get_role(person: Person, unit: str, where: str) -> Role:
    if WHOLE_WORK in person.roles:
        return person.roles[WHOLE_WORK]
    if unit not in person.roles:
        msg = f"{where}: no narrative role in the storyline {unit!r}"
        raise ValueError(msg)
    return person.roles[unit]


def _calc_shares(records: Sequence[Mapping[str, str]]) -> frozendict[str, float]:
    shares: dict[str, float] = {}
    for trait, marked in MARKED.items():
        shown = [record[trait] for record in records if record[trait] != practitioners.NOT_SHOWN]
        if shown:
            shares[trait] = shown.count(marked) / len(shown)
    return frozendict(shares)


def make_characters(
    votes: Iterable[practitioner_counts.Vote], people: Mapping[tuple[str, str], Person]
) -> tuple[Character, ...]:
    """The scientists and clinicians, sorted by work and participant."""
    by_person: dict[tuple[str, str], list[practitioner_counts.Vote]] = {}
    for vote in votes:
        if vote.traits["capacity"] in practitioners.SCIENTIFIC_CAPACITIES:
            by_person.setdefault((vote.imdb_id, vote.participant), []).append(vote)
    characters = []
    for key, storylines in sorted(by_person.items()):
        where = f"{key[0]} {key[1]}"
        if key not in people:
            msg = f"{where}: not in the participants table"
            raise ValueError(msg)
        records = tuple(vote.traits for vote in storylines)
        characters.append(
            Character(
                imdb_id=key[0],
                participant=key[1],
                name=people[key].name,
                roles=tuple(_get_role(people[key], vote.unit, where) for vote in storylines),
                records=records,
                shares=_calc_shares(records),
            )
        )
    return tuple(characters)


def is_main(character: Character) -> bool:
    """A protagonist or antagonist in a storyline where they are a scientist or a clinician."""
    return not MAIN_ROLES.isdisjoint(character.roles)


def select_sets(scientists: Sequence[Character]) -> frozendict[str, tuple[Character, ...]]:
    """The people to group, first, and the two wider sets that check the groups."""
    mains = tuple(character for character in scientists if is_main(character))
    return frozendict(
        {
            GROUPED: tuple(c for c in mains if len(c.shares) >= MIN_TRAITS),
            "main_2_traits": tuple(c for c in mains if len(c.shares) >= MIN_TRAITS_CHECK),
            "main_and_supporting_3_traits": tuple(
                c
                for c in scientists
                if len(c.shares) >= MIN_TRAITS and (is_main(c) or Role.SUPPORTING in c.roles)
            ),
        }
    )


def calc_distances(characters: Sequence[Character]) -> np.ndarray:
    n_characters = len(characters)
    distances = np.zeros((n_characters, n_characters))
    for i, first in enumerate(characters):
        for j, second in enumerate(characters[:i]):
            shared = [trait for trait in MARKED if trait in first.shares and trait in second.shares]
            differences = [abs(first.shares[trait] - second.shares[trait]) for trait in shared]
            distance = sum(differences) / len(shared) if shared else NO_SHARED_TRAIT
            distances[i, j] = distances[j, i] = distance
    return distances


def _make_tree(distances: np.ndarray, order: Sequence[int], *, linkage: Linkage) -> np.ndarray:
    return hierarchy.linkage(squareform(distances[np.ix_(order, order)], checks=False), str(linkage))


def find_partition(
    distances: np.ndarray, order: Sequence[int], n_groups: int, *, linkage: Linkage
) -> Partition:
    """The tree's groups, as positions in `distances`; `order` may repeat a person. Fewer than
    `n_groups` when ties make that cut impossible."""
    labels = hierarchy.fcluster(_make_tree(distances, order, linkage=linkage), n_groups, "maxclust")
    groups: dict[int, set[int]] = {}
    for person, label in zip(order, labels.tolist(), strict=True):
        groups.setdefault(label, set()).add(int(person))
    return frozenset(frozenset(group) for group in groups.values())


def find_usual_partition(
    distances: np.ndarray,
    n_groups: int,
    seed: int,
    n_orders: int = N_ORDERS,
    *,
    linkage: Linkage,
) -> Usual:
    """The partition that most random orders of the people give."""
    rng = np.random.default_rng(seed)
    counts: Counter[Partition] = Counter()
    orders: dict[Partition, tuple[int, ...]] = {}
    for _ in range(n_orders):
        order = tuple(rng.permutation(len(distances)).tolist())
        partition = find_partition(distances, order, n_groups, linkage=linkage)
        counts[partition] += 1
        orders.setdefault(partition, order)
    ((partition, n_giving),) = counts.most_common(1)
    return Usual(
        partition=partition, order=orders[partition], share=n_giving / n_orders, counts=frozendict(counts)
    )


def calc_stability(
    distances: np.ndarray,
    works: Sequence[str],
    partition: Partition,
    seed: int,
    n_draws: int = N_DRAWS,
    *,
    linkage: Linkage,
) -> frozendict[frozenset[int], float]:
    """Each group's mean best Jaccard similarity over draws of the works, people of a work together;
    a draw with nobody of a group does not count for it."""
    rng = np.random.default_rng(seed)
    members = {work: [i for i, other in enumerate(works) if other == work] for work in sorted(set(works))}
    names = list(members)
    best: dict[frozenset[int], list[float]] = {group: [] for group in partition}
    for _ in range(n_draws):
        drawn = [i for k in rng.integers(len(names), size=len(names)) for i in members[names[k]]]
        order = tuple(rng.permutation(drawn).tolist())
        again = find_partition(distances, order, len(partition), linkage=linkage)
        present = frozenset(order)
        for group, similarities in best.items():
            rest = group & present
            if rest:
                similarities.append(max(len(rest & other) / len(rest | other) for other in again))
    return frozendict({group: sum(values) / len(values) for group, values in best.items()})


def count_kept(first: Partition, second: Partition) -> int:
    """How many people of `first` are in the group of `second` that matches theirs, each group with
    one match at most, matched so that most people are kept."""
    overlaps = np.array([[len(group & other) for other in second] for group in first])
    rows, columns = linear_sum_assignment(overlaps, maximize=True)
    return int(overlaps[rows, columns].sum())


def _count_works(characters: Iterable[Character]) -> int:
    return len({character.imdb_id for character in characters})


def _describe_trait(
    trait: str, values: Sequence[str], characters: Sequence[Character], shown: Sequence[Sequence[str]]
) -> tuple[Description, ...]:
    """`shown`: for each character, their value in every storyline; those not among `values` are not
    shown."""

    def get_those_with(votes: Sequence[float]) -> list[Character]:
        return [character for character, vote in zip(characters, votes, strict=True) if vote > 0]

    shown_votes = [sum(value in values for value in found) / len(found) for found in shown]
    rows = []
    for value in values:
        votes = [found.count(value) / len(found) for found in shown]
        rows.append(
            Description(
                trait=trait,
                value=value,
                n_people=len(get_those_with(votes)),
                n_works=_count_works(get_those_with(votes)),
                votes=sum(sorted(votes)),
                shown_people=len(get_those_with(shown_votes)),
                shown_works=_count_works(get_those_with(shown_votes)),
                shown_votes=sum(sorted(shown_votes)),
            )
        )
    return tuple(rows)


def describe_group(characters: Sequence[Character]) -> tuple[Description, ...]:
    """The values of each trait and role, each person with one vote shared among the storylines where
    they are a scientist or a clinician."""
    roles = [character.roles for character in characters]
    rows: list[Description] = list(_describe_trait("narrative_role", tuple(Role), characters, roles))
    for trait in (*MARKED, *DESCRIBING):
        shown = [[record[trait] for record in character.records] for character in characters]
        rows += _describe_trait(trait, practitioners.TRAITS[trait], characters, shown)
    return tuple(rows)


def _calc_mean_share(characters: Sequence[Character], trait: str) -> float:
    shares = [character.shares[trait] for character in characters if trait in character.shares]
    if not shares:
        msg = f"no {trait} shown in the group of {[character.name for character in characters]}"
        raise ValueError(msg)
    return sum(shares) / len(shares)


def get_kind(characters: Sequence[Character]) -> Kind:
    """A group's name, from the traits that tell the three groups apart."""
    if _calc_mean_share(characters, "warmth") > HALF:
        return Kind.RUTHLESS
    return Kind.HAUNTED if _calc_mean_share(characters, "works_with") > HALF else Kind.CARING


def get_kinds(groups: Sequence[Sequence[Character]]) -> tuple[Kind, ...]:
    kinds = tuple(get_kind(group) for group in groups)
    if len(set(kinds)) < len(kinds):
        msg = f"two groups have the same name: {kinds}"
        raise ValueError(msg)
    return kinds


def sort_groups(partition: Partition) -> tuple[frozenset[int], ...]:
    """The largest first; the group's number is its place here, from 1."""
    return tuple(sorted(partition, key=lambda group: (-len(group), min(group))))


def _get_keys(partition: Partition, characters: Sequence[Character]) -> frozenset[frozenset[str]]:
    return frozenset(
        frozenset(f"{characters[i].imdb_id} {characters[i].participant}" for i in group)
        for group in partition
    )


def _make_partition(groups: Iterable[frozenset[str]], positions: Mapping[str, int]) -> Partition:
    """The groups by position, without the people who have none."""
    return frozenset(frozenset(positions[key] for key in group if key in positions) for group in groups)


def _calc_spread(values: Sequence[float]) -> Spread:
    low, median, high = np.percentile(values, [5, 50, 95], method="nearest").tolist()
    return Spread(low, median, high)


def summarise_stability(
    people: str,
    characters: Sequence[Character],
    n_groups: int,
    reference: frozenset[frozenset[str]],
) -> tuple[GroupStability, ...]:
    """The groups of one set of people; `reference` is the grouping of the main characters."""
    distances = calc_distances(characters)
    usual = find_usual_partition(distances, n_groups, SEED, linkage=LINKAGE)
    works = [character.imdb_id for character in characters]
    stability = calc_stability(distances, works, usual.partition, SEED, linkage=LINKAGE)
    positions = {key: i for i, key in enumerate(sorted(frozenset().union(*reference)))}
    first = _make_partition(reference, positions)
    kept = [
        count_kept(first, _make_partition(_get_keys(partition, characters), positions))
        for partition, n_orders in usual.counts.items()
        for _ in range(n_orders)
    ]
    return tuple(
        GroupStability(
            people=people,
            n_groups=n_groups,
            group=number,
            n_people=len(group),
            n_works=_count_works(characters[i] for i in group),
            stability=stability[group],
            order_share=usual.share,
            kept=_calc_spread(kept),
        )
        for number, group in enumerate(sort_groups(usual.partition), start=1)
    )


def shuffle_traits(characters: Sequence[Character], rng: np.random.Generator) -> tuple[Character, ...]:
    """Each trait's shares dealt again among the people it is shown for, so that the traits are
    unrelated to each other and each is as common, and shown for the same people, as before."""
    shares: list[dict[str, float]] = [{} for _ in characters]
    for trait in MARKED:
        having = [i for i, character in enumerate(characters) if trait in character.shares]
        dealt = rng.permutation([characters[i].shares[trait] for i in having]).tolist()
        for i, share in zip(having, dealt, strict=True):
            shares[i][trait] = share
    return tuple(
        replace(character, shares=frozendict(new)) for character, new in zip(characters, shares, strict=True)
    )


def calc_chance(characters: Sequence[Character], real: Sequence[float], seed: int) -> tuple[Chance, ...]:
    """The real stabilities, largest group first, against those of the shuffled traits."""
    rng = np.random.default_rng(seed)
    works = [character.imdb_id for character in characters]
    sizes: list[list[int]] = [[] for _ in real]
    stabilities: list[list[float]] = [[] for _ in real]
    for _ in range(N_SHUFFLES):
        distances = calc_distances(shuffle_traits(characters, rng))
        usual = find_usual_partition(distances, len(real), seed, N_REPEATS_PER_SHUFFLE, linkage=LINKAGE)
        stability = calc_stability(
            distances, works, usual.partition, seed, N_REPEATS_PER_SHUFFLE, linkage=LINKAGE
        )
        for rank, group in enumerate(sort_groups(usual.partition)):
            sizes[rank].append(len(group))
            stabilities[rank].append(stability[group])
    return tuple(
        Chance(
            group=rank + 1,
            stability=value,
            n_people=int(_calc_spread(sizes[rank]).median),
            shuffled=_calc_spread(stabilities[rank]),
            share_reaching=sum(other >= value for other in stabilities[rank]) / len(stabilities[rank]),
        )
        for rank, value in enumerate(real)
    )


def _format_share(character: Character, trait: str) -> str:
    return f"{character.shares[trait]:.2f}" if trait in character.shares else practitioners.NOT_SHOWN


def _write_members(
    path: Path,
    mains: Sequence[Character],
    kinds: Mapping[tuple[str, str], Kind],
    titles: Mapping[str, str],
) -> None:
    """The main characters, by group, then those not grouped."""
    rows = sorted(
        (str(kinds.get((c.imdb_id, c.participant), NOT_GROUPED)), c.imdb_id, c.participant, c) for c in mains
    )
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        marked = [f"{trait}_{value}" for trait, value in MARKED.items()]
        writer.writerow(["group", "imdb_id", "title", "participant", "name", "roles", *marked])
        for kind, imdb_id, participant, character in rows:
            shares = [_format_share(character, trait) for trait in MARKED]
            roles = "|".join(character.roles)
            writer.writerow([kind, imdb_id, titles[imdb_id], participant, character.name, roles, *shares])


_DESCRIPTION_FIELDS = (
    "group",
    "trait",
    "value",
    "n_people",
    "n_works",
    "votes",
    "shown_people",
    "shown_works",
    "shown_votes",
)


def _write_descriptions(path: Path, descriptions: Mapping[Kind, Sequence[Description]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(_DESCRIPTION_FIELDS)
        for kind, rows in descriptions.items():
            for row in rows:
                writer.writerow(
                    [
                        kind,
                        row.trait,
                        row.value,
                        row.n_people,
                        row.n_works,
                        f"{row.votes:.4f}",
                        row.shown_people,
                        row.shown_works,
                        f"{row.shown_votes:.4f}",
                    ]
                )


def _write_stability(path: Path, rows: Iterable[GroupStability]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(
            [
                "people",
                "n_groups",
                "group",
                "n_people",
                "n_works",
                "stability",
                "order_share",
                "kept_low",
                "kept_median",
                "kept_high",
            ]
        )
        for row in rows:
            writer.writerow(
                [
                    row.people,
                    row.n_groups,
                    row.group,
                    row.n_people,
                    row.n_works,
                    f"{row.stability:.2f}",
                    f"{row.order_share:.2f}",
                    int(row.kept.low),
                    int(row.kept.median),
                    int(row.kept.high),
                ]
            )


def _write_chance(path: Path, rows: Sequence[Chance], kinds: Sequence[Kind]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        shuffled = ["shuffled_low", "shuffled_median", "shuffled_high"]
        writer.writerow(["group", "stability", "shuffled_n_people", *shuffled, "share_reaching"])
        for row, kind in zip(rows, kinds, strict=True):
            spread = (row.shuffled.low, row.shuffled.median, row.shuffled.high)
            shares = [f"{value:.2f}" for value in (*spread, row.share_reaching)]
            writer.writerow([kind, f"{row.stability:.2f}", row.n_people, *shares])


_PERSON_X = 90
# The figure. Blue for the ordinary value, orange for the marked one; a person whose storylines
# differ has both in one cell.
_ORDINARY, _MARKED, _INK, _MUTED = "#2a78d6", "#eb6834", "#1d1f23", "#5c5e63"
_ROW, _TOP, _NAMES_X, _CELLS_X, _CELL, _TREE_X, _TREE_WIDTH = 20, 120, 20, 470, 84, 830, 220
_FIGURE_WIDTH = _TREE_X + _TREE_WIDTH + 30
_HEADINGS: frozendict[str, tuple[str, str]] = frozendict(
    {
        "fixation": ("Obsessive", "balanced"),
        "overreach": ("Overreaching", "measured"),
        "warmth": ("Cold", "warm"),
        "works_with": ("Works alone", "in a team"),
    }
)


def _format_text(x: float, y: float, text: str, *, size: int = 12, fill: str = _INK, extra: str = "") -> str:
    return (
        f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' {extra}>{html.escape(text)}</text>"
    )


def _format_cell(x: float, y: float, share: float) -> tuple[str, ...]:
    width = _CELL - 4
    parts = [f"<rect x='{x}' y='{y}' width='{width}' height='{_ROW - 4}' rx='2' fill='{_ORDINARY}'/>"]
    if share > 0:
        filled = f"<rect x='{x}' y='{y}' width='{width * share:.1f}' height='{_ROW - 4}' rx='2'"
        parts.append(f"{filled} fill='{_MARKED}'/>")
    return tuple(parts)


def _format_tree_svg(
    *,
    title: str,
    subtitle: str,
    characters: Sequence[Character],
    titles: Mapping[str, str],
    usual: Usual,
    kinds: Sequence[Kind],
) -> str:
    """The tree, one row per person, from the order that gives the grouping kept."""
    tree = hierarchy.dendrogram(
        _make_tree(calc_distances(characters), usual.order, linkage=LINKAGE), no_plot=True
    )
    people = [usual.order[leaf] for leaf in tree["leaves"]]
    names = {i: kind for kind, group in zip(kinds, sort_groups(usual.partition), strict=True) for i in group}
    height = _TOP + _ROW * len(people) + 20
    head = (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{_FIGURE_WIDTH}' height='{height}' "
        f"viewBox='0 0 {_FIGURE_WIDTH} {height}' font-family='system-ui, -apple-system, Segoe UI, sans-serif'>"
    )
    parts = [
        head,
        f"<rect width='{_FIGURE_WIDTH}' height='{height}' fill='#ffffff'/>",
        _format_text(_NAMES_X, 30, title, size=18, extra="font-weight='600'"),
        _format_text(_NAMES_X, 52, subtitle, size=13, fill=_MUTED),
        _format_text(_TREE_X, _TOP - 12, "More alike joined nearer the cells", fill=_MUTED),
    ]
    for column, trait in enumerate(MARKED):
        heading, opposite = _HEADINGS[trait]
        x = _CELLS_X + column * _CELL
        parts.append(_format_text(x, _TOP - 28, heading, fill=_INK, extra="font-weight='600'"))
        parts.append(_format_text(x, _TOP - 12, f"or {opposite}", fill=_MUTED))
    for place, i in enumerate(people):
        character, y = characters[i], _TOP + place * _ROW
        name = character.name.split(" (")[0].split(", ")[0]
        parts.append(_format_text(_NAMES_X, y + 13, names[i].capitalize(), extra="font-weight='600'"))
        parts.append(_format_text(_PERSON_X, y + 13, f"{name} · {titles[character.imdb_id]}"))
        for column, trait in enumerate(MARKED):
            if trait in character.shares:
                parts += _format_cell(_CELLS_X + column * _CELL, y + 2, character.shares[trait])
    highest = max(max(heights) for heights in tree["dcoord"])
    for ys, xs in zip(tree["icoord"], tree["dcoord"], strict=True):
        # scipy puts the leaves at 5, 15, 25...
        points = " ".join(
            f"{_TREE_X + _TREE_WIDTH * x / highest:.1f},{_TOP + _ROW * y / 10:.1f}"
            for x, y in zip(xs, ys, strict=True)
        )
        parts.append(f"<polyline points='{points}' fill='none' stroke='{_MUTED}' stroke-width='1.2'/>")
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Group the main practitioners into kinds of characters.")
    parser.add_argument("--codings", type=Path, default=practitioner_counts.CODINGS)
    parser.add_argument("--works", type=Path, default=practitioner_counts.WORKS)
    parser.add_argument("--participants", type=Path, default=PARTICIPANTS)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()

    votes, _ = practitioner_counts.leave_out_tags_only(
        practitioner_counts.read_votes(args.codings), practitioner_counts.read_tracks(args.works)
    )
    titles = _read_titles(args.works)
    scientists = make_characters(votes, read_people(args.participants))
    mains = tuple(character for character in scientists if is_main(character))
    sets = select_sets(scientists)
    grouped = sets[GROUPED]
    distances = calc_distances(grouped)
    usual = find_usual_partition(distances, N_GROUPS, SEED, linkage=LINKAGE)
    groups = sort_groups(usual.partition)
    stability = [
        row
        for name, people in sets.items()
        for n_groups in TRIED_N_GROUPS
        for row in summarise_stability(
            name,
            people,
            n_groups,
            _get_keys(find_usual_partition(distances, n_groups, SEED, linkage=LINKAGE).partition, grouped),
        )
    ]
    real = [row.stability for row in stability if (row.people, row.n_groups) == (GROUPED, N_GROUPS)]
    chance = calc_chance(grouped, real, SEED)

    args.out.mkdir(parents=True, exist_ok=True)
    members = [[grouped[i] for i in sorted(group)] for group in groups]
    kinds = get_kinds(members)
    kind_by_person = {
        (c.imdb_id, c.participant): kind for kind, group in zip(kinds, members, strict=True) for c in group
    }
    _write_members(args.out / "members.csv", mains, kind_by_person, titles)
    _write_descriptions(
        args.out / "group_traits.csv",
        {kind: describe_group(group) for kind, group in zip(kinds, members, strict=True)},
    )
    _write_stability(args.out / "stability.csv", stability)
    _write_chance(args.out / "chance.csv", chance, kinds)
    svg = _format_tree_svg(
        title="How alike the main scientists and clinicians are",
        subtitle=f"{len(grouped)} protagonists and antagonists with at least {MIN_TRAITS} of the 4 traits "
        "shown; an empty cell is a trait not shown",
        characters=grouped,
        titles=titles,
        usual=usual,
        kinds=kinds,
    )
    (args.out / "tree.svg").write_text(svg, encoding="utf-8")

    print(f"{len(scientists)} scientists and clinicians, {len(mains)} main, {len(grouped)} grouped")
    for role in (Role.PROTAGONIST, Role.ANTAGONIST):
        n_main, n_grouped = (sum(role in c.roles for c in people) for people in (mains, grouped))
        print(f"{role}: {n_main} main, {n_grouped} grouped")
    for name, people in sets.items():
        print(f"{name}: {len(people)} people in {_count_works(people)} works")
    print(*stability, *chance, sep="\n")


if __name__ == "__main__":
    main()
