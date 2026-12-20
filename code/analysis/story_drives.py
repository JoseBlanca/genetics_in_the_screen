"""What drives the stories: the conflicts at stake and the motives of those who act.

Reads `works.csv`, `conflicts.csv`, `actions.csv` and `participants.csv` in `results/codings/`, and
writes to `results/story_drives/`:

- `conflicts.svg`, `conflict_counts.csv`: the works with each conflict, central or not;
- `family_counts.csv`: the works with any violation, any tension and any question of who we are;
- `motives.svg`, `motive_counts.csv`: the works where each motive appears, in four sets of acts
  (see `Scope`).

The unit is the work, one count per conflict or motive however many times it has it. Only works
coded in full are counted (tags-only works are coded for little but nature and nurture). A work has
several conflicts and motives, so the counts add up to more than the works.

Run: uv run code/analysis/story_drives.py [--codings DIR] [--out DIR]
"""

import argparse
import csv
import json
from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from html import escape
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]


class Track(StrEnum):
    FULL = "full"
    TAGS_ONLY = "tags_only"


class WorkType(StrEnum):
    FILM = "film"
    SERIES = "series"
    EPISODE = "episode"


class Centrality(StrEnum):
    CENTRAL = "central"
    SECONDARY = "secondary"


class Family(StrEnum):
    """Three groups made from the four families of docs/theory/6_tensions_and_violations.md, §1.2:
    violations (moral or by nature), tensions (moral, or between ways of knowing), and accounts."""

    VIOLATION = "violation"
    TENSION = "tension"
    QUESTION = "question"


FAMILY_LABELS = {
    Family.VIOLATION: "Violations: a good is harmed, and nothing the story grants justifies it",
    Family.TENSION: "Tensions: two sides collide, and the story grants both",
    Family.QUESTION: "Questions of who we are",
}

# The codes of the conflicts sheet (docs/agent_docs/sheets/B/conflicts.md, §5), in plain words.
CONFLICTS = {
    "MV-welfare": (Family.VIOLATION, "Harm to life or welfare"),
    "MV-dignity": (Family.VIOLATION, "Using someone as a thing"),
    "MV-freedom": (Family.VIOLATION, "Taking away freedom"),
    "MV-knowledge": (Family.VIOLATION, "Lies and cover-ups"),
    "MV-received_order": (Family.VIOLATION, "Breaking the received order (playing God)"),
    "MV-belonging": (Family.VIOLATION, "Betraying or abandoning one's own"),
    "MV-possession": (Family.VIOLATION, "Theft or sabotage"),
    "MV-security": (Family.VIOLATION, "Threatening safety or peace"),
    "MV-esteem": (Family.VIOLATION, "Humiliation or discrimination"),
    "MV-integrity": (Family.VIOLATION, "Betraying one's own standards"),
    "MV-cleanliness": (Family.VIOLATION, "Defilement"),
    "NV": (Family.VIOLATION, "Harm by nature (disease, heredity, death)"),
    "MT-A1": (Family.TENSION, "The received order / making or changing life"),
    "MT-A2": (Family.TENSION, "What is better veiled / knowing"),
    "MT-B1": (Family.TENSION, "Outsiders / my own people"),
    "MT-B2": (Family.TENSION, "One person / another"),
    "MT-B3": (Family.TENSION, "The few / the many"),
    "MT-C1": (Family.TENSION, "A being's dignity / its use"),
    "MT-D1": (Family.TENSION, "Others' good / my own"),
    "MT-D2": (Family.TENSION, "Protecting me / my freedom"),
    "MT-D3": (Family.TENSION, "My family / my own life"),
    "MT-D4": (Family.TENSION, "The received order / living otherwise"),
    "MT-E3": (Family.TENSION, "Punishment / mercy"),
    "WK": (Family.TENSION, "Two ways of knowing"),
    "AC-H1": (Family.QUESTION, "What makes us what we are?"),
    "AC-G1": (Family.QUESTION, "A person or a thing?"),
    "AC-G2": (Family.QUESTION, "The same person or another?"),
}


