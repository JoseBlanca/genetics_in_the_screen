"""The storyline split step: the check of a splitter's file, the comparison of the two splitters,
and the settled storylines as the later prompts list them.

Decided by the curator (2026-12-21; `runs/codification/pending_problems.md`, "Storylines"): after
enrichment, two agents split each series into storylines blind, from the enrichment's table "The
genetic stories"; a script compares; an independent agent settles the differences; every later
coder gets the settled list. The rules of a storyline are those of `runs/shared/sheets/facts.md`
§2. `runs/shared/code/codify.py` runs the step (`render --stage split`, `split-compare`).

A splitter writes `<imdb_id>.storylines.json`:

    {"imdb_id", "agent",
     "basis": "units" | "whole" | "anthology" | "thin",       (facts.md §2: units, whole work, ...)
     "storylines": [{"label", "kind": "arc" | "episode", "episodes": [episode ids], "conflict"}],
     "left_out": [{"story", "why"}],                          (setting only, mention only, ...)
     "doubts": [...]}

`storylines` is empty unless the basis is `units`; an episode is named by the IMDb id of its
dossier in `works/dossiers/episodes/`. Two splits agree when they have the same basis and group the
same episodes into storylines of the same kinds; the labels may differ (the first splitter's are
kept).
"""

import enum
from collections import Counter
from collections.abc import Mapping, Sequence
from collections.abc import Set as AbstractSet
from dataclasses import dataclass
from pathlib import Path


class Basis(enum.StrEnum):
    UNITS = "units"
    WHOLE = "whole"
    ANTHOLOGY = "anthology"
    THIN = "thin"


class Kind(enum.StrEnum):
    ARC = "arc"
    EPISODE = "episode"


# facts.md §2: a series is in units when it has "more than one genetic story".
MIN_UNITS = 2
KEYS = ("imdb_id", "agent", "basis", "storylines", "left_out", "doubts")
STORYLINE_KEYS = ("label", "kind", "episodes", "conflict")


@dataclass(frozen=True, slots=True, kw_only=True)
class Storyline:
    label: str
    kind: Kind
    episodes: tuple[str, ...]


@dataclass(frozen=True, slots=True, kw_only=True)
class Split:
    imdb_id: str
    basis: Basis
    storylines: tuple[Storyline, ...]


def read_episode_ids(folder: Path) -> frozenset[str]:
    """The ids of the episode dossiers in `folder` (`<id>.md`, not the enrichment files)."""
    return frozenset(p.name.removesuffix(".md") for p in folder.glob("*.md") if p.name.count(".") == 1)


def _check_storyline(item: object, where: str, dossiers: AbstractSet[str]) -> list[str]:
    if not isinstance(item, dict):
        return [f"{where}: not an object"]
    missing = [k for k in STORYLINE_KEYS if k not in item]
    if missing:
        return [f"{where}: missing {missing}"]
    errors = []
    if not isinstance(item["label"], str) or not item["label"].strip():
        errors.append(f"{where}: label must be a text")
    if item["kind"] not in tuple(Kind):
        errors.append(f"{where}: kind {item['kind']!r} is not arc or episode")
    if not isinstance(item["conflict"], str) or not item["conflict"].strip():
        errors.append(f"{where}: conflict must be one sentence")
    episodes = item["episodes"]
    if not isinstance(episodes, list) or not episodes or not all(isinstance(e, str) for e in episodes):
        return [*errors, f"{where}: episodes must be a list of episode ids"]
    if item["kind"] == Kind.EPISODE and len(episodes) != 1:
        errors.append(f"{where}: an episode storyline has one episode, not {len(episodes)}")
    errors += [f"{where}: {e} has no episode dossier" for e in episodes if e not in dossiers]
    return errors


def _check_overlaps(items: list[object]) -> list[str]:
    errors: list[str] = []
    labels: dict[str, int] = {}
    for item in items:
        if not isinstance(item, dict) or not isinstance(item.get("episodes"), list):
            continue
        label = str(item.get("label"))
        labels[label] = labels.get(label, 0) + 1
        # an episode may be in two storylines (curator, 2026-12-22), but once in each
        errors += [
            f"episode {episode} twice in {label}" for episode, n in Counter(item["episodes"]).items() if n > 1
        ]
    errors += [f"label {label} twice" for label, count in labels.items() if count > 1]
    return errors


