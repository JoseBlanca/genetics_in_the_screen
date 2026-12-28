"""Whom the acts that change (`modify`) really change (the curator, 2026-12-28).

The coding lists as `affected` by such an act also those the change of another harms or helps, as a mother whose unborn
child is infected. What the act is to each of them (`Part`):

- `changed`: the act changes them. The coding shows it by the origin (made by people, or born with their help), by being
  made in the story, by a change of origin, kind or genes, or by an altered genome, anywhere in the work: so a being
  changed by one act passes as changed by another that lists it, unless it was read (those listed with no harm or gain to
  body, genome or offspring were, 2026-12-28), and in an act that failed the change may be of another act;
- `aimed_at`: it was meant to change them, and failed, was refused or was stopped. An act that was stopped changes
  nobody: without a decision, all are `aimed_at`;
- `exposed`: it reaches them, as an infection, a trial or the change of the child they carry, and does not change them;
- `bystander`: it does not touch them; they lose or gain by the change of another, or are no being (a firm, a place).

Who the coding does not show as changed was read one by one; what was read goes before what the coding shows. The
decisions are in `source_data/changed_beings.csv`, by work, being and act (`all`: every act of the work), with the reason.
Somebody neither shown nor read is an error, to be read and decided.

Run as a script, it writes the part of everybody affected by such an act in the settled codings, sorted by work, act and
being, for the analyses that read the codings tables. `code/harm_cells.py` uses the functions.

Run: uv run code/changed_beings.py --codings DIR --decisions FILE --out FILE
"""

import argparse
import csv
import json
from collections.abc import Collection, Iterable, Mapping, Sequence
from enum import StrEnum
from pathlib import Path
from typing import cast

import research_storylines as R


class Part(StrEnum):
    """What an act that changes is to somebody it affects."""

    CHANGED = "changed"
    AIMED_AT = "aimed_at"
    EXPOSED = "exposed"
    BYSTANDER = "bystander"


type Decisions = Mapping[tuple[str, str, str], Part]

EVERY_ACT = "all"  # a decision about a being in the whole work, not in one act
CHANGED_ORIGINS = frozenset({"cloned", "engineered", "altered", "selected", "assembled"})  # made by people
_EVIDENT_ORIGINS = CHANGED_ORIGINS | {"assisted"}
_EVIDENT_TRAITS = frozenset({"origin", "kind", "genetic_status", "variant_origin"})
_COLUMNS = ("imdb_id", "order", "being", "part")


def read_decisions(path: Path) -> dict[tuple[str, str, str], Part]:
    """What was read of a being's part, by work, being and act (`all`: in the whole work)."""
    decisions: dict[tuple[str, str, str], Part] = {}
    for row in R.read_table(path, ("imdb_id", "being", "act", "part")):
        key = (row["imdb_id"], row["being"], row["act"])
        where = f"{path}: {key[0]} {key[1]}"
        if key[2] != EVERY_ACT and not key[2].isdecimal():
            msg = f"{where}: act {key[2]!r} is neither {EVERY_ACT!r} nor a number"
            raise ValueError(msg)
        if key in decisions:
            msg = f"{where}: act {key[2]} is decided twice"
            raise ValueError(msg)
        if row["part"] not in set(Part):
            msg = f"{where}: part {row['part']!r} not in {sorted(Part)}"
            raise ValueError(msg)
        decisions[key] = Part(row["part"])
    return decisions


def get_decision(decisions: Decisions, imdb_id: str, being: str, order: int) -> Part | None:
    """What was read of a being in an act: of the act first, then of the whole work; None when it was not read."""
    keys = ((imdb_id, being, str(order)), (imdb_id, being, EVERY_ACT))
    return next((decisions[key] for key in keys if key in decisions), None)


def is_evident(origins: Collection[str], changed_traits: Collection[str]) -> bool:
    """Whether what the coding says of a being, apart from the acts, shows that it was changed."""
    return not (_EVIDENT_ORIGINS.isdisjoint(origins) and _EVIDENT_TRAITS.isdisjoint(changed_traits))