class Motive(StrEnum):
    """The sheet's motives (docs/agent_docs/sheets/facts.md, §5.8)."""

    OBLIGATION = "obligation"
    LOVE = "love"
    BELIEF = "belief"
    ORDERS = "orders"
    AMBITION = "ambition"
    SELF_PRESERVATION = "self_preservation"
    WEALTH = "wealth"
    CURIOSITY = "curiosity"
    POWER = "power"
    COMPASSION = "compassion"
    REDRESS = "redress"
    CONSCIENCE = "conscience"
    REPUTATION = "reputation"
    JEALOUSY = "jealousy"
    CRUELTY = "cruelty"
    LIBERTY = "liberty"
    PLEASURE = "pleasure"
    DRIVE = "drive"


class NotStated(StrEnum):
    NOT_STATED = "not_stated"


NOT_APPLICABLE = "not_applicable"  # no motive to ask for: a pathogen, parents passing on a variant
MOTIVE_LABELS = {
    Motive.OBLIGATION: "Professional duty",
    Motive.LOVE: "Love",
    Motive.BELIEF: "Belief",
    Motive.ORDERS: "Following orders",
    Motive.AMBITION: "Ambition",
    Motive.SELF_PRESERVATION: "Self-preservation",
    Motive.WEALTH: "Wealth",
    Motive.CURIOSITY: "Curiosity",
    Motive.POWER: "Power",
    Motive.COMPASSION: "Compassion",
    Motive.REDRESS: "Revenge or redress",
    Motive.CONSCIENCE: "Conscience",
    Motive.REPUTATION: "Reputation",
    Motive.JEALOUSY: "Jealousy",
    Motive.CRUELTY: "Cruelty",
    Motive.LIBERTY: "Freedom",
    Motive.PLEASURE: "Pleasure",
    Motive.DRIVE: "Instinct (creatures)",
}


class Role(StrEnum):
    PROTAGONIST = "protagonist"
    ANTAGONIST = "antagonist"
    SUPPORTING = "supporting"
    MINOR = "minor"
    NOT_APPLICABLE = "not_applicable"


class Act(StrEnum):
    """The sheet's acts (docs/agent_docs/sheets/facts.md, §5.1)."""

    CREATE = "create"
    TRANSMIT = "transmit"
    PREVENT = "prevent"
    MODIFY = "modify"
    DAMAGE = "damage"
    CARE = "care"
    DISCOVER = "discover"
    REVEAL = "reveal"
    CONCEAL = "conceal"
    SUBSTITUTE = "substitute"
    ARGUE = "argue"
    USE = "use"
    CONFINE = "confine"
    FREE = "free"
    RULE = "rule"
    RAISE = "raise"
    ACCEPT = "accept"
    REJECT = "reject"
    HALT = "halt"


class Scope(StrEnum):
    """The acts whose motives are counted."""

    GENETIC = "genetic_acts"  # as the sheet has them, tests and the telling of genetic facts included
    MAKING = "making_or_altering"  # genetic acts that begin a being or change a genome
    PROTAGONIST = "all_acts_of_protagonists"
    ANTAGONIST = "all_acts_of_antagonists"


SCOPE_LABELS = {
    Scope.GENETIC: ("All genetic acts", "by anyone"),
    Scope.MAKING: ("Making or altering", "a being or genome"),
    Scope.PROTAGONIST: ("Protagonists", "all their acts"),
    Scope.ANTAGONIST: ("Antagonists", "all their acts"),
}
# The acts that are genetic in themselves (facts sheet, §5.4): not the tests, confinements or killings
# that are genetic by their subject.
MAKING_ACTS = frozenset({Act.CREATE, Act.MODIFY, Act.TRANSMIT})
# `agents` values that are no participant. `contested` is followed by the candidates: the act counts for
# a role only when all of them have it.
CONTESTED = "contested"
NO_AGENT = frozenset({"not_stated", "none", "the_work"})

type ParticipantKey = tuple[str, str]  # imdb_id, participant id


@dataclass(frozen=True, slots=True)
class Work:
    track: Track
    type: WorkType


@dataclass(frozen=True, slots=True, kw_only=True)
class FamilyCount:
    n_central: int
    n_any: int
    n_central_not_series: int


@dataclass(frozen=True, slots=True, kw_only=True)
class ConflictCount:
    code: str
    family: Family
    label: str
    n_central: int
    n_any: int
    n_central_not_series: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Action:
    imdb_id: str
    unit: str
    act: Act
    genetic: bool
    motives: tuple[Motive | NotStated, ...]
    agents: tuple[str, ...]
    where: str


