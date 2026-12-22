"""Counts of the practitioners' traits and endings.

Reads the settled practitioner codings (one `<id>.practitioners.json` per work) and the works'
`track` from `results/codings/works.csv`, leaves out the tags-only works (the curator, 2026-12-20)
and writes to `results/practitioners/`:

- `trait_counts.csv`: for each group of people and each trait, the votes of each value, with the
  records, people and works behind them, and the share among the votes where the story shows a value.
  The sheet gives the value before the story turns and records the turn apart (its rule P4), so
  `votes` and `share` describe people before any turn, and `ever_votes` and `ever_share` those who
  have the value at some point of the storyline.
- `endings.csv`: for each group, how the story leaves the person (`fate`) by how it presents that
  (`fate_as`).
- `fates.svg`, `presented_as.svg`: the endings of each capacity.

Each person has one vote, shared equally among the storylines they appear in (the curator,
2026-12-20; docs/rulings.md, "Analysis of the pilot", 10): the storylines they are coded in, which
are those where they have a row in the judgements, not all those the facts name them in. Capacity is set per storyline, so a
person who is a clinician in one storyline of four gives a quarter of a vote to the clinicians.

Run: uv run code/practitioner_counts.py [--codings DIR] [--works FILE] [--out DIR]
"""

import argparse
import csv
import html
import json
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import practitioners

ROOT = Path(__file__).resolve().parents[1]
CODINGS = ROOT / "runs" / "codification" / "practitioners_trial2" / "settled"
WORKS = ROOT / "results" / "codings" / "works.csv"
OUT = ROOT / "results" / "practitioners"

NO_SHARE = "not_applicable"  # the share of `not_shown`, or of a value in a group with nothing shown
BOTH = "scientist_or_clinician"
# Each group and the capacities it takes. `other` is kept apart: it holds test subjects and people who
# do no genetic work.
GROUPS: tuple[tuple[str, frozenset[str]], ...] = (
    (BOTH, practitioners.SCIENTIFIC_CAPACITIES),
    *((capacity, frozenset({capacity})) for capacity in practitioners.TRAITS["capacity"]),
)


class Track(StrEnum):
    FULL = "full"
    TAGS_ONLY = "tags_only"


@dataclass(frozen=True, slots=True, kw_only=True)
class Vote:
    """One person in one storyline, with their share of a vote."""

    imdb_id: str
    participant: str
    unit: str
    weight: float
    traits: frozendict[str, str]  # before any change
    changes: frozendict[str, frozenset[str]]  # trait: the values the story turns it to


@dataclass(frozen=True, slots=True, kw_only=True)
class ValueCount:
    group: str
    trait: str
    value: str
    n_records: int
    n_people: int
    n_works: int
    votes: float
    shown_people: int  # these three: those of the group for whom the story shows a value of the trait
    shown_works: int
    shown_votes: float
    share: float | str  # votes / shown_votes, or NO_SHARE
    ever_votes: float  # those who start with the value or change to it
    ever_share: float | str  # ever_votes / shown_votes; a trait's add up to more than 1


@dataclass(frozen=True, slots=True, kw_only=True)
class EndingCount:
    group: str
    fate: str
    fate_as: str
    n_records: int
    n_people: int
    n_works: int
    votes: float


@dataclass(frozen=True, slots=True)
class Segment:
    label: str
    votes: float
    colour: str


@dataclass(frozen=True, slots=True)
class Bar:
    label: str
    trait: str
    segments: tuple[Segment, ...]


def _check_traits(traits: Mapping[str, str], where: str) -> None:
    missing = sorted(practitioners.TRAITS.keys() - traits.keys())
    extra = sorted(traits.keys() - practitioners.TRAITS.keys())
    if missing or extra:
        msg = f"{where}: traits missing {missing}, unknown {extra}"
        raise ValueError(msg)
    scientific = traits["capacity"] in practitioners.SCIENTIFIC_CAPACITIES
    for trait, value in traits.items():
        allowed = practitioners.get_allowed_values(trait, scientific=scientific, capacity=traits["capacity"])
        if value not in allowed:
            msg = f"{where}: {trait} {value!r} not in {allowed}"
            raise ValueError(msg)


