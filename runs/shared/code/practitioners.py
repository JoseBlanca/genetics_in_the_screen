"""The practitioners step: whom it codes, and the check of a coder's file.

The sheet is `runs/shared/sheets/practitioners/practitioners.md`, the output format
`practitioners_format.md` beside it, the prompt `runs/shared/prompts/practitioners.md`.

Commands (run from the project root):

    uv run runs/shared/code/practitioners.py list ID [ID ...]
        the people to code in each work, as the prompt's {WORKS} block, from runs/shared/codings/<id>/
        (facts.json and judgements.json)
    uv run runs/shared/code/practitioners.py check DIR
        checks every <id>.practitioners.json in DIR against its work's list; exits 1 on errors, and
        stops on an empty folder

`list` and `check` take `--codings DIR` to read facts.json and judgements.json from DIR/<id>/
instead of runs/shared/codings/ (a coding run's settled files, copied there by runs/shared/code/codify.py).
    uv run runs/shared/code/practitioners.py agree RUN
        the two coders' agreement in a trial: the files of RUN/c1_*/ against those of RUN/c2_*/;
        writes RUN/agreement.csv (one row per trait) and RUN/disagreements.csv
"""

import argparse
import csv
import json
import math
import re
import sys
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from story_fields import NO_FIELD, sort_fields

ROOT = Path(__file__).resolve().parents[3]
CODINGS = ROOT / "runs" / "shared" / "codings"
SHEET = ROOT / "runs" / "shared" / "sheets" / "practitioners" / "practitioners.md"

NOT_SHOWN = "not_shown"
NOT_APPLICABLE = "not_applicable"

# The traits and their values, as in the sheet's tables (§3 and §4); every trait also takes
# `not_shown` except `capacity`. A test checks that this matches the sheet.
TRAITS: dict[str, tuple[str, ...]] = {
    "capacity": ("scientist", "clinician", "parent", "authority", "other"),
    "fixation": ("balanced", "obsessive"),
    "overreach": ("measured", "overreaching"),
    "attitude_to_own_work": ("committed", "doubting", "regretful"),
    "warmth": ("warm", "cold"),
    "mental_state": ("sound", "unstable"),
    "manner": ("conventional", "eccentric"),
    "practical_sense": ("practical", "unworldly"),
    "life_outside_work": ("balanced", "sacrificed", "work_only"),
    "method": ("rigorous", "intuitive"),
    "works_with": ("alone", "team"),
    "organisation": ("independent", "heads", "aligned", "against", "coerced"),
    "fate": ("downfall", "success", "unchanged", "mixed"),
    "fate_as": ("punishment", "reward", "neither"),
    "remorse": ("shown", "none"),
    "redemption": ("redeemed", "not_redeemed"),
}
ALWAYS_SHOWN = frozenset({"capacity"})
# Only a person whose capacity is scientific gets the temperament and working-life traits; for
# anyone else they are `not_applicable` (curator, 2026-12-20).
SCIENTIFIC_CAPACITIES = frozenset({"scientist", "clinician"})
SCIENTIST_TRAITS = frozenset(
    {
        "fixation",
        "warmth",
        "mental_state",
        "manner",
        "practical_sense",
        "life_outside_work",
        "method",
        "works_with",
    }
)
ENDING_TRAITS = frozenset({"fate", "fate_as", "remorse", "redemption"})
# not_applicable for a person who does no genetic work, capacity `other` (curator, 2026-12-22)
NO_WORK_TRAITS = frozenset({"organisation", "attitude_to_own_work", "overreach"})
_CHANGE_KEYS = frozenset({"trait", "to", "when", "evidence"})


@dataclass(frozen=True, slots=True)
class Person:
    id: str
    name: str
    expertise: tuple[str, ...]
    fields: tuple[str, ...]  # whose work they do, in any unit
    units: tuple[str, ...]