@dataclass(frozen=True, slots=True, kw_only=True)
class MotiveCounts:
    n_works: frozendict[Motive, int]
    n_works_not_series: frozendict[Motive, int]
    n_with_acts: int  # works with an act of the scope that could have a motive
    n_with_acts_not_series: int
    n_never_stated: int  # of them, those where no such act has its motive stated
    n_acts: int
    n_acts_not_stated: int


def _read_table(path: Path, columns: Sequence[str]) -> pd.DataFrame:
    table = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in columns if column not in table.columns]
    if missing:
        message = f"{path}: missing columns {missing}"
        raise ValueError(message)
    if table.empty:
        message = f"{path}: no rows"
        raise ValueError(message)
    return table[list(columns)]


def _parse[T: StrEnum](kind: type[T], text: str, where: str) -> T:
    try:
        return kind(text)
    except ValueError as err:
        message = f"{where}: unknown {kind.__name__.lower()} {text!r}"
        raise ValueError(message) from err


def read_works(path: Path) -> frozendict[str, Work]:
    works: dict[str, Work] = {}
    table = _read_table(path, ("imdb_id", "track", "type"))
    for number, (imdb_id, track, kind) in enumerate(table.itertuples(index=False, name=None), start=2):
        where = f"{path}, row {number}"
        if imdb_id in works:
            message = f"{where}: work {imdb_id} listed twice"
            raise ValueError(message)
        works[imdb_id] = Work(_parse(Track, track, where), _parse(WorkType, kind, where))
    return frozendict(works)


def read_conflicts(path: Path) -> tuple[tuple[str, str, Centrality], ...]:
    """(imdb_id, code, centrality) of each entry."""
    entries: list[tuple[str, str, Centrality]] = []
    table = _read_table(path, ("imdb_id", "code", "centrality"))
    for number, (imdb_id, code, centrality) in enumerate(table.itertuples(index=False, name=None), start=2):
        where = f"{path}, row {number}"
        if code not in CONFLICTS:
            message = f"{where}: unknown conflict code {code!r}"
            raise ValueError(message)
        entries.append((str(imdb_id), str(code), _parse(Centrality, centrality, where)))
    return tuple(entries)


def _parse_motives(text: str, where: str) -> tuple[Motive | NotStated, ...]:
    if text == NotStated.NOT_STATED:
        return (NotStated.NOT_STATED,)
    if NotStated.NOT_STATED in text.split("|"):
        message = f"{where}: not_stated beside a motive: {text!r}"
        raise ValueError(message)
    return tuple(_parse(Motive, value, where) for value in text.split("|"))


def read_actions(path: Path) -> tuple[Action, ...]:
    """The acts that could have a motive; those with `not_applicable` (acts of no will) are skipped."""
    actions = []
    table = _read_table(path, ("imdb_id", "unit", "act", "genetic", "motive", "agents"))
    for number, row in enumerate(table.itertuples(index=False, name=None), start=2):
        imdb_id, unit, act, genetic, motive, agents = row
        where = f"{path}, row {number}"
        if genetic not in {"yes", "no"}:
            message = f"{where}: unknown genetic {genetic!r}"
            raise ValueError(message)
        if motive == NOT_APPLICABLE:
            continue
        actions.append(
            Action(
                imdb_id=imdb_id,
                unit=unit,
                act=_parse(Act, act, where),
                genetic=genetic == "yes",
                motives=_parse_motives(motive, where),
                agents=tuple(agents.split("|")),
                where=where,
            )
        )
    return tuple(actions)


def read_roles(path: Path) -> frozendict[ParticipantKey, Role | frozendict[str, Role]]:
    """Each participant's role: one, or one per storyline of a series."""
    roles: dict[ParticipantKey, Role | frozendict[str, Role]] = {}
    table = _read_table(path, ("imdb_id", "id", "narrative_role"))
    for number, (imdb_id, participant, text) in enumerate(table.itertuples(index=False, name=None), start=2):
        where = f"{path}, row {number}"
        if (imdb_id, participant) in roles:
            message = f"{where}: participant {participant} of {imdb_id} listed twice"
            raise ValueError(message)
        if text.startswith("{"):
            by_unit = [json.loads(part) for part in text.split("|")]
            roles[imdb_id, participant] = frozendict(
                {item["unit"]: _parse(Role, item["value"], where) for item in by_unit}
            )
        else:
            roles[imdb_id, participant] = _parse(Role, text, where)
    return frozendict(roles)