def _parse_changes(
    changes: Iterable[Mapping[str, str]], traits: Mapping[str, str], where: str
) -> frozendict[str, frozenset[str]]:
    """The values each trait changes to. A change starts from a shown value of the sheet (its P4)."""
    values: dict[str, set[str]] = {}
    for change in changes:
        trait, to = change["trait"], change["to"]
        if trait not in practitioners.TRAITS or to not in practitioners.TRAITS[trait]:
            msg = f"{where}: change of {trait!r} to {to!r}, not a value of the sheet"
            raise ValueError(msg)
        if traits[trait] in {practitioners.NOT_SHOWN, practitioners.NOT_APPLICABLE}:
            msg = f"{where}: {trait} changes to {to!r} from {traits[trait]!r}"
            raise ValueError(msg)
        values.setdefault(trait, set()).add(to)
    return frozendict({trait: frozenset(to) for trait, to in values.items()})


def read_votes(folder: Path) -> tuple[Vote, ...]:
    """One row per person and storyline, in the order of the files."""
    votes: list[Vote] = []
    for path in sorted(folder.glob("*.practitioners.json")):
        with path.open(encoding="utf-8") as file:
            coding = json.load(file)
        if path.name != f"{coding['imdb_id']}.practitioners.json":
            msg = f"{path}: holds the work {coding['imdb_id']}"
            raise ValueError(msg)
        n_storylines = Counter(record["participant"] for record in coding["records"])
        seen: set[tuple[str, str]] = set()
        for record in coding["records"]:
            key = (record["participant"], record["unit"])
            where = f"{path}: {key[0]} {key[1]}"
            if key in seen:
                msg = f"{where}: listed twice"
                raise ValueError(msg)
            seen.add(key)
            _check_traits(record["traits"], where)
            votes.append(
                Vote(
                    imdb_id=coding["imdb_id"],
                    participant=key[0],
                    unit=key[1],
                    weight=1 / n_storylines[key[0]],
                    traits=frozendict(record["traits"]),
                    changes=_parse_changes(record["changes"], record["traits"], where),
                )
            )
    if not votes:
        msg = f"{folder}: no codings"
        raise ValueError(msg)
    return tuple(votes)


def read_tracks(path: Path) -> frozendict[str, Track]:
    """Each work's track, from works.csv."""
    tracks: dict[str, Track] = {}
    with path.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            imdb_id, track = row["imdb_id"], row["track"]
            if imdb_id in tracks:
                msg = f"{path}: {imdb_id} listed twice"
                raise ValueError(msg)
            if track not in set(Track):
                msg = f"{path}: {imdb_id}: track {track!r} not in {[str(known) for known in Track]}"
                raise ValueError(msg)
            tracks[imdb_id] = Track(track)
    return frozendict(tracks)


def leave_out_tags_only(
    votes: Iterable[Vote], tracks: Mapping[str, Track]
) -> tuple[tuple[Vote, ...], tuple[Vote, ...]]:
    """The votes of the works coded in full, and those left out."""
    votes = tuple(votes)
    unknown = sorted({vote.imdb_id for vote in votes} - tracks.keys())
    if unknown:
        msg = f"coded works missing from the works table: {unknown}"
        raise ValueError(msg)
    kept = tuple(vote for vote in votes if tracks[vote.imdb_id] == Track.FULL)
    left_out = tuple(vote for vote in votes if tracks[vote.imdb_id] == Track.TAGS_ONLY)
    return kept, left_out


def _get_group_traits(capacities: frozenset[str]) -> tuple[str, ...]:
    """The traits coded for a group; the scientist-only ones do not apply to the others."""
    scientific = capacities <= practitioners.SCIENTIFIC_CAPACITIES
    return tuple(
        trait
        for trait in practitioners.TRAITS
        if trait != "capacity" and (scientific or trait not in practitioners.SCIENTIST_TRAITS)
    )


def _count_votes(votes: Iterable[Vote]) -> float:
    return sum(sorted(vote.weight for vote in votes))


def _count_people(votes: Iterable[Vote]) -> int:
    return len({(vote.imdb_id, vote.participant) for vote in votes})


def _count_works(votes: Iterable[Vote]) -> int:
    return len({vote.imdb_id for vote in votes})


def _is_ever(vote: Vote, trait: str, value: str) -> bool:
    return vote.traits[trait] == value or value in vote.changes.get(trait, frozenset())


