"""Pure functions of the R011 retrieval pilot: the frame, the sample, the matching and the estimates.

Used by run.py. Nothing here reads or writes a file, except parse_queries, which takes the text of queries.toml.
"""

import hashlib
import html
import math
import random
import re
import struct
import tomllib
import zlib
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import BinaryIO

SEED = "R011-2026-12-31"
NONFICTION = ("Documentary", "News", "Reality-TV", "Game-Show", "Talk-Show")
NOT_SCREEN_FICTION = ("videoGame", "podcastEpisode", "podcastSeries", "musicVideo")
SERIES_TYPES = ("tvSeries", "tvMiniSeries")
MIN_LINES = 100  # guessed: the same cut as the earlier medical frame
OPPORTUNITY_WINDOW = 12  # lines, guessed
OTHER_TERMS_NEEDED = (
    2  # different terms beside the strong one; one let in passing mentions (development half)
)
CONTEXT_WINDOW = 10  # lines, guessed
ATTRIBUTION_WINDOWS = (2, 6, 20)  # lines: the main one is 6, the others are sensitivity
ATTRIBUTION_MAIN = 6
CELL_TARGET = 1500  # titles per split, kind and period
UNDATED_TARGET = 200
PERIOD_STARTS = ((2010, "2010 on"), (1990, "1990-2009"), (1960, "1960-1989"), (0, "before 1960"))
UNDATED = "undated"
SPLITS = ("development", "test")
Z95 = 1.959964
LOCAL_HEADER = struct.Struct("<4s4xH16xHH")  # signature, method, lengths of the name and the extra field
MEMBER = re.compile(
    r"/raw/en/(?P<folder>\w+)/(?P<imdb>\d+)(?:_(?P<series>\d+)_(?P<season>\d+)_(?P<number>\d+))?/\d+\.xml$"
)
SENTENCE = re.compile(r"<s\b[^>]*>(.*?)</s>", re.DOTALL)
TAG = re.compile(r"<[^>]+>")
META_FIELD = re.compile(r"<(original|country|machine_translated)>([^<\n]+)</\1>")


# ---------------------------------------------------------------- frame and sample


@dataclass(frozen=True, slots=True)
class Place:
    """Where a file lies in the archive: enough to read it without the list of 1.7 million entries."""

    offset: int
    compressed_size: int
    crc: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Member:
    """One subtitle file of the archive."""

    name: str
    imdb: str
    series: str  # "" when the path names no series
    folder: str  # the archive's own year, or "unknown"
    size: int
    place: Place


@dataclass(frozen=True, slots=True, kw_only=True)
class Title:
    """One film or episode of the frame."""

    imdb: str
    cluster: str  # the film itself, or the series of the episode
    kind: str  # film or episode
    period: str
    split: str
    year: str
    name: str
    series_name: str
    genres: str
    folder_year: str
    n_versions: int
    member: str
    place: Place

    @property
    def cell(self) -> tuple[str, str, str]:
        return (self.split, self.kind, self.period)


def parse_member(name: str, size: int, place: Place) -> Member | None:
    found = MEMBER.search(name)
    if not found:
        return None
    series = found["series"]
    return Member(
        name=name,
        imdb=f"tt{int(found['imdb']):07d}",
        series=f"tt{int(series):07d}" if series else "",
        folder=found["folder"],
        size=size,
        place=place,
    )


def select_largest(members: Iterable[Member]) -> dict[str, tuple[Member, int]]:
    """The largest file of each IMDb ID (the first in name order when tied) and the number of its files."""
    best: dict[str, Member] = {}
    n_files: Counter[str] = Counter()
    for member in sorted(members, key=lambda m: m.name):
        n_files[member.imdb] += 1
        if member.imdb not in best or member.size > best[member.imdb].size:
            best[member.imdb] = member
    return {imdb: (member, n_files[imdb]) for imdb, member in best.items()}


def get_period(year: str) -> str:
    if not year.isdigit():
        return UNDATED
    return next(label for start, label in PERIOD_STARTS if int(year) >= start)