def _as_tuple(value: str | Sequence[str]) -> tuple[str, ...]:
    return (value,) if isinstance(value, str) else tuple(value)


def find_people(facts: Mapping[str, Any], judgements: Mapping[str, Any]) -> tuple[Person, ...]:
    """The individuals with a person's mind among the judgements' `scientists` rows (every
    scientist or clinician and every judged practitioner, per unit), in the order of the facts."""
    participants = {participant["id"]: participant for participant in facts["participants"]}
    units_by_id: dict[str, list[str]] = {}
    fields_by_id: dict[str, set[str]] = {}
    for row in judgements["scientists"]:
        if row["participant"] not in participants:
            msg = f"{facts['imdb_id']}: the judgements list {row['participant']}, whom the facts lack"
            raise ValueError(msg)
        units = units_by_id.setdefault(row["participant"], [])
        if row["unit"] not in units:
            units.append(row["unit"])
        fields_by_id.setdefault(row["participant"], set()).update(row["fields"])
    people = []
    for participant in facts["participants"]:
        if participant["id"] not in units_by_id:
            continue
        if participant.get("collectivity") != "single" or participant.get("mind") != "person":
            continue
        people.append(
            Person(
                id=participant["id"],
                name=participant["name"],
                expertise=_as_tuple(participant.get("expertise", ())),
                fields=sort_fields(fields_by_id[participant["id"]]),
                units=tuple(units_by_id[participant["id"]]),
            )
        )
    return tuple(people)


def format_people(people: Iterable[Person]) -> str:
    """One line per person, for the prompt: `ID (name; expertise; fields: ...; units: ...)`."""
    lines = []
    for person in people:
        units = [unit for unit in person.units if unit != NOT_APPLICABLE]
        unit_text = f"; units: {', '.join(units)}" if units else ""
        fields = ", ".join(person.fields) or NO_FIELD
        lines.append(
            f"{person.id} ({person.name}; {', '.join(person.expertise)}; fields: {fields}{unit_text})"
        )
    return "\n".join(lines)


def _find_nulls(value: object, where: str) -> list[str]:
    if value is None:
        return [f"{where}: null"]
    if isinstance(value, Mapping):
        return [error for key, item in value.items() for error in _find_nulls(item, f"{where}.{key}")]
    if isinstance(value, list):
        return [error for index, item in enumerate(value) for error in _find_nulls(item, f"{where}[{index}]")]
    return []


def get_allowed_values(trait: str, *, scientific: bool, capacity: str) -> tuple[str, ...]:
    if trait in SCIENTIST_TRAITS and not scientific:
        return (NOT_APPLICABLE,)
    if trait in NO_WORK_TRAITS and capacity == "other":
        return (*TRAITS[trait], NOT_SHOWN, NOT_APPLICABLE)
    if trait in ALWAYS_SHOWN:
        return TRAITS[trait]
    return (*TRAITS[trait], NOT_SHOWN)


def _check_record(record: Mapping[str, Any], where: str) -> list[str]:
    errors: list[str] = []
    traits = record.get("traits", {})
    evidence = record.get("evidence", {})
    scientific = traits.get("capacity") in SCIENTIFIC_CAPACITIES
    errors += [f"{where}: trait {trait} missing" for trait in TRAITS if trait not in traits]
    errors += [f"{where}: unknown trait {trait}" for trait in traits if trait not in TRAITS]
    for trait, value in traits.items():
        if trait not in TRAITS:
            continue
        allowed = get_allowed_values(trait, scientific=scientific, capacity=traits.get("capacity", ""))
        if value not in allowed:
            errors.append(f"{where}: {trait} {value!r} not in {list(allowed)}")
        elif value not in {NOT_SHOWN, NOT_APPLICABLE} and not evidence.get(trait):
            errors.append(f"{where}: {trait} {value!r} has no evidence")
    for change in record.get("changes", []):
        trait = change.get("trait")
        if set(change) != _CHANGE_KEYS:
            errors.append(f"{where}: change {change} must have exactly {sorted(_CHANGE_KEYS)}")
        if trait not in TRAITS or trait in ENDING_TRAITS:
            errors.append(f"{where}: change of {trait!r}: only the traits of §3 change")
        elif trait in SCIENTIST_TRAITS and not scientific:
            errors.append(f"{where}: change of {trait}: not applicable to a {traits.get('capacity')}")
        elif change.get("to") not in TRAITS[trait]:
            errors.append(f"{where}: change of {trait} to {change.get('to')!r} not in {list(TRAITS[trait])}")
    return errors