def count_values(votes: Sequence[Vote]) -> tuple[ValueCount, ...]:
    """Every value of every trait in every group, those no one has and `not_shown` included."""
    rows = []
    for group, capacities in GROUPS:
        members = [vote for vote in votes if vote.traits["capacity"] in capacities]
        for trait in _get_group_traits(capacities):
            shown = [vote for vote in members if vote.traits[trait] != practitioners.NOT_SHOWN]
            shown_votes = _count_votes(shown)
            for value in (*practitioners.TRAITS[trait], practitioners.NOT_SHOWN):
                having = [vote for vote in members if vote.traits[trait] == value]
                ever_votes = _count_votes(vote for vote in members if _is_ever(vote, trait, value))
                has_share = value != practitioners.NOT_SHOWN and bool(shown)
                rows.append(
                    ValueCount(
                        group=group,
                        trait=trait,
                        value=value,
                        n_records=len(having),
                        n_people=_count_people(having),
                        n_works=_count_works(having),
                        votes=_count_votes(having),
                        shown_people=_count_people(shown),
                        shown_works=_count_works(shown),
                        shown_votes=shown_votes,
                        share=_count_votes(having) / shown_votes if has_share else NO_SHARE,
                        ever_votes=ever_votes,
                        ever_share=ever_votes / shown_votes if has_share else NO_SHARE,
                    )
                )
    return tuple(rows)


def count_endings(votes: Sequence[Vote]) -> tuple[EndingCount, ...]:
    """Each pair of fate and how it is presented that occurs, where the story shows an ending."""
    rows = []
    for group, capacities in GROUPS:
        members = [vote for vote in votes if vote.traits["capacity"] in capacities]
        for fate in practitioners.TRAITS["fate"]:
            for fate_as in (*practitioners.TRAITS["fate_as"], practitioners.NOT_SHOWN):
                having = [v for v in members if (v.traits["fate"], v.traits["fate_as"]) == (fate, fate_as)]
                if having:
                    rows.append(
                        EndingCount(
                            group=group,
                            fate=fate,
                            fate_as=fate_as,
                            n_records=len(having),
                            n_people=_count_people(having),
                            n_works=_count_works(having),
                            votes=_count_votes(having),
                        )
                    )
    return tuple(rows)


_GREEN, _GREY, _AMBER, _RED = "#008300", "#8a8984", "#eda100", "#e34948"
# The endings take the colours and the order of the portrayal pie (code/analysis/pilot_pies.py).
FATE_SEGMENTS = (
    ("success", "Success", _GREEN),
    ("unchanged", "Unchanged", _GREY),
    ("mixed", "Mixed", _AMBER),
    ("downfall", "Downfall", _RED),
)
FATE_AS_SEGMENTS = (
    ("reward", "Reward", _GREEN),
    ("neither", "Neither", _GREY),
    ("punishment", "Punishment", _RED),
)
GROUP_LABELS = {
    "scientist": "Scientists",
    "clinician": "Clinicians",
    "parent": "Parents",
    "authority": "Authorities",
}


def make_group_bars(
    counts: Iterable[ValueCount], trait: str, segments: Sequence[tuple[str, str, str]]
) -> tuple[Bar, ...]:
    """One bar per capacity, `other` left out."""
    left_out = sorted(set(practitioners.TRAITS[trait]) ^ {value for value, _, _ in segments})
    if left_out:
        msg = f"{trait}: the segments and the sheet differ in {left_out}"
        raise ValueError(msg)
    votes = {(row.group, row.value): row.votes for row in counts if row.trait == trait}
    return tuple(
        Bar(
            label,
            trait,
            tuple(Segment(name, votes[group, value], colour) for value, name, colour in segments),
        )
        for group, label in GROUP_LABELS.items()
    )


_WIDTH = 760
_LABEL_X = 20
_BAR_X = 130
_BAR_WIDTH = 540
_ROW = 44
_BAR_HEIGHT = 26
_TOP = 112
_GAP = 2
_MIN_LABELLED = 0.06  # a narrower segment has no room for its percentage (judged by eye)
_FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"


def _format_bar(bar: Bar, y: int) -> list[str]:
    total = sum(segment.votes for segment in bar.segments)
    text_y = y + 18
    parts = [
        f"<text x='{_LABEL_X}' y='{text_y}' font-size='14' fill='#1d1f23'>{html.escape(bar.label)}</text>"
    ]
    x = float(_BAR_X)
    for segment in bar.segments:
        if not segment.votes:
            continue
        share = segment.votes / total
        width = share * _BAR_WIDTH
        parts.append(
            f"<rect x='{x:.1f}' y='{y}' width='{max(width - _GAP, 1):.1f}' height='{_BAR_HEIGHT}' "
            f"fill='{segment.colour}'><title>{html.escape(segment.label)}: {share:.0%}</title></rect>"
        )
        if share >= _MIN_LABELLED:
            ink = "#1d1f23" if segment.colour == _AMBER else "#ffffff"
            parts.append(
                f"<text x='{x + width / 2:.1f}' y='{text_y}' font-size='13' font-weight='600' "
                f"text-anchor='middle' fill='{ink}'>{share:.0%}</text>"
            )
        x += width
    parts.append(
        f"<text x='{_WIDTH - 20}' y='{text_y}' font-size='13' text-anchor='end' fill='#5c5e63'>{total:.1f}</text>"
    )
    return parts


