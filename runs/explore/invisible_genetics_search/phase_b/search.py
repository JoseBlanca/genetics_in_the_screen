"""Pure functions of the R011 Phase B search. The frame, the file reading and the windows are Phase A's, unchanged."""

import re
import re._constants as sre  # ty: ignore[import-not-found]
import re._parser as sre_parser  # ty: ignore[import-not-found]  # the only way to see what a pattern requires
import tomllib
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from functools import cache

import retrieval as r

SETTING_FIRM = 4  # lines: 15 of 15 such settings were real among Phase A's readings, 67 of 105 at 1 line
FAMILIES = ("main", "police", "kinship", "coercion", "harm")
LEVELS = ("product", "application")


# ---------------------------------------------------------------- a quick test before each pattern

type Literals = frozenset[str]


def _pick(options: list[Literals]) -> Literals:
    """The most telling of several sets, each of which must be met; empty when none is known."""
    return max((o for o in options if o), key=lambda o: min(map(len, o)), default=frozenset())


def _collect(parsed: sre_parser.SubPattern) -> Literals:
    options: list[Literals] = []
    run = ""
    for op, value in parsed:
        if op is sre.LITERAL:
            run += chr(value)
            continue
        if run:
            options.append(frozenset((run,)))
        run = ""
        if op is sre.SUBPATTERN:
            options.append(_collect(value[3]))
        elif op is sre.BRANCH:
            branches = [_collect(branch) for branch in value[1]]
            options.append(frozenset().union(*branches) if all(branches) else frozenset())
        elif op is sre.MAX_REPEAT and value[0] >= 1:
            options.append(_collect(value[2]))
    if run:
        options.append(frozenset((run,)))
    return _pick(options)


@cache
def get_literals(pattern: str) -> tuple[str, ...]:
    """Pieces of text of which any match of the pattern holds at least one; () when none is certain."""
    return tuple(sorted(_collect(sre_parser.parse(pattern))))


def may_match(pattern: re.Pattern[str], text: str) -> bool:
    literals = get_literals(pattern.pattern)
    return not literals or any(piece in text for piece in literals)


def find_lines(pattern: re.Pattern[str], dialogue: r.Dialogue) -> tuple[int, ...]:
    return r.find_lines(pattern, dialogue) if may_match(pattern, dialogue.text) else ()


# ---------------------------------------------------------------- queries


@dataclass(frozen=True, slots=True, kw_only=True)
class Query:
    id: str
    group: str  # the application of a query, the setting of a comparison
    level: str  # product or application; "comparison" for a comparison
    genetic_word: bool  # the pattern itself needs a genetic word
    pattern: re.Pattern[str]
    context: re.Pattern[str] | None
    exclude: re.Pattern[str] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class Application:
    id: str
    family: str
    setting: str  # "none" when it has no setting of its own
    eg_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True, kw_only=True)
class QuerySet:
    attribution: re.Pattern[str]
    settings: tuple[r.Domain, ...]
    applications: Mapping[str, Application]
    queries: tuple[Query, ...]
    comparisons: tuple[Query, ...]


def parse_queries(text: str) -> QuerySet:
    tables = tomllib.loads(text)

    def compile_pattern(pattern: str) -> re.Pattern[str]:
        for name, words in tables["lists"].items():
            pattern = pattern.replace("{" + name + "}", words)
        return re.compile(pattern.replace("[- ]", r"[-\s]").replace(" ?", r"\s*").replace(" ", r"\s+"))

    def make_query(row: Mapping[str, str], group: str, level: str) -> Query:
        return Query(
            id=row["id"],
            group=group,
            level=level,
            genetic_word=row.get("genetic_word", "no") == "yes",
            pattern=compile_pattern(row["pattern"]),
            context=compile_pattern(row["context"]) if "context" in row else None,
            exclude=compile_pattern(row["exclude"]) if "exclude" in row else None,
        )

    settings = tuple(
        r.Domain(
            id=name,
            strong=tuple(compile_pattern(p) for p in table["strong"]),
            other=tuple(compile_pattern(p) for p in table["other"]),
            loose=re.compile(r"(?!)"),
            queries=(),
            any_strong=re.compile("|".join(compile_pattern(p).pattern for p in table["strong"])),
        )
        for name, table in tables["setting"].items()
    )
    applications = {
        name: Application(id=name, family=t["family"], setting=t["setting"], eg_ids=tuple(t["eg_ids"]))
        for name, t in tables["application"].items()
    }
    known = {s.id for s in settings}
    bad = [
        a.id for a in applications.values() if a.family not in FAMILIES or a.setting not in {*known, "none"}
    ]
    bad += [
        q["id"] for q in tables["query"] if q["application"] not in applications or q["level"] not in LEVELS
    ]
    bad += [q["id"] for q in tables["comparison"] if q["setting"] not in known]
    if bad:
        message = f"unknown family, setting, application or level: {bad}"
        raise ValueError(message)
    return QuerySet(
        attribution=re.compile(tables["attribution"]["pattern"]),
        settings=settings,
        applications=applications,
        queries=tuple(make_query(q, q["application"], q["level"]) for q in tables["query"]),
        comparisons=tuple(make_query(q, q["setting"], "comparison") for q in tables["comparison"]),
    )