def _hash(*parts: str) -> int:
    return int(hashlib.sha256("|".join((SEED, *parts)).encode()).hexdigest(), 16)


def get_split(cluster: str) -> str:
    return SPLITS[_hash("split", cluster) % 2]


def make_title(
    member: Member,
    n_versions: int,
    basics: Mapping[str, Mapping[str, str]],
    episodes: Mapping[str, str],
    series_with_episodes: frozenset[str],
) -> Title | str:
    """The title of the frame, or the reason it is left out."""
    row = basics.get(member.imdb)
    if row is None:
        return "ID not in IMDb"
    if row["titleType"] in NOT_SCREEN_FICTION:
        return "game, podcast or music video"
    is_episode = row["titleType"] == "tvEpisode"
    series = (episodes.get(member.imdb) or member.series) if is_episode else ""
    if is_episode and not series:
        return "episode of an unknown series"
    parent = basics.get(series, {"genres": "", "primaryTitle": "", "isAdult": "0"})
    genres = {g for g in f"{row['genres']},{parent['genres']}".split(",") if g and g != "\\N"}
    for genre in NONFICTION:
        if genre in genres:
            return f"non-fiction: {genre}"
    if "1" in (row["isAdult"], parent["isAdult"]) or "Adult" in genres:
        return "adult title"
    if not genres:
        return "no genre in IMDb"
    if row["titleType"] in SERIES_TYPES:
        if member.imdb in series_with_episodes:
            return "file under a series' own ID, with episode files"
        return "file under a series' own ID, episode unknown"
    cluster = series or member.imdb
    year = row["startYear"] if row["startYear"].isdigit() else UNDATED
    return Title(
        imdb=member.imdb,
        cluster=cluster,
        kind="episode" if is_episode else "film",
        period=get_period(year),
        split=get_split(cluster),
        year=year,
        name=row["primaryTitle"],
        series_name=parent["primaryTitle"],
        genres=",".join(sorted(genres)),
        folder_year=member.folder,
        n_versions=n_versions,
        member=member.name,
        place=member.place,
    )


def get_target(period: str) -> int:
    return UNDATED_TARGET if period == UNDATED else CELL_TARGET


def select_sample(titles: Iterable[Title]) -> tuple[tuple[Title, float], ...]:
    """A simple random sample of each cell, with the probability of each title within its half."""
    cells: defaultdict[tuple[str, str, str], list[Title]] = defaultdict(list)
    for title in titles:
        cells[title.cell].append(title)
    drawn = []
    for cell in sorted(cells):
        in_order = sorted(cells[cell], key=lambda t: _hash("title", t.imdb))
        taken = in_order[: get_target(cell[2])]
        drawn += [(title, len(taken) / len(in_order)) for title in taken]
    return tuple(sorted(drawn, key=lambda pair: pair[0].imdb))


def shuffle_ids(ids: Iterable[str], purpose: str) -> tuple[str, ...]:
    """The IDs in a random order fixed by the seed and the purpose."""
    return tuple(sorted(ids, key=lambda i: _hash(purpose, i)))


# ---------------------------------------------------------------- dialogue


def read_member(archive: BinaryIO, place: Place) -> str:
    """The text of one deflated file of a zip, read at its place and checked against its CRC."""
    archive.seek(place.offset)
    header = archive.read(LOCAL_HEADER.size)
    signature, method, name_length, extra_length = LOCAL_HEADER.unpack(header)
    if signature != b"PK\x03\x04" or method != zlib.DEFLATED:
        message = f"no deflated file at byte {place.offset}"
        raise ValueError(message)
    archive.seek(name_length + extra_length, 1)
    raw = zlib.decompress(archive.read(place.compressed_size), -zlib.MAX_WBITS)
    if zlib.crc32(raw) != place.crc:
        message = f"damaged file at byte {place.offset}"
        raise ValueError(message)
    return raw.decode("utf-8", errors="replace")