def _get_patients(act: Mapping[str, object]) -> Sequence[Mapping[str, object]]:
    return cast("Sequence[Mapping[str, object]]", act["patients"])  # the facts' format


def _find_affected(acts: Iterable[Mapping[str, object]]) -> list[tuple[int, str]]:
    """Those affected by the acts that modify, by act and id."""
    return [
        (cast("int", act["order"]), str(patient["id"]))  # the facts' format
        for act in acts
        if act["act"] == "modify"
        for patient in _get_patients(act)
        if patient["role"] == "affected"
    ]


def _has_altered_genome(patient: Mapping[str, object]) -> bool:
    outcomes = cast("Sequence[Mapping[str, str]]", patient["outcomes"])  # the facts' format
    return any(outcome["domain"] == "genome" for outcome in outcomes)


def find_unproven(
    acts: Collection[Mapping[str, object]], evident: Collection[str]
) -> frozenset[tuple[int, str]]:
    """Those affected by an act that modifies, by act and id, that the coding does not show as changed. Being made shows
    it, and so does an altered genome."""
    shown = set(evident)
    for act in acts:
        for patient in _get_patients(act):
            is_made = act["act"] in {"create", "modify"} and patient["role"] == "product"
            is_altered = act["act"] == "modify" and patient["role"] == "affected"
            if is_made or (is_altered and _has_altered_genome(patient)):
                shown.add(str(patient["id"]))
    return frozenset(pair for pair in _find_affected(acts) if pair[1] not in shown)


def make_undecided_error(imdb_id: str, being: str, order: int) -> ValueError:
    return ValueError(
        f"{imdb_id}, act {order}: {being} is affected by a change and the coding does not show whether it was "
        "changed; read it and decide in source_data/changed_beings.csv"
    )


def _get_origins(being: Mapping[str, object]) -> frozenset[str]:
    origin = being["origin"]
    return frozenset({origin} if isinstance(origin, str) else cast("list[str]", origin))  # the facts' format


def find_parts(
    imdb_id: str, facts: Mapping[str, Sequence[Mapping[str, object]]], decisions: Decisions
) -> dict[tuple[int, str], Part]:
    """The part of everybody affected by the acts that modify in a work, by act and id, sorted."""
    evident = {
        str(being["id"])
        for being in facts["participants"]
        if "abstract" not in being
        and is_evident(
            _get_origins(being),
            {change["trait"] for change in cast("list[Mapping[str, str]]", being["changes"])},  # the format
        )
    }
    unproven = find_unproven(facts["actions"], evident)
    stopped = {act["order"] for act in facts["actions"] if act["success"] == "stopped"}
    parts = {}
    for order, being in sorted(_find_affected(facts["actions"])):
        decided = get_decision(decisions, imdb_id, being, order)
        if decided is None and (order, being) in unproven:
            raise make_undecided_error(imdb_id, being, order)
        parts[order, being] = decided or (Part.AIMED_AT if order in stopped else Part.CHANGED)
    return parts


def run(codings: Path, decisions: Path, out: Path) -> None:
    read = read_decisions(decisions)
    paths = sorted(codings.glob("*/facts.json"))
    if not paths:
        msg = f"{codings}: no work with facts.json"
        raise ValueError(msg)
    rows = []
    for path in paths:
        with path.open(encoding="utf-8") as handle:
            facts = cast("dict[str, list[dict[str, object]]]", json.load(handle))  # the settled files' format
        imdb_id = path.parent.name
        rows += [
            (imdb_id, order, being, part) for (order, being), part in find_parts(imdb_id, facts, read).items()
        ]
    with out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(_COLUMNS)
        writer.writerows(rows)
    print(
        f"{len(rows)} beings affected by an act that changes, {sum(part is Part.CHANGED for *_, part in rows)} changed"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--decisions", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.codings, args.decisions, args.out)


if __name__ == "__main__":
    main()