def _check_known(imdb_ids: Iterable[str], works: Mapping[str, Work], path: Path) -> None:
    unknown = sorted(set(imdb_ids) - set(works))
    if unknown:
        message = f"{path}: works not in works.csv: {unknown}"
        raise ValueError(message)


def _count_not_series(imdb_ids: Iterable[str], works: Mapping[str, Work]) -> int:
    return sum(works[imdb_id].type != WorkType.SERIES for imdb_id in imdb_ids)


def _find_works_by_code(
    entries: Iterable[tuple[str, str, Centrality]], works: Mapping[str, Work]
) -> tuple[frozendict[str, frozenset[str]], frozendict[str, frozenset[str]]]:
    """The works coded in full with each code: where it is central, and where it is there at all."""
    central: dict[str, set[str]] = {code: set() for code in CONFLICTS}
    present: dict[str, set[str]] = {code: set() for code in CONFLICTS}
    for imdb_id, code, centrality in entries:
        if works[imdb_id].track != Track.FULL:
            continue
        present[code].add(imdb_id)
        if centrality == Centrality.CENTRAL:
            central[code].add(imdb_id)
    return (
        frozendict({code: frozenset(imdb_ids) for code, imdb_ids in central.items()}),
        frozendict({code: frozenset(imdb_ids) for code, imdb_ids in present.items()}),
    )


def count_conflicts(
    entries: Iterable[tuple[str, str, Centrality]], works: Mapping[str, Work]
) -> tuple[ConflictCount, ...]:
    """The works coded in full with each conflict, by family, the commonest first."""
    central, present = _find_works_by_code(entries, works)
    counts = [
        ConflictCount(
            code=code,
            family=family,
            label=label,
            n_central=len(central[code]),
            n_any=len(present[code]),
            n_central_not_series=_count_not_series(central[code], works),
        )
        for code, (family, label) in CONFLICTS.items()
    ]
    order = list(Family)
    return tuple(sorted(counts, key=lambda c: (order.index(c.family), -c.n_central, -c.n_any, c.code)))


def count_families(
    entries: Iterable[tuple[str, str, Centrality]], works: Mapping[str, Work]
) -> frozendict[Family, FamilyCount]:
    """The works with a central conflict of each family, and with any."""
    central, present = _find_works_by_code(entries, works)
    counts = {}
    for family in Family:
        codes = [code for code, (code_family, _) in CONFLICTS.items() if code_family == family]
        family_central = frozenset[str]().union(*(central[code] for code in codes))
        counts[family] = FamilyCount(
            n_central=len(family_central),
            n_any=len(frozenset[str]().union(*(present[code] for code in codes))),
            n_central_not_series=_count_not_series(family_central, works),
        )
    return frozendict(counts)


def _get_role(action: Action, agent: str, roles: Mapping[ParticipantKey, Role | Mapping[str, Role]]) -> Role:
    """The agent's role in the act's storyline."""
    if (action.imdb_id, agent) not in roles:
        message = f"{action.where}: agent {agent!r} of {action.imdb_id} is not among the participants"
        raise ValueError(message)
    role = roles[action.imdb_id, agent]
    if isinstance(role, Role):
        return role
    if action.unit not in role:
        message = f"{action.where}: agent {agent!r} has no role in storyline {action.unit!r}"
        raise ValueError(message)
    return role[action.unit]


def _find_agent_roles(
    action: Action, roles: Mapping[ParticipantKey, Role | Mapping[str, Role]]
) -> frozenset[Role]:
    """The roles of the act's agents. When the story disputes who did it, the role all the candidates
    share, or none."""
    agents = [agent for agent in action.agents if agent != CONTESTED]
    found = frozenset(_get_role(action, agent, roles) for agent in agents if agent not in NO_AGENT)
    disputed = CONTESTED in action.agents
    if disputed and (len(found) > 1 or any(agent in NO_AGENT for agent in agents)):
        return frozenset()
    return found