def parse_lines(xml: str) -> tuple[str, ...]:
    texts = (" ".join(html.unescape(TAG.sub(" ", body)).split()) for body in SENTENCE.findall(xml))
    return tuple(text for text in texts if text)


def parse_origin(xml: str) -> dict[str, str]:
    return dict(META_FIELD.findall(xml[max(0, xml.rfind("<meta>")) :]))


# ---------------------------------------------------------------- queries


@dataclass(frozen=True, slots=True, kw_only=True)
class Query:
    id: str
    role: str  # application, comparison, benchmark or kinship
    level: str  # product, practice or test
    pattern: re.Pattern[str]
    context: re.Pattern[str] | None
    needs: tuple[str, ...]  # one of these must be in the text: a quick test, () for none


@dataclass(frozen=True, slots=True, kw_only=True)
class Domain:
    id: str
    strong: tuple[re.Pattern[str], ...]
    other: tuple[re.Pattern[str], ...]
    loose: re.Pattern[str]
    queries: tuple[Query, ...]
    any_strong: re.Pattern[str]  # any strong term: a quick test that spares the others


@dataclass(frozen=True, slots=True, kw_only=True)
class QuerySet:
    attribution: re.Pattern[str]
    domains: tuple[Domain, ...]


ROLES = ("application", "comparison", "benchmark", "kinship")


def parse_queries(text: str) -> QuerySet:
    tables = tomllib.loads(text)

    def compile_pattern(pattern: str) -> re.Pattern[str]:
        for name, words in tables["lists"].items():
            pattern = pattern.replace("{" + name + "}", words)
        return re.compile(pattern.replace("[- ]", r"[-\s]").replace(" ?", r"\s*").replace(" ", r"\s+"))

    domains = []
    for domain_id, table in tables["domain"].items():
        queries = tuple(
            Query(
                id=q["id"],
                role=role,
                level=q["level"],
                pattern=compile_pattern(q["pattern"]),
                context=compile_pattern(q["context"]) if "context" in q else None,
                needs=tuple(q.get("needs", ())),
            )
            for role in ROLES
            for q in table.get(role, [])
        )
        domains.append(
            Domain(
                id=domain_id,
                strong=tuple(compile_pattern(p) for p in table["opportunity"]["strong"]),
                other=tuple(compile_pattern(p) for p in table["opportunity"]["other"]),
                loose=compile_pattern(table["loose"]),
                queries=queries,
                any_strong=re.compile(
                    "|".join(compile_pattern(p).pattern for p in table["opportunity"]["strong"])
                ),
            )
        )
    return QuerySet(attribution=re.compile(tables["attribution"]["pattern"]), domains=tuple(domains))


@dataclass(frozen=True, slots=True)
class Dialogue:
    """The lines of a title joined in one text, with the place where each line starts."""

    text: str
    starts: tuple[int, ...]


def make_dialogue(lines: Sequence[str]) -> Dialogue:
    starts, position = [], 0
    for line in lines:
        starts.append(position)
        position += len(line) + 1
    return Dialogue("\n".join(lines), tuple(starts))


def find_lines(pattern: re.Pattern[str], dialogue: Dialogue) -> tuple[int, ...]:
    """The lines where a match of the pattern starts, without repeats."""
    found = {bisect_right(dialogue.starts, m.start()) - 1 for m in pattern.finditer(dialogue.text)}
    return tuple(sorted(found))


def is_near(line: int, others: Sequence[int], window: int) -> bool:
    """Whether any of the sorted lines is at most `window` lines away."""
    i = bisect_left(others, line - window)
    return i < len(others) and others[i] <= line + window


def find_opportunities(domain: Domain, dialogue: Dialogue) -> tuple[int, ...]:
    """Lines with a strong term that have enough different terms of the setting within the window."""
    if not domain.any_strong.search(dialogue.text):
        return ()
    strong = [find_lines(p, dialogue) for p in domain.strong]
    other = [find_lines(p, dialogue) for p in domain.other]
    kept = set()
    for i, lines in enumerate(strong):
        rest = [*strong[:i], *strong[i + 1 :], *other]
        kept |= {
            line
            for line in lines
            if sum(is_near(line, r, OPPORTUNITY_WINDOW) for r in rest) >= OTHER_TERMS_NEEDED
        }
    return tuple(sorted(kept))