def find_hits(query: Query, dialogue: r.Dialogue) -> tuple[int, ...]:
    """Lines with the pattern, near its context, that do not hold an excluded phrase."""
    if not may_match(query.pattern, dialogue.text):
        return ()
    if query.context is not None and not may_match(query.context, dialogue.text):
        return ()
    lines = find_lines(query.pattern, dialogue)
    if lines and query.context is not None:
        context = find_lines(query.context, dialogue)
        lines = tuple(line for line in lines if r.is_near(line, context, r.CONTEXT_WINDOW))
    if lines and query.exclude is not None:
        excluded = set(find_lines(query.exclude, dialogue))
        lines = tuple(line for line in lines if line not in excluded)
    return lines


def find_setting(setting: r.Domain, dialogue: r.Dialogue) -> tuple[int, ...]:
    """Phase A's rule for a setting: a strong term with enough different terms of the setting near it."""
    strong = [find_lines(p, dialogue) for p in setting.strong]
    if not any(strong):
        return ()
    other = [find_lines(p, dialogue) for p in setting.other]
    kept = set()
    for i, lines in enumerate(strong):
        rest = [*strong[:i], *strong[i + 1 :], *other]
        kept |= {
            line
            for line in lines
            if sum(r.is_near(line, found, r.OPPORTUNITY_WINDOW) for found in rest) >= r.OTHER_TERMS_NEEDED
        }
    return tuple(sorted(kept))


@dataclass(frozen=True, slots=True, kw_only=True)
class Result:
    hits: dict[str, list[int]]  # query: lines
    comparisons: dict[str, list[int]]
    settings: dict[str, list[int]]
    attribution: list[int]


def search_title(queries: QuerySet, lines: Sequence[str]) -> Result:
    dialogue = r.make_search_dialogue(lines)
    hits = {q.id: list(find_hits(q, dialogue)) for q in queries.queries}
    comparisons = {q.id: list(find_hits(q, dialogue)) for q in queries.comparisons}
    settings = {s.id: list(find_setting(s, dialogue)) for s in queries.settings}
    return Result(
        hits={k: v for k, v in hits.items() if v},
        comparisons={k: v for k, v in comparisons.items() if v},
        settings={k: v for k, v in settings.items() if v},
        attribution=list(r.find_lines(queries.attribution, r.make_dialogue(lines))),
    )


@dataclass(frozen=True, slots=True, kw_only=True)
class Visibility:
    """What the words of one title establish for one application. The three can be true together."""

    product: bool  # any query of the application, product or practice
    application: bool  # a query of an identifiable genetic practice that needs no genetic word
    named: bool  # one of the two above, with a genetic word within the attribution window
    by_genetic_word: bool  # found by a query that needs a genetic word: outside the naming comparison


def rate_visibility(
    queries: QuerySet, application: str, hits: Mapping[str, Sequence[int]], attribution: Sequence[int]
) -> Visibility:
    mine = [q for q in queries.queries if q.group == application and q.id in hits]
    plain = [q for q in mine if not q.genetic_word]
    return Visibility(
        product=bool(plain),
        application=any(q.level == "application" for q in plain),
        named=any(r.is_near(line, attribution, r.ATTRIBUTION_MAIN) for q in plain for line in hits[q.id]),
        by_genetic_word=len(mine) > len(plain),
    )