def _find_scopes(
    action: Action, roles: Mapping[ParticipantKey, Role | Mapping[str, Role]]
) -> tuple[Scope, ...]:
    agent_roles = _find_agent_roles(action, roles)
    belongs = {
        Scope.GENETIC: action.genetic,
        Scope.MAKING: action.genetic and action.act in MAKING_ACTS,
        Scope.PROTAGONIST: Role.PROTAGONIST in agent_roles,
        Scope.ANTAGONIST: Role.ANTAGONIST in agent_roles,
    }
    return tuple(scope for scope in Scope if belongs[scope])


def count_motives(
    actions: Iterable[Action],
    roles: Mapping[ParticipantKey, Role | Mapping[str, Role]],
    works: Mapping[str, Work],
) -> frozendict[Scope, MotiveCounts]:
    """The works coded in full where each motive appears, in the acts of each scope."""
    in_scope: defaultdict[Scope, list[Action]] = defaultdict(list)
    for action in actions:
        if works[action.imdb_id].track != Track.FULL:
            continue
        for scope in _find_scopes(action, roles):
            in_scope[scope].append(action)
    return frozendict({scope: _summarise_acts(in_scope[scope], works) for scope in Scope})


def _summarise_acts(actions: Sequence[Action], works: Mapping[str, Work]) -> MotiveCounts:
    with_acts = {action.imdb_id for action in actions}
    with_motive = {
        motive: {action.imdb_id for action in actions if motive in action.motives} for motive in Motive
    }
    return MotiveCounts(
        n_works=frozendict({m: len(imdb_ids) for m, imdb_ids in with_motive.items()}),
        n_works_not_series=frozendict({m: _count_not_series(ids, works) for m, ids in with_motive.items()}),
        n_with_acts=len(with_acts),
        n_with_acts_not_series=_count_not_series(with_acts, works),
        n_never_stated=len(with_acts - set[str]().union(*with_motive.values())),
        n_acts=len(actions),
        n_acts_not_stated=sum(NotStated.NOT_STATED in action.motives for action in actions),
    )


# One hue, dark for central and light for the rest: the blue of the dataviz reference palette.
_DARK = "#257de0"
_LIGHT = "#b5d3f5"
_INK = "#1d1f23"
_INK_SECONDARY = "#5c5e63"
_AXIS = "#c9cacd"
_ROW = 24
_BAR = 14
_MARGIN = 20
_WIDTH = 860
_LABEL_END = 320  # the labels end here, and the bars start
_CONFLICT_BAR_MAX = 400
_PANEL_STEP = 165
_PANEL_BAR_MAX = 120
_MOTIVE_LABEL_END = 190


def _text(x: float, y: float, content: str, *, size: int = 13, style: str = "") -> str:
    return f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' {style or f"fill='{_INK}'"}>{escape(content)}</text>"


_SECONDARY = f"fill='{_INK_SECONDARY}'"
_BOLD = f"fill='{_INK}' font-weight='600'"
_RIGHT = f"fill='{_INK}' text-anchor='end'"


def _bar(*, x: float, y: float, width: float, colour: str, row: str, part: str, tip: str) -> str:
    return (
        f"<rect data-row='{row}' data-part='{part}' x='{x}' y='{y:.1f}' width='{width:.2f}' "
        f"height='{_BAR}' rx='2' fill='{colour}'><title>{escape(tip)}</title></rect>"
    )


def _format_svg(parts: Sequence[str], height: float) -> str:
    head = (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{_WIDTH}' height='{height:.0f}' "
        f"viewBox='0 0 {_WIDTH} {height:.0f}' font-family='Helvetica, Arial, sans-serif'>"
    )
    return "\n".join(
        [head, f"<rect width='{_WIDTH}' height='{height:.0f}' fill='#ffffff'/>", *parts, "</svg>\n"]
    )