def find_hits(query: Query, dialogue: Dialogue) -> tuple[int, ...]:
    if query.needs and not any(word in dialogue.text for word in query.needs):
        return ()
    if query.context is not None and not query.context.search(dialogue.text):
        return ()
    lines = find_lines(query.pattern, dialogue)
    if query.context is None or not lines:
        return lines
    context = find_lines(query.context, dialogue)
    return tuple(line for line in lines if is_near(line, context, CONTEXT_WINDOW))


def make_search_dialogue(lines: Sequence[str]) -> Dialogue:
    return make_dialogue([line.lower().replace("’", "'") for line in lines])


def search_title(queries: QuerySet, lines: Sequence[str]) -> dict[str, dict[str, list[int]]]:
    """Per domain: the lines of the opportunity and of each query (`role:id`)."""
    dialogue = make_search_dialogue(lines)
    found = {}
    for domain in queries.domains:
        hits = {"opportunity": list(find_opportunities(domain, dialogue))}
        hits |= {f"{q.role}:{q.id}": list(find_hits(q, dialogue)) for q in domain.queries}
        found[domain.id] = {name: where for name, where in hits.items() if where}
    return found


def find_attribution(queries: QuerySet, lines: Sequence[str]) -> tuple[int, ...]:
    """Lines with a genetic word. Kept apart from the search: it never selects a title."""
    return find_lines(queries.attribution, make_dialogue(lines))


def get_lines_of_role(hits: Mapping[str, Sequence[int]], role: str) -> tuple[int, ...]:
    return tuple(
        sorted({line for name, where in hits.items() if name.startswith(f"{role}:") for line in where})
    )


# ---------------------------------------------------------------- estimates


def calc_wilson(n_yes: int, n_read: int) -> tuple[float, float]:
    """Wilson's 95% interval of a proportion."""
    if n_read == 0:
        message = "no reading, no interval"
        raise ValueError(message)
    share = n_yes / n_read
    z2 = Z95**2 / n_read
    middle = (share + z2 / 2) / (1 + z2)
    half = Z95 * math.sqrt(share * (1 - share) / n_read + z2 / (4 * n_read)) / (1 + z2)
    return max(0.0, middle - half), min(1.0, middle + half)


@dataclass(frozen=True, slots=True)
class Observation:
    """One title in an estimate: its cluster, its weight, and whether it counts above and below the line."""

    cluster: str
    weight: float
    numerator: bool
    denominator: bool


def calc_ratio(rows: Iterable[Observation]) -> float:
    above = below = 0.0
    for row in rows:
        below += row.weight * row.denominator
        above += row.weight * (row.numerator and row.denominator)
    return above / below if below else math.nan


def calc_cluster_interval(rows: Sequence[Observation], seed: int, n_draws: int = 1000) -> tuple[float, float]:
    """95% interval of the weighted ratio, drawing whole clusters again."""
    clusters: defaultdict[str, list[float]] = defaultdict(lambda: [0.0, 0.0])
    for row in rows:
        clusters[row.cluster][0] += row.weight * (row.numerator and row.denominator)
        clusters[row.cluster][1] += row.weight * row.denominator
    totals = [tuple(clusters[c]) for c in sorted(clusters)]
    generator = random.Random(seed)
    ratios = []
    for _ in range(n_draws):
        drawn = generator.choices(totals, k=len(totals))
        below = sum(d[1] for d in drawn)
        if below:
            ratios.append(sum(d[0] for d in drawn) / below)
    ratios.sort()
    return ratios[int(0.025 * len(ratios))], ratios[min(len(ratios) - 1, int(0.975 * len(ratios)))]
