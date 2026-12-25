"""What the panels of heroes and villains share (scientist_deeds, scientist_institutions, scientist_creation): the shares of how the
story shows a group of cases, one vote per work, and the bar that draws them."""

from collections import Counter
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from enum import StrEnum
from html import escape
from typing import Protocol

NA = "not_applicable"  # a case not judged in the coding


class Framing(StrEnum):
    """How the story shows them, in the order of the bar."""

    VILLAIN = "villain"
    AMBIVALENT = "ambivalent"
    NEUTRAL = "neutral"
    HERO = "hero"


class HasFraming(Protocol):
    """What a case needs to be counted: its work, its person and how the story shows them (`framing`, or
    `not_applicable`)."""

    @property
    def imdb_id(self) -> str: ...
    @property
    def participant(self) -> str: ...
    @property
    def framing(self) -> str: ...


@dataclass(frozen=True, slots=True, kw_only=True)
class Judged:
    """A case and how the story shows it (`framing`, or `not_applicable`)."""

    imdb_id: str
    participant: str
    framing: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Tally:
    """The cases of one bar: all of them, those judged in the coding, and of these the people, the works and
    the shares, one vote per work. No shares when no case is judged."""

    n_cases: int
    n_judged: int
    n_people: int
    n_works: int
    shares: frozendict[Framing, float]


def count_tally(cases: Sequence[HasFraming]) -> Tally:
    judged = [case for case in cases if case.framing != NA]
    cases_of_work = Counter(case.imdb_id for case in judged)
    votes = dict.fromkeys(Framing, 0.0)
    for case in judged:
        votes[Framing(case.framing)] += 1 / cases_of_work[case.imdb_id]
    n_works = len(cases_of_work)
    return Tally(
        n_cases=len(cases),
        n_judged=len(judged),
        n_people=len({(case.imdb_id, case.participant) for case in judged}),
        n_works=n_works,
        shares=frozendict({framing: vote / n_works for framing, vote in votes.items()} if n_works else {}),
    )


TALLY_COLUMNS = ("n_cases", "n_judged", "n_people", "n_works", *Framing)


def format_tally_cells(tally: Tally) -> tuple[str, ...]:
    """The cells of `TALLY_COLUMNS`; the shares with three decimals, `not_applicable` where no case is judged."""
    shares = [f"{tally.shares[framing]:.3f}" if tally.n_judged else NA for framing in Framing]
    return (*map(str, (tally.n_cases, tally.n_judged, tally.n_people, tally.n_works)), *shares)


# ---- drawing ----

FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
INK, MUTED, RULE = "#1d1f23", "#5c5e63", "#dcdcd8"
MIN_WORKS, FEW = 5, 15  # not drawn below the first, pale below the second; guessed, not measured
PALE = 0.45
# The colours of the portrayal figure (storyline_portrayal): negative, mixed, neutral, positive.
FRAMINGS = (
    (Framing.VILLAIN, "Villain", "#e34948"),
    (Framing.AMBIVALENT, "Ambivalent", "#eda100"),
    (Framing.NEUTRAL, "Neutral", "#8a8984"),
    (Framing.HERO, "Hero", "#008300"),
)


@dataclass(frozen=True, slots=True, kw_only=True)
class Style:
    size: int = 13
    colour: str = INK
    weight: int = 400
    anchor: str = "start"


PLAIN = Style()


@dataclass(frozen=True, slots=True, kw_only=True)
class Box:
    """Where a bar goes: its left and top, its width and height."""

    x: float
    y: float
    width: int
    height: int


def format_plural(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


def format_counted(tally: Tally) -> str:
    return (
        f"{format_plural(tally.n_judged, 'case', 'cases')}, {format_plural(tally.n_works, 'work', 'works')}"
    )


def format_text(x: float, y: float, words: str, style: Style = PLAIN) -> str:
    return (
        f"<text x='{x:.1f}' y='{y:.1f}' font-size='{style.size}' fill='{style.colour}' "
        f"font-weight='{style.weight}' text-anchor='{style.anchor}'>{escape(words)}</text>"
    )


def format_too_few(tally: Tally, x: float, y: float) -> str:
    """What stands in place of a bar of fewer than `MIN_WORKS` works."""
    words = f"too few ({format_counted(tally)})" if tally.n_judged else "none"
    return format_text(x, y, words, Style(size=12, colour=MUTED))


def format_segments(tally: Tally, box: Box, where: str) -> list[str]:
    """The bar's segments, pale when it has few works; `where` opens each one's tooltip."""
    parts = [f"<g opacity='{PALE if tally.n_works < FEW else 1}'>"]
    start = box.x
    for framing, label, colour in FRAMINGS:
        width = tally.shares[framing] * box.width
        if width:
            tip = escape(f"{where}: {label} {tally.shares[framing]:.0%} ({format_counted(tally)})")
            parts.append(
                f"<rect x='{start:.1f}' y='{box.y}' width='{max(width - 2, 0.5):.1f}' height='{box.height}' "
                f"fill='{colour}'><title>{tip}</title></rect>"
            )
        start += width
    return [*parts, "</g>"]


def format_head(title: str, note: str) -> list[str]:
    """The title, what a case is, the legend and, beside it, how the numbers are placed."""
    parts = [
        format_text(20, 32, title, Style(size=18, weight=600)),
        format_text(
            20,
            54,
            "Scientists and clinicians in films and series about genetics; a case is one of them in one storyline. "
            "Each bar adds up to 100%.",
            Style(colour=MUTED),
        ),
    ]
    x = 20
    for _, label, colour in FRAMINGS:
        parts.append(f"<rect x='{x}' y='72' width='13' height='13' rx='2' fill='{colour}'/>")
        parts.append(format_text(x + 19, 83, label))
        x += 40 + 8 * len(label)
    parts.append(
        format_text(x + 8, 83, f"{note} Pale: fewer than {FEW} works.", Style(size=12, colour=MUTED))
    )
    return parts


def format_svg(parts: Iterable[str], *, width: int, height: int) -> str:
    return (
        "\n".join(
            [
                f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' viewBox='0 0 {width} {height}' {FONT}>",
                f"<rect width='{width}' height='{height}' fill='#ffffff'/>",
                *parts,
                "</svg>",
            ]
        )
        + "\n"
    )