def check_coding(coding: Mapping[str, Any], imdb_id: str, people: Sequence[Person]) -> tuple[str, ...]:
    """Every error in one coder's file, as lines; an empty tuple when it is right."""
    errors = _find_nulls(coding, imdb_id)
    if coding.get("imdb_id") != imdb_id:
        errors.append(f"{imdb_id}: the file says imdb_id {coding.get('imdb_id')!r}")
    expected = {(person.id, unit) for person in people for unit in person.units}
    found = Counter((record.get("participant"), record.get("unit")) for record in coding.get("records", []))
    errors += [f"{imdb_id}: {pid} [{unit}] has no record" for pid, unit in sorted(expected - set(found))]
    errors += [f"{imdb_id}: {pid} [{unit}] is not on the list" for pid, unit in sorted(set(found) - expected)]
    errors += [
        f"{imdb_id}: {pid} [{unit}] coded twice" for (pid, unit), count in sorted(found.items()) if count > 1
    ]
    for record in coding.get("records", []):
        errors += _check_record(record, f"{imdb_id} {record.get('participant')} [{record.get('unit')}]")
    return tuple(errors)


def calc_alpha(pairs: Sequence[tuple[str, str]]) -> float:
    """Krippendorff's alpha for nominal values and two coders, every unit coded by both; NaN when
    there are no pairs or every value is the same (nothing to agree on)."""
    if not pairs:
        return math.nan
    totals = Counter(value for pair in pairs for value in pair)
    n_values = 2 * len(pairs)
    expected = (n_values**2 - sum(count**2 for count in totals.values())) / (n_values * (n_values - 1))
    if expected == 0:
        return math.nan
    observed = 2 * sum(first != second for first, second in pairs) / n_values
    return 1 - observed / expected


def _index_records(codings: Iterable[Mapping[str, Any]]) -> dict[tuple[str, str, str], Mapping[str, Any]]:
    """The records by work, person and unit; a key found twice is an error."""
    index: dict[tuple[str, str, str], Mapping[str, Any]] = {}
    for coding in codings:
        for record in coding["records"]:
            key = (coding["imdb_id"], record["participant"], record["unit"])
            if key in index:
                msg = f"{key[0]}: {key[1]} [{key[2]}] recorded twice"
                raise ValueError(msg)
            index[key] = record
    return index


def pair_values(
    first: Iterable[Mapping[str, Any]], second: Iterable[Mapping[str, Any]], trait: str
) -> list[tuple[str, str]]:
    """The two coders' values of one trait, for every person and unit both coded."""
    records_first, records_second = _index_records(first), _index_records(second)
    shared = sorted(records_first.keys() & records_second.keys())
    return [(records_first[key]["traits"][trait], records_second[key]["traits"][trait]) for key in shared]


def _shown_or_not(value: str) -> str:
    return NOT_SHOWN if value == NOT_SHOWN else "shown"


@dataclass(frozen=True, slots=True)
class Agreement:
    trait: str
    pairs: int  # people and units coded by both
    equal: int  # pairs with the same value
    alpha: float  # on every value, not_shown and not_applicable included
    alpha_shown: float  # on whether the trait is shown at all (a value against not_shown)
    both_shown: int  # pairs where both gave a value of the sheet
    alpha_both_shown: float  # on the value, among those pairs