def format_conflicts_svg(counts: Sequence[ConflictCount], n_works: int) -> str:
    """Bars of the works with each conflict, dark where it is central. Conflicts in no work are not
    drawn (they are in the table)."""
    scale = _CONFLICT_BAR_MAX / max(count.n_any for count in counts)
    key_y = 84
    parts = [
        _text(_MARGIN, 32, "What is at stake in the stories", size=18, style=_BOLD),
        _text(
            _MARGIN,
            55,
            f"Works with each conflict, of {n_works} coded in full; a work can have several",
            style=_SECONDARY,
        ),
        f"<rect x='{_MARGIN}' y='{key_y - 11}' width='14' height='14' rx='2' fill='{_DARK}'/>",
        _text(_MARGIN + 20, key_y, "central to the story", style=_SECONDARY),
        f"<rect x='{_MARGIN + 160}' y='{key_y - 11}' width='14' height='14' rx='2' fill='{_LIGHT}'/>",
        _text(_MARGIN + 180, key_y, "only secondary", style=_SECONDARY),
        _text(_WIDTH - 68, key_y, "central", size=12, style=f"{_SECONDARY} text-anchor='end'"),
        _text(_WIDTH - _MARGIN, key_y, "in all", size=12, style=f"{_SECONDARY} text-anchor='end'"),
    ]
    y = 96.0
    for family in Family:
        y += 26
        parts.append(_text(_MARGIN, y, FAMILY_LABELS[family], size=14, style=_BOLD))
        y += 8
        top = y
        for count in counts:
            if count.family != family or not count.n_any:
                continue
            middle = y + _ROW / 2 + 4.5
            tip = f"{count.label}: central in {count.n_central}, present in {count.n_any}"
            bar_y = y + (_ROW - _BAR) / 2
            parts += [
                _text(_LABEL_END - 10, middle, count.label, style=_RIGHT),
                _bar(
                    x=_LABEL_END,
                    y=bar_y,
                    width=count.n_any * scale,
                    colour=_LIGHT,
                    row=count.code,
                    part="any",
                    tip=tip,
                ),
                _bar(
                    x=_LABEL_END,
                    y=bar_y,
                    width=count.n_central * scale,
                    colour=_DARK,
                    row=count.code,
                    part="central",
                    tip=tip,
                ),
                _text(_WIDTH - 68, middle, str(count.n_central), style=f"{_RIGHT} font-weight='600'"),
                _text(_WIDTH - _MARGIN, middle, str(count.n_any), style=_RIGHT),
            ]
            y += _ROW
        parts.append(
            f"<line x1='{_LABEL_END}' y1='{top:.0f}' x2='{_LABEL_END}' y2='{y:.0f}' stroke='{_AXIS}'/>"
        )
    parts.append(
        _text(
            _MARGIN,
            y + 30,
            "Pilot, coded by agents. A series counts once, with the conflicts of all its storylines, so it tends to have more.",
            size=12,
            style=_SECONDARY,
        )
    )
    return _format_svg(parts, y + 48)


def _sort_motives(counts: MotiveCounts) -> tuple[Motive, ...]:
    return tuple(sorted(Motive, key=lambda motive: (-counts.n_works[motive], MOTIVE_LABELS[motive])))


def format_motives_svg(counts: Mapping[Scope, MotiveCounts]) -> str:
    """One panel per scope of SCOPE_LABELS, the motives in the order of the genetic acts; the bars are
    shares of the works with such acts, and the numbers count works."""
    motives = [
        m for m in _sort_motives(counts[Scope.GENETIC]) if any(counts[s].n_works[m] for s in SCOPE_LABELS)
    ]
    shares = {
        (scope, m): counts[scope].n_works[m] / counts[scope].n_with_acts
        for scope in SCOPE_LABELS
        for m in motives
    }
    scale = _PANEL_BAR_MAX / max(shares.values())
    top = 136
    bottom = top + _ROW * len(motives)
    parts = [
        _text(_MARGIN, 32, "Why the characters act", size=18, style=_BOLD),
        _text(
            _MARGIN,
            55,
            "Works where each motive is stated at least once. Bars: share of the works with such acts; numbers: works",
            style=_SECONDARY,
        ),
    ]
    for column, (scope, (label, acts)) in enumerate(SCOPE_LABELS.items()):
        x = _MOTIVE_LABEL_END + column * _PANEL_STEP
        parts += [
            _text(x, 96, label, size=14, style=_BOLD),
            _text(x, 115, f"{acts}; {counts[scope].n_with_acts} works", size=12, style=_SECONDARY),
            f"<line x1='{x}' y1='{top - 4}' x2='{x}' y2='{bottom}' stroke='{_AXIS}'/>",
        ]
        for index, motive in enumerate(motives):
            y = top + index * _ROW
            n_works, width = counts[scope].n_works[motive], shares[scope, motive] * scale
            tip = f"{MOTIVE_LABELS[motive]}: {n_works} works ({shares[scope, motive]:.0%})"
            parts += [
                _bar(
                    x=x, y=y + (_ROW - _BAR) / 2, width=width, colour=_DARK, row=motive, part=scope, tip=tip
                ),
                _text(x + width + 6, y + _ROW / 2 + 4.5, str(n_works), size=12),
            ]
        parts.append(
            _text(
                x,
                bottom + 22,
                f"not stated: {counts[scope].n_acts_not_stated / counts[scope].n_acts:.0%} of acts",
                size=12,
                style=_SECONDARY,
            )
        )
    parts += [
        _text(
            _MOTIVE_LABEL_END - 10, top + index * _ROW + _ROW / 2 + 4.5, MOTIVE_LABELS[motive], style=_RIGHT
        )
        for index, motive in enumerate(motives)
    ]
    parts.append(
        _text(
            _MARGIN,
            bottom + 52,
            "Pilot, coded by agents. The counts are minimums: many motives are not stated. Genetic acts include tests, telling, confining, killing.",
            size=12,
            style=_SECONDARY,
        )
    )
    return _format_svg(parts, bottom + 70)