def format_bars_svg(*, title: str, subtitle: str, bars: Sequence[Bar]) -> str:
    """Bars of the same length, each split by share, with the votes behind it at the right."""
    height = _TOP + _ROW * len(bars) + 10
    parts = [
        (
            f"<svg xmlns='http://www.w3.org/2000/svg' width='{_WIDTH}' height='{height}' "
            f"viewBox='0 0 {_WIDTH} {height}' {_FONT}>"
        ),
        f"<rect width='{_WIDTH}' height='{height}' fill='#ffffff'/>",
        f"<text x='{_LABEL_X}' y='30' font-size='18' font-weight='600' fill='#1d1f23'>{html.escape(title)}</text>",
        f"<text x='{_LABEL_X}' y='52' font-size='13' fill='#5c5e63'>{html.escape(subtitle)}</text>",
    ]
    for index, segment in enumerate(bars[0].segments):
        x = _BAR_X + 130 * index
        parts.append(f"<rect x='{x}' y='76' width='12' height='12' rx='3' fill='{segment.colour}'/>")
        parts.append(
            f"<text x='{x + 18}' y='87' font-size='13' fill='#1d1f23'>{html.escape(segment.label)}</text>"
        )
    parts.append(
        f"<text x='{_WIDTH - 20}' y='87' font-size='13' text-anchor='end' fill='#5c5e63'>Votes</text>"
    )
    for index, bar in enumerate(bars):
        parts.extend(_format_bar(bar, _TOP + _ROW * index))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def _format_number(value: float | str) -> str:
    return value if isinstance(value, str) else f"{value:.4f}"


def write_counts(path: Path, counts: Iterable[ValueCount]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(
            [
                "group",
                "trait",
                "value",
                "n_records",
                "n_people",
                "n_works",
                "votes",
                "shown_people",
                "shown_works",
                "shown_votes",
                "share",
                "ever_votes",
                "ever_share",
            ]
        )
        for row in counts:
            writer.writerow(
                [
                    row.group,
                    row.trait,
                    row.value,
                    row.n_records,
                    row.n_people,
                    row.n_works,
                    _format_number(row.votes),
                    row.shown_people,
                    row.shown_works,
                    _format_number(row.shown_votes),
                    _format_number(row.share),
                    _format_number(row.ever_votes),
                    _format_number(row.ever_share),
                ]
            )


def write_endings(path: Path, endings: Iterable[EndingCount]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["group", "fate", "fate_as", "n_records", "n_people", "n_works", "votes"])
        for row in endings:
            writer.writerow(
                [
                    row.group,
                    row.fate,
                    row.fate_as,
                    row.n_records,
                    row.n_people,
                    row.n_works,
                    _format_number(row.votes),
                ]
            )


def main() -> None:
    parser = argparse.ArgumentParser(description="Counts of the practitioners' traits and endings.")
    parser.add_argument("--codings", type=Path, default=CODINGS)
    parser.add_argument("--works", type=Path, default=WORKS)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    votes, left_out = leave_out_tags_only(read_votes(args.codings), read_tracks(args.works))
    counts = count_values(votes)
    args.out.mkdir(parents=True, exist_ok=True)
    write_counts(args.out / "trait_counts.csv", counts)
    write_endings(args.out / "endings.csv", count_endings(votes))
    charts = (
        ("fates.svg", "How the story ends for them", "fate", FATE_SEGMENTS),
        ("presented_as.svg", "How the story presents that ending", "fate_as", FATE_AS_SEGMENTS),
    )
    for name, title, trait, segments in charts:
        svg = format_bars_svg(
            title=title,
            subtitle="People whose ending is shown; one vote per person, shared among their storylines",
            bars=make_group_bars(counts, trait, segments),
        )
        (args.out / name).write_text(svg, encoding="utf-8")
    print(
        f"{_count_people(votes)} people in {_count_works(votes)} works ({len(votes)} records) counted into {args.out}"
    )
    print(
        f"left out: {_count_people(left_out)} people in {_count_works(left_out)} tags-only works "
        f"({len(left_out)} records)"
    )


if __name__ == "__main__":
    main()