def check_split(split: Mapping[str, object], imdb_id: str, dossiers: AbstractSet[str]) -> tuple[str, ...]:
    """Every error in a splitter's file, as lines; an empty tuple when it is right. `dossiers` are
    the ids of the episode dossiers that exist."""
    missing = [k for k in KEYS if k not in split]
    if missing:
        return (f"{imdb_id}: missing {missing}",)
    errors = []
    if split["imdb_id"] != imdb_id:
        errors.append(f"{imdb_id}: the file says imdb_id {split['imdb_id']!r}")
    if split["basis"] not in tuple(Basis):
        errors.append(f"{imdb_id}: basis {split['basis']!r} is not one of {[str(b) for b in Basis]}")
    for key in ("storylines", "left_out", "doubts"):
        if not isinstance(split[key], list):
            errors.append(f"{imdb_id}: {key} must be a list")
    items = split["storylines"]
    if errors or not isinstance(items, list):
        return tuple(errors)
    if split["basis"] == Basis.UNITS and len(items) < MIN_UNITS:
        errors.append(f"{imdb_id}: basis units needs more than one storyline (one story is basis whole)")
    if split["basis"] != Basis.UNITS and items:
        errors.append(f"{imdb_id}: storylines must be empty unless the basis is units")
    for number, item in enumerate(items, start=1):
        errors += _check_storyline(item, f"{imdb_id} storyline {number}", dossiers)
    errors += [f"{imdb_id}: {error}" for error in _check_overlaps(items)]
    return tuple(errors)


def parse_split(split: Mapping[str, object]) -> Split:
    """A file that has passed the check, as values."""
    items = split["storylines"]
    assert isinstance(items, list)  # checked by check_split
    storylines = []
    for item in items:
        assert isinstance(item, dict)  # checked by check_split
        storylines.append(
            Storyline(label=item["label"], kind=Kind(item["kind"]), episodes=tuple(item["episodes"]))
        )
    return Split(
        imdb_id=str(split["imdb_id"]), basis=Basis(str(split["basis"])), storylines=tuple(storylines)
    )


def _get_grouping(split: Split) -> frozenset[tuple[Kind, frozenset[str]]]:
    return frozenset((s.kind, frozenset(s.episodes)) for s in split.storylines)


def compare_splits(first: Split, second: Split) -> tuple[str, ...]:
    """The differences between two splits of a work; an empty tuple when they agree."""
    if first.basis != second.basis:
        return (f"basis: {first.basis} / {second.basis}",)
    if _get_grouping(first) != _get_grouping(second):
        return (
            "storylines: "
            + format_storylines(first).removeprefix("settled storylines ")
            + " / "
            + format_storylines(second).removeprefix("settled storylines "),
        )
    return ()


def format_storylines(split: Split) -> str:
    """The line that gives a later coder the work's settled storylines."""
    if split.basis == Basis.WHOLE:
        return "settled storylines: the whole series is one storyline (units: [])"
    if split.basis != Basis.UNITS:
        return f"settled storylines: none; the series is coded as {split.basis} (facts sheet §2)"
    parts = [f"{s.label} ({s.kind}: {', '.join(s.episodes)})" for s in split.storylines]
    return f"settled storylines ({split.basis}): " + "; ".join(parts)


def check_units(split: Split, units: Sequence[Mapping[str, object]], coding_basis: str) -> tuple[str, ...]:
    """Every way a series' fact coding departs from its settled split (facts.md §2, "settled
    split"): the units' labels and kinds are the storylines'; a whole series has no units; an
    anthology or thin series has that coding_basis and no units."""
    found = {(str(u["label"]), str(u["kind"])) for u in units}
    if split.basis != Basis.UNITS:
        errors = [] if not found else [f"units must be [] (settled basis {split.basis})"]
        if split.basis in (Basis.ANTHOLOGY, Basis.THIN) and coding_basis != split.basis:
            errors.append(f"coding_basis {coding_basis}, settled split coding_basis {split.basis}")
        return tuple(errors)
    wanted = {(s.label, str(s.kind)) for s in split.storylines}
    errors = [f"storyline {label} ({kind}) is not a unit" for label, kind in sorted(wanted - found)]
    errors += [f"unit {label} ({kind}) is not a settled storyline" for label, kind in sorted(found - wanted)]
    return tuple(errors)