def _write_rows(path: Path, header: Sequence[str], rows: Iterable[Sequence[object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def _write_conflicts(path: Path, counts: Iterable[ConflictCount], n_works: int, n_not_series: int) -> None:
    header = "family,code,label,n_central,share_central,n_any,share_any,n_central_not_series,n_works,n_works_not_series"
    rows = (
        (
            *(c.family, c.code, c.label, c.n_central, f"{c.n_central / n_works:.3f}", c.n_any),
            *(f"{c.n_any / n_works:.3f}", c.n_central_not_series, n_works, n_not_series),
        )
        for c in counts
    )
    _write_rows(path, header.split(","), rows)


def _write_motives(path: Path, counts: Mapping[Scope, MotiveCounts]) -> None:
    header = (
        *("acts", "motive", "n_works", "n_works_not_series", "n_works_with_acts"),
        *("n_works_with_acts_not_series", "n_works_never_stated", "n_acts", "n_acts_not_stated"),
    )
    rows = (
        (
            *(scope, motive, c.n_works[motive], c.n_works_not_series[motive], c.n_with_acts),
            *(c.n_with_acts_not_series, c.n_never_stated, c.n_acts, c.n_acts_not_stated),
        )
        for scope, c in counts.items()
        for motive in _sort_motives(c)
    )
    _write_rows(path, header, rows)


def run(codings: Path, out: Path) -> None:
    """Read the tables, count, and write the results."""
    works = read_works(codings / "works.csv")
    entries = read_conflicts(codings / "conflicts.csv")
    _check_known((imdb_id for imdb_id, _, _ in entries), works, codings / "conflicts.csv")
    actions = read_actions(codings / "actions.csv")
    _check_known((action.imdb_id for action in actions), works, codings / "actions.csv")
    motives = count_motives(actions, read_roles(codings / "participants.csv"), works)
    conflicts = count_conflicts(entries, works)
    families = count_families(entries, works)
    full = [imdb_id for imdb_id, work in works.items() if work.track == Track.FULL]
    n_works, n_not_series = len(full), _count_not_series(full, works)
    out.mkdir(parents=True, exist_ok=True)
    _write_conflicts(out / "conflict_counts.csv", conflicts, n_works, n_not_series)
    _write_rows(
        out / "family_counts.csv",
        ("family", "n_central", "n_any", "n_central_not_series", "n_works", "n_works_not_series"),
        (
            (family, c.n_central, c.n_any, c.n_central_not_series, n_works, n_not_series)
            for family, c in families.items()
        ),
    )
    _write_motives(out / "motive_counts.csv", motives)
    (out / "conflicts.svg").write_text(format_conflicts_svg(conflicts, n_works), encoding="utf-8")
    (out / "motives.svg").write_text(format_motives_svg(motives), encoding="utf-8")
    print(f"{n_works} works coded in full; {len(works) - n_works} tags-only works left out")


def main() -> None:
    parser = argparse.ArgumentParser(description="Count the conflicts and the motives of the coded works.")
    parser.add_argument("--codings", type=Path, default=ROOT / "results" / "codings")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "story_drives")
    args = parser.parse_args()
    run(args.codings, args.out)


if __name__ == "__main__":
    main()