def summarise_agreement(
    first: Sequence[Mapping[str, Any]], second: Sequence[Mapping[str, Any]]
) -> tuple[Agreement, ...]:
    """One row per trait: how far the two coders agree."""
    rows = []
    for trait, values in TRAITS.items():
        pairs = pair_values(first, second, trait)
        shown = [pair for pair in pairs if pair[0] in values and pair[1] in values]
        applicable = [pair for pair in pairs if NOT_APPLICABLE not in pair]
        rows.append(
            Agreement(
                trait=trait,
                pairs=len(pairs),
                equal=sum(a == b for a, b in pairs),
                alpha=calc_alpha(pairs),
                alpha_shown=calc_alpha([(_shown_or_not(a), _shown_or_not(b)) for a, b in applicable]),
                both_shown=len(shown),
                alpha_both_shown=calc_alpha(shown),
            )
        )
    return tuple(rows)


_TRAIT_ROW = re.compile(r"^\| `(\w+)` \| ((?:`\w+`(?: · )?)+) \|", re.MULTILINE)


def read_sheet_traits(sheet: str) -> dict[str, tuple[str, ...]]:
    """The traits and values in the sheet's tables, in their order."""
    return {trait: tuple(re.findall(r"`(\w+)`", values)) for trait, values in _TRAIT_ROW.findall(sheet)}


def _read_step(codings: Path, imdb_id: str, step: str) -> dict[str, Any]:
    return json.loads((codings / imdb_id / f"{step}.json").read_text(encoding="utf-8"))


def _find_work_people(codings: Path, imdb_id: str) -> tuple[Person, ...]:
    return find_people(_read_step(codings, imdb_id, "facts"), _read_step(codings, imdb_id, "judgements"))


def read_codings(folders: Iterable[Path]) -> list[dict[str, Any]]:
    """One coder's files; a work found in two of the folders is an error."""
    where_found: dict[str, Path] = {}
    codings = []
    for folder in folders:
        for path in sorted(folder.glob("*.practitioners.json")):
            imdb_id = path.name.removesuffix(".practitioners.json")
            if imdb_id in where_found:
                msg = f"{imdb_id} is in two folders of one coder: {where_found[imdb_id]} and {path}"
                raise ValueError(msg)
            where_found[imdb_id] = path
            codings.append(json.loads(path.read_text(encoding="utf-8")))
    return codings


def run_check(folder: Path, codings: Path) -> tuple[int, tuple[str, ...]]:
    """The number of files in `folder` and every error in them, against the people of each work's
    facts and judgements in `codings/<imdb_id>/`."""
    paths = sorted(folder.glob("*.practitioners.json"))
    if not paths:
        msg = f"{folder}: no <imdb_id>.practitioners.json file"
        raise FileNotFoundError(msg)
    errors: list[str] = []
    for path in paths:
        imdb_id = path.name.removesuffix(".practitioners.json")
        coding = json.loads(path.read_text(encoding="utf-8"))
        errors += check_coding(coding, imdb_id, _find_work_people(codings, imdb_id))
    return len(paths), tuple(errors)


def list_disagreements(
    first: Sequence[Mapping[str, Any]], second: Sequence[Mapping[str, Any]]
) -> list[dict[str, str]]:
    """Every person, unit and trait where the two coders differ, with their evidence."""
    records_first, records_second = _index_records(first), _index_records(second)
    rows: list[dict[str, str]] = []
    for key in sorted(records_first.keys() & records_second.keys()):
        one, two = records_first[key], records_second[key]
        for trait in TRAITS:
            if one["traits"][trait] == two["traits"][trait]:
                continue
            rows.append(
                {
                    "imdb_id": key[0],
                    "participant": key[1],
                    "unit": key[2],
                    "trait": trait,
                    "coder1": one["traits"][trait],
                    "coder2": two["traits"][trait],
                    "evidence1": one["evidence"].get(trait, ""),
                    "evidence2": two["evidence"].get(trait, ""),
                }
            )
        rows += _list_change_disagreements(key, one, two)
    return rows


def _format_changes(changes: Sequence[Mapping[str, Any]]) -> tuple[str, str]:
    """A coder's changes of one trait as (values, evidence), "none" when there is no change."""
    if not changes:
        return "none", ""
    values = "; ".join(f"{change['to']} ({change['when']})" for change in changes)
    return values, "; ".join(str(change["evidence"]) for change in changes)


def _list_change_disagreements(
    key: tuple[str, str, str], one: Mapping[str, Any], two: Mapping[str, Any]
) -> list[dict[str, str]]:
    """One row per trait whose changes differ between the coders (batch-2 feedback, 2026-12-22)."""
    rows: list[dict[str, str]] = []
    for trait in TRAITS:
        first = [change for change in one.get("changes", []) if change["trait"] == trait]
        second = [change for change in two.get("changes", []) if change["trait"] == trait]
        if [change["to"] for change in first] == [change["to"] for change in second]:
            continue
        (value1, evidence1), (value2, evidence2) = _format_changes(first), _format_changes(second)
        rows.append(
            {
                "imdb_id": key[0],
                "participant": key[1],
                "unit": key[2],
                "trait": f"changes of {trait}",
                "coder1": value1,
                "coder2": value2,
                "evidence1": evidence1,
                "evidence2": evidence2,
            }
        )
    return rows


def _write_rows(path: Path, rows: Sequence[Mapping[str, object]], fields: Sequence[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def _format_alpha(alpha: float) -> str:
    return "" if math.isnan(alpha) else f"{alpha:.2f}"


def write_agreement(run: Path) -> None:
    first = read_codings(sorted(run.glob("c1_*")))
    second = read_codings(sorted(run.glob("c2_*")))
    table = summarise_agreement(first, second)
    fields = ["trait", "pairs", "equal", "alpha", "alpha_shown", "both_shown", "alpha_both_shown"]
    rows = [
        {
            "trait": row.trait,
            "pairs": row.pairs,
            "equal": row.equal,
            "alpha": _format_alpha(row.alpha),
            "alpha_shown": _format_alpha(row.alpha_shown),
            "both_shown": row.both_shown,
            "alpha_both_shown": _format_alpha(row.alpha_both_shown),
        }
        for row in table
    ]
    _write_rows(run / "agreement.csv", rows, fields)
    disagreements = list_disagreements(first, second)
    _write_rows(
        run / "disagreements.csv", disagreements, list(disagreements[0]) if disagreements else ["imdb_id"]
    )
    print(f"{len(first)} and {len(second)} files; {len(disagreements)} disagreements")
    for row in rows:
        print(" ".join(str(row[field]) for field in fields))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    list_parser = commands.add_parser("list", help="the people to code, for the prompt")
    list_parser.add_argument("ids", nargs="+")
    check_parser = commands.add_parser("check", help="check the coders' files in a folder")
    check_parser.add_argument("folder", type=Path)
    for sub in (list_parser, check_parser):
        sub.add_argument(
            "--codings", type=Path, default=CODINGS, help="where <imdb_id>/facts.json and judgements.json are"
        )
    agree_parser = commands.add_parser("agree", help="the two coders' agreement in a trial")
    agree_parser.add_argument("run", type=Path)
    args = parser.parse_args()

    if args.command == "agree":
        write_agreement(args.run)
        return

    if args.command == "list":
        for imdb_id in args.ids:
            facts = _read_step(args.codings, imdb_id, "facts")
            print(f"- {imdb_id} ({facts['title']})")
            print("  " + format_people(_find_work_people(args.codings, imdb_id)).replace("\n", "\n  "))
        return

    n_files, errors = run_check(args.folder, args.codings)
    for error in errors:
        print(error)
    print(f"{n_files} files, {len(errors)} errors")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
