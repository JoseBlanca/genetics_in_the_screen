"""The warnings step: the works' list for the prompt, the check of a coder's file, and the two coders'
agreement.

The sheet is `runs/shared/sheets/warnings/warnings.md`, the output format `warnings_format.md`
beside it, the prompts `runs/shared/prompts/warnings.md` and `warnings_adjudicate.md`. The
step was added by the curator on 2026-12-20 (`runs/codification/pending_problems.md`, item 4).
(Not named `warnings.py`: that would shadow the standard library's module.)

Commands (run from the project root):

    uv run runs/shared/code/warning_coding.py list --dossiers DIR ID [ID ...]
        the prompt's {WORKS} block: each work's files and units, from runs/shared/codings/<id>/facts.json
    uv run runs/shared/code/warning_coding.py check DIR
        checks every <id>.warnings.json in DIR against its work's fact coding; exits 1 on errors
    (`list` and `check` take `--codings DIR` to read DIR/<id>/facts.json instead of runs/shared/codings/:
    a coding run's settled facts, copied there by runs/shared/code/codify.py)
    uv run runs/shared/code/warning_coding.py agree RUN
        the two coders' agreement in a run: the files of RUN/c1_bNN/ against those of RUN/c2_bNN/, on
        the works both coded, after checking every file (it stops on any error, and on a work found
        in two folders of one coder); writes RUN/agreement.csv (one row for the listed warnings
        entered, one per compared field), RUN/counts.csv (the works compared and left out, and the
        `other` entries, which are not matched) and RUN/disagreements.csv (what the adjudicator
        settles)
"""

import argparse
import csv
import enum
import json
import math
import re
import sys
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import cast

import practitioners
from story_fields import Field, check_field_names, list_driving_fields, sort_fields

ROOT = Path(__file__).resolve().parents[3]
CODINGS = ROOT / "runs" / "shared" / "codings"

NOT_APPLICABLE = "not_applicable"
ABSENT = "absent"
# W8: one or two lines of evidence per entry (the sheet, draft 2).
MAX_EVIDENCE = 2


class Code(enum.StrEnum):
    """The warnings of the sheet's §4, and `other`."""

    A1 = "A1"
    A2 = "A2"
    A3 = "A3"
    A4 = "A4"
    A5 = "A5"
    A6 = "A6"
    A7 = "A7"
    A8 = "A8"
    A9 = "A9"
    A10 = "A10"
    B1 = "B1"
    B2 = "B2"
    B3 = "B3"
    B4 = "B4"
    B5 = "B5"
    B6 = "B6"
    B7 = "B7"
    B8 = "B8"
    B9 = "B9"
    B10 = "B10"
    C1 = "C1"
    C2 = "C2"
    C3 = "C3"
    C4 = "C4"
    C5 = "C5"
    D1 = "D1"
    D2 = "D2"
    D3 = "D3"
    E1 = "E1"  # E: medicine and the mind (the curator, 2026-12-26)
    E2 = "E2"
    E3 = "E3"
    E4 = "E4"
    E5 = "E5"
    F1 = "F1"  # F: nature and animals (the curator, 2026-12-27)
    F2 = "F2"
    F3 = "F3"  # applied knowledge of nature (the curator, 2026-12-29)
    F4 = "F4"
    OTHER = "other"


# The closed fields of an entry and their values, as in the sheet's §2.
CLOSED_FIELDS = frozendict(
    {
        "sufferers": frozenset(
            {"humanity", "population", "made_beings", "subjects", "animals", "family", "individuals"}
        ),
        "weight": frozenset({"central", "passing"}),
        "how": frozenset({"shown", "voiced", "both"}),
        "stance": frozenset({"endorsed", "rejected", "open"}),
        "framing": frozenset({"genetic", "not_genetic", "not_applicable"}),
    }
)
# The fields of the story a danger is attached to: a list, compared as one value (`get_compared`).
STORY_FIELD = "field"
COMPARED_FIELDS = (*CLOSED_FIELDS, STORY_FIELD)
TEXT_FIELDS = ("other_warning", "unit", "sentence")
ENTRY_FIELDS = frozenset({"warning", *TEXT_FIELDS, *COMPARED_FIELDS, "acts", "agents", "evidence"})
TOP_FIELDS = frozenset({"imdb_id", "coder", "entries", "none_reason", "doubts"})
CODES = frozenset(str(code) for code in Code)
# The batch folders of the two coders in a run, as the driver names them (c1_b01, c2_b01, ...).
FIRST_FOLDER = re.compile(r"c1_b\d+")
SECOND_FOLDER = re.compile(r"c2_b\d+")


@dataclass(frozen=True, slots=True, kw_only=True)
class FactsIndex:
    """What a warnings file may cite from its work's fact coding; units in story order."""

    imdb_id: str
    units: tuple[str, ...]
    orders: frozenset[int]
    participants: frozenset[str]
    driving: frozendict[str, frozenset[str]]  # by unit (`not_applicable`: the whole work)


@dataclass(frozen=True, slots=True, kw_only=True)
class Entry:
    imdb_id: str
    unit: str
    warning: Code
    other_warning: str
    sentence: str
    fields: frozendict[str, str]


@dataclass(frozen=True, slots=True, kw_only=True)
class AgreementRow:
    field: str  # `entry` for the listed warnings entered, else a compared field
    n_pairs: int  # listed entries made by either coder; for a field, entries made by both
    n_equal: int  # entries made by both; for a field, entries with the same value
    alpha: float  # Krippendorff's alpha on the field; NaN for `entry`


@dataclass(frozen=True, slots=True, kw_only=True)
class RunCounts:
    """What the agreement leaves out, so that it can be seen."""

    n_works_compared: int
    n_works_first_only: int
    n_works_second_only: int
    n_works_none_by_both: int  # compared works where neither coder entered a warning
    n_other_first: int  # `other` entries, not matched between the coders
    n_other_second: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Disagreement:
    imdb_id: str
    unit: str
    warning: str
    field: str  # `entry` when one coder has the entry and the other not
    first: str
    second: str


# ------------------------------------------------------------------------------------- reading


def _get_object(value: object, where: str) -> Mapping[str, object]:
    if not isinstance(value, dict):
        msg = f"{where}: expected a JSON object, got {value!r}"
        raise TypeError(msg)
    return cast("dict[str, object]", value)  # JSON object keys are strings; object takes any value


def _get_list(value: object, where: str) -> list[object]:
    if not isinstance(value, list):
        msg = f"{where}: expected a list, got {value!r}"
        raise TypeError(msg)
    return cast("list[object]", value)  # a JSON array; object takes any value


def _get_str(value: object, where: str) -> str:
    if not isinstance(value, str):
        msg = f"{where}: expected a string, got {value!r}"
        raise TypeError(msg)
    return value


def _get_int(value: object, where: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool):
        msg = f"{where}: expected a whole number, got {value!r}"
        raise TypeError(msg)
    return value


def _get_key(mapping: Mapping[str, object], key: str, where: str) -> object:
    if key not in mapping:
        msg = f"{where}: {key} missing"
        raise ValueError(msg)
    return mapping[key]


def _read_json(path: Path) -> Mapping[str, object]:
    with path.open(encoding="utf-8") as handle:
        return _get_object(json.load(handle), str(path))


def read_facts(path: Path) -> FactsIndex:
    """The units, action orders and participant ids of a work's fact coding."""
    facts = _read_json(path)
    where = str(path)
    units = [
        _get_object(unit, f"{where} units") for unit in _get_list(_get_key(facts, "units", where), where)
    ]
    actions = [
        _get_object(act, f"{where} actions") for act in _get_list(_get_key(facts, "actions", where), where)
    ]
    participants = [
        _get_object(participant, f"{where} participants")
        for participant in _get_list(_get_key(facts, "participants", where), where)
    ]
    labels = [_get_str(_get_key(unit, "label", f"{where} unit"), f"{where} unit label") for unit in units]
    _get_list(_get_key(facts, "fields", where), where)
    return FactsIndex(
        imdb_id=_get_str(_get_key(facts, "imdb_id", where), f"{where} imdb_id"),
        units=tuple(labels),
        orders=frozenset(
            _get_int(_get_key(act, "order", f"{where} action"), f"{where} order") for act in actions
        ),
        participants=frozenset(
            _get_str(_get_key(participant, "id", f"{where} participant"), f"{where} participant id")
            for participant in participants
        ),
        driving=frozendict(
            {label: frozenset(list_driving_fields(facts, label)) for label in labels or [NOT_APPLICABLE]}
        ),
    )


# ------------------------------------------------------------------------------------ checking


def _find_nulls(value: object, where: str) -> list[str]:
    if value is None:
        return [f"{where}: null"]
    if isinstance(value, dict):
        return [error for key, item in value.items() for error in _find_nulls(item, f"{where}.{key}")]
    if isinstance(value, list):
        return [error for index, item in enumerate(value) for error in _find_nulls(item, f"{where}[{index}]")]
    return []


def _is_text(value: object) -> bool:
    return isinstance(value, str) and value.strip() != ""


def _is_order(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _check_unit(unit: object, facts: FactsIndex, where: str) -> list[str]:
    if not facts.units:
        return [] if unit == NOT_APPLICABLE else [f"{where}: unit {unit!r}: the work is not coded in units"]
    is_unit = isinstance(unit, str) and unit in facts.units
    return [] if is_unit else [f"{where}: unit {unit!r}: not a unit of the fact coding"]


def _check_references(entry: Mapping[str, object], facts: FactsIndex, where: str) -> list[str]:
    errors = []
    acts = entry.get("acts")
    if not isinstance(acts, list) or not all(map(_is_order, acts)):
        errors.append(f"{where}: acts must be a list of action orders, got {acts!r}")
    else:
        errors += [
            f"{where}: act {order} is not in the fact coding" for order in acts if order not in facts.orders
        ]
    agents = entry.get("agents")
    if not isinstance(agents, list) or not all(isinstance(agent, str) for agent in agents):
        errors.append(f"{where}: agents must be a list of participant ids, got {agents!r}")
    else:
        errors += [
            f"{where}: agent {agent!r} is not in the fact coding"
            for agent in agents
            if agent not in facts.participants
        ]
    return errors


def _check_warning(entry: Mapping[str, object], where: str) -> list[str]:
    errors = []
    warning = entry.get("warning")
    if not isinstance(warning, str) or warning not in CODES:
        errors.append(f"{where}: warning {warning!r} is not a code of the sheet")
    other_warning = entry.get("other_warning")
    if warning == Code.OTHER and (not _is_text(other_warning) or other_warning == NOT_APPLICABLE):
        errors.append(f"{where}: other needs other_warning, a general sentence")
    if warning != Code.OTHER and other_warning != NOT_APPLICABLE:
        errors.append(f"{where}: other_warning is only for other (write not_applicable)")
    return errors


def _check_story_field(entry: Mapping[str, object], facts: FactsIndex, where: str) -> list[str]:
    """The fields of the danger drive the story of its unit, and `framing` is asked of genetics only."""
    fields, unit = entry.get(STORY_FIELD), entry.get("unit")
    if not isinstance(fields, list) or not fields or not all(isinstance(field, str) for field in fields):
        return [f"{where}: field must be a list of the fields the danger is attached to, got {fields!r}"]
    driving = facts.driving.get(unit, frozenset()) if isinstance(unit, str) else frozenset()
    errors = [
        f"{where}: field {field!r} does not drive the story of its unit"
        for field in fields
        if field not in driving
    ]
    errors += [f"{where}: {error}" for error in check_field_names(fields)]
    if (entry.get("framing") == NOT_APPLICABLE) == (Field.GENETIC in fields):
        errors.append(f"{where}: framing is not_applicable without the field genetic, and only then")
    return errors


def _check_entry(entry: Mapping[str, object], facts: FactsIndex, where: str) -> list[str]:
    errors = [f"{where}: {field} missing" for field in sorted(ENTRY_FIELDS - set(entry))]
    errors += [f"{where}: unknown field {field}" for field in sorted(set(entry) - ENTRY_FIELDS)]
    errors += _check_warning(entry, where)
    for field, allowed in CLOSED_FIELDS.items():
        value = entry.get(field)
        if field in entry and (not isinstance(value, str) or value not in allowed):
            errors.append(f"{where}: {field} {value!r} not in {sorted(allowed)}")
    if "sentence" in entry and not _is_text(entry["sentence"]):
        errors.append(f"{where}: sentence is empty")
    evidence = entry.get("evidence")
    if (
        not isinstance(evidence, list)
        or not 1 <= len(evidence) <= MAX_EVIDENCE
        or not all(map(_is_text, evidence))
    ):
        errors.append(f"{where}: evidence needs one or two lines, got {evidence!r}")
    errors += _check_unit(entry.get("unit"), facts, where)
    errors += _check_story_field(entry, facts, where)
    errors += _check_references(entry, facts, where)
    return errors


def _check_top(coding: Mapping[str, object], imdb_id: str, entries: object) -> list[str]:
    errors = [f"{imdb_id}: {field} missing" for field in sorted(TOP_FIELDS - set(coding))]
    errors += [f"{imdb_id}: unknown field {field}" for field in sorted(set(coding) - TOP_FIELDS)]
    if coding.get("imdb_id") != imdb_id:
        errors.append(f"{imdb_id}: the file says imdb_id {coding.get('imdb_id')!r}")
    if not isinstance(entries, list):
        return [*errors, f"{imdb_id}: entries must be a list"]
    none_reason = coding.get("none_reason")
    if not entries and (not _is_text(none_reason) or none_reason == NOT_APPLICABLE):
        errors.append(f"{imdb_id}: no entries, so none_reason needs a sentence")
    if entries and none_reason != NOT_APPLICABLE:
        errors.append(f"{imdb_id}: none_reason is only for a coding with no entries (write not_applicable)")
    if not isinstance(coding.get("doubts"), list):
        errors.append(f"{imdb_id}: doubts must be a list")
    return errors


def check_coding(coding: object, facts: FactsIndex) -> tuple[str, ...]:
    """Every error in one coder's file for one work, as lines; an empty tuple when it is right."""
    imdb_id = facts.imdb_id
    if not isinstance(coding, dict):
        return (f"{imdb_id}: the file is not a JSON object",)
    entries = coding.get("entries")
    errors = _find_nulls(coding, imdb_id) + _check_top(coding, imdb_id, entries)
    if not isinstance(entries, list):
        return tuple(errors)
    n_entries_by_key: Counter[tuple[str, str]] = Counter()
    for number, entry in enumerate(entries, start=1):
        where = f"{imdb_id} entry {number}"
        if not isinstance(entry, dict):
            errors.append(f"{where}: not a JSON object")
            continue
        errors += _check_entry(entry, facts, where)
        warning, unit = entry.get("warning"), entry.get("unit")
        if warning != Code.OTHER and isinstance(warning, str) and isinstance(unit, str):
            n_entries_by_key[warning, unit] += 1
    errors += [
        f"{imdb_id}: {warning} [{unit}] entered twice (W7)"
        for (warning, unit), n_entries in n_entries_by_key.items()
        if n_entries > 1
    ]
    return tuple(errors)


# ----------------------------------------------------------------------------------- agreement


def get_compared(entry: Mapping[str, object], field: str) -> str:
    """A compared field of a checked entry as one value: the order of the story's fields does not count."""
    value = entry[field]
    return "+".join(sort_fields(map(str, value))) if isinstance(value, list) else str(value)


def _parse_entries(coding: Mapping[str, object]) -> tuple[Entry, ...]:
    """The entries of a file that has passed the check."""
    imdb_id = _get_str(_get_key(coding, "imdb_id", "a warnings file"), "a warnings file's imdb_id")
    entries = []
    for number, item in enumerate(_get_list(_get_key(coding, "entries", imdb_id), imdb_id), start=1):
        where = f"{imdb_id} entry {number}"
        entry = _get_object(item, where)
        entries.append(
            Entry(
                imdb_id=imdb_id,
                unit=_get_str(_get_key(entry, "unit", where), f"{where} unit"),
                warning=Code(_get_str(_get_key(entry, "warning", where), f"{where} warning")),
                other_warning=_get_str(_get_key(entry, "other_warning", where), f"{where} other_warning"),
                sentence=_get_str(_get_key(entry, "sentence", where), f"{where} sentence"),
                fields=frozendict({field: get_compared(entry, field) for field in COMPARED_FIELDS}),
            )
        )
    return tuple(entries)


def _make_index(codings: Iterable[Mapping[str, object]]) -> dict[tuple[str, str, Code], Entry]:
    """The entries under a listed code, by work, unit and code; W7 allows one each, so a second is
    an error, never an overwrite."""
    index: dict[tuple[str, str, Code], Entry] = {}
    for coding in codings:
        for entry in _parse_entries(coding):
            if entry.warning == Code.OTHER:
                continue
            key = (entry.imdb_id, entry.unit, entry.warning)
            if key in index:
                msg = f"{entry.imdb_id}: {entry.warning} [{entry.unit}] entered twice (W7)"
                raise ValueError(msg)
            index[key] = entry
    return index


def _get_others(codings: Iterable[Mapping[str, object]]) -> list[Entry]:
    return [entry for coding in codings for entry in _parse_entries(coding) if entry.warning == Code.OTHER]


def calc_agreement(
    first: Sequence[Mapping[str, object]], second: Sequence[Mapping[str, object]]
) -> tuple[AgreementRow, ...]:
    """How far the two coders agree: on which listed warnings each work has, then on each field of
    the entries both made. `other` entries are not matched (their sentences differ); `RunCounts`
    counts them and they go to the adjudicator as disagreements."""
    index_first, index_second = _make_index(first), _make_index(second)
    shared = sorted(index_first.keys() & index_second.keys())
    n_either = len(index_first.keys() | index_second.keys())
    rows = [AgreementRow(field="entry", n_pairs=n_either, n_equal=len(shared), alpha=math.nan)]
    for field in COMPARED_FIELDS:
        pairs = [(index_first[key].fields[field], index_second[key].fields[field]) for key in shared]
        n_equal = sum(value_first == value_second for value_first, value_second in pairs)
        rows.append(
            AgreementRow(
                field=field, n_pairs=len(pairs), n_equal=n_equal, alpha=practitioners.calc_alpha(pairs)
            )
        )
    return tuple(rows)


def count_run(
    first: Mapping[str, Mapping[str, object]], second: Mapping[str, Mapping[str, object]]
) -> RunCounts:
    """The works compared and left out, and the `other` entries, of two coders' codings by work."""
    compared = first.keys() & second.keys()
    n_none = sum(
        not _parse_entries(first[imdb_id]) and not _parse_entries(second[imdb_id]) for imdb_id in compared
    )
    return RunCounts(
        n_works_compared=len(compared),
        n_works_first_only=len(first.keys() - second.keys()),
        n_works_second_only=len(second.keys() - first.keys()),
        n_works_none_by_both=n_none,
        n_other_first=len(_get_others(first[imdb_id] for imdb_id in compared)),
        n_other_second=len(_get_others(second[imdb_id] for imdb_id in compared)),
    )


def find_disagreements(
    first: Sequence[Mapping[str, object]], second: Sequence[Mapping[str, object]]
) -> tuple[Disagreement, ...]:
    """Every listed entry only one coder made, every field the two give differently, and every
    `other` entry, sorted by work, unit, warning and field."""
    index_first, index_second = _make_index(first), _make_index(second)
    rows = []
    for key in index_first.keys() | index_second.keys():
        imdb_id, unit, warning = key
        entry_first, entry_second = index_first.get(key), index_second.get(key)
        if entry_first is None or entry_second is None:
            rows.append(
                Disagreement(
                    imdb_id=imdb_id,
                    unit=unit,
                    warning=warning,
                    field="entry",
                    first=entry_first.sentence if entry_first is not None else ABSENT,
                    second=entry_second.sentence if entry_second is not None else ABSENT,
                )
            )
            continue
        rows += [
            Disagreement(
                imdb_id=imdb_id,
                unit=unit,
                warning=warning,
                field=field,
                first=entry_first.fields[field],
                second=entry_second.fields[field],
            )
            for field in COMPARED_FIELDS
            if entry_first.fields[field] != entry_second.fields[field]
        ]
    rows += [
        Disagreement(
            imdb_id=e.imdb_id,
            unit=e.unit,
            warning=e.warning,
            field="entry",
            first=e.other_warning,
            second=ABSENT,
        )
        for e in _get_others(first)
    ]
    rows += [
        Disagreement(
            imdb_id=e.imdb_id,
            unit=e.unit,
            warning=e.warning,
            field="entry",
            first=ABSENT,
            second=e.other_warning,
        )
        for e in _get_others(second)
    ]
    return tuple(
        sorted(rows, key=lambda row: (row.imdb_id, row.unit, row.warning, row.field, row.first, row.second))
    )


# ------------------------------------------------------------------------------------- writing


def _format_alpha(alpha: float) -> str:
    return NOT_APPLICABLE if math.isnan(alpha) else f"{alpha:.3f}"


def write_agreement(rows: Iterable[AgreementRow], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("field", "n_pairs", "n_equal", "alpha"))
        writer.writerows((row.field, row.n_pairs, row.n_equal, _format_alpha(row.alpha)) for row in rows)


def write_counts(counts: RunCounts, path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("count", "n"))
        writer.writerows((name, getattr(counts, name)) for name in RunCounts.__dataclass_fields__)


def write_disagreements(rows: Iterable[Disagreement], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("imdb_id", "unit", "warning", "field", "first", "second"))
        writer.writerows(
            (row.imdb_id, row.unit, row.warning, row.field, row.first, row.second) for row in rows
        )


def format_works(works: Iterable[tuple[str, str, FactsIndex]], codings: Path, dossiers: Path) -> str:
    """The prompt's {WORKS} block: one line per work with its files and units, in story order;
    `codings` and `dossiers` are the folders as the prompt names them (relative to the project root)."""
    lines = []
    for imdb_id, title, facts in works:
        units = ", ".join(facts.units) or "none (the whole work: unit not_applicable)"
        lines.append(
            f"- {imdb_id} {title}: {dossiers / imdb_id}.md, {dossiers / imdb_id}.enrichment.md, "
            f"{codings / imdb_id / 'facts.json'}; units: {units}"
        )
    return "\n".join(lines)


# -------------------------------------------------------------------------------------- running


def _name_folder(folder: Path) -> Path:
    """A folder as the prompts name it: relative to the project root."""
    return folder.resolve().relative_to(ROOT) if folder.is_absolute() else folder


def run_list(ids: Sequence[str], codings: Path, dossiers: Path) -> str:
    works = []
    for imdb_id in ids:
        path = codings / imdb_id / "facts.json"
        title = _get_str(_get_key(_read_json(path), "title", str(path)), f"{path} title")
        works.append((imdb_id, title, read_facts(path)))
    return format_works(works, _name_folder(codings), _name_folder(dossiers))


def _check_file(path: Path, codings: Path) -> tuple[str, ...]:
    imdb_id = path.name.removesuffix(".warnings.json")
    return check_coding(_read_json(path), read_facts(codings / imdb_id / "facts.json"))


def run_check(folder: Path, codings: Path) -> tuple[int, tuple[str, ...]]:
    """The number of files in `folder` and every error in them."""
    paths = sorted(folder.glob("*.warnings.json"))
    if not paths:
        msg = f"{folder}: no <imdb_id>.warnings.json file"
        raise FileNotFoundError(msg)
    return len(paths), tuple(error for path in paths for error in _check_file(path, codings))


def _read_codings(folders: Iterable[Path], codings: Path) -> dict[str, Mapping[str, object]]:
    """One coder's files by work, each checked; a work in two folders, or any error, stops the run."""
    by_work: dict[str, Mapping[str, object]] = {}
    where_found: dict[str, Path] = {}
    for folder in folders:
        for path in sorted(folder.glob("*.warnings.json")):
            imdb_id = path.name.removesuffix(".warnings.json")
            if imdb_id in where_found:
                msg = f"{imdb_id} is in two folders of one coder: {where_found[imdb_id]} and {path}"
                raise ValueError(msg)
            errors = _check_file(path, codings)
            if errors:
                msg = f"{path} fails the check; run `check` on its folder:\n" + "\n".join(errors)
                raise ValueError(msg)
            where_found[imdb_id] = path
            by_work[imdb_id] = _read_json(path)
    return by_work


def _find_folders(run: Path, pattern: re.Pattern[str]) -> list[Path]:
    folders = sorted(path for path in run.iterdir() if path.is_dir() and pattern.fullmatch(path.name))
    if not folders:
        msg = f"{run}: no folder named like {pattern.pattern}"
        raise FileNotFoundError(msg)
    return folders


def run_agree(
    run: Path, codings: Path
) -> tuple[RunCounts, tuple[AgreementRow, ...], tuple[Disagreement, ...]]:
    """Reads and checks the two coders' files, and writes the run's agreement, counts and
    disagreements."""
    first = _read_codings(_find_folders(run, FIRST_FOLDER), codings)
    second = _read_codings(_find_folders(run, SECOND_FOLDER), codings)
    compared = sorted(first.keys() & second.keys())
    counts = count_run(first, second)
    agreement = calc_agreement([first[i] for i in compared], [second[i] for i in compared])
    disagreements = find_disagreements([first[i] for i in compared], [second[i] for i in compared])
    write_agreement(agreement, run / "agreement.csv")
    write_counts(counts, run / "counts.csv")
    write_disagreements(disagreements, run / "disagreements.csv")
    return counts, agreement, disagreements


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    list_parser = commands.add_parser("list", help="the works and their units, for the prompt")
    list_parser.add_argument("ids", nargs="+")
    list_parser.add_argument("--dossiers", type=Path, required=True, help="where <imdb_id>.md is")
    check_parser = commands.add_parser("check", help="check the coders' files in a folder")
    check_parser.add_argument("folder", type=Path)
    for sub in (list_parser, check_parser):
        sub.add_argument("--codings", type=Path, default=CODINGS, help="where <imdb_id>/facts.json is")
    commands.add_parser("agree", help="the two coders' agreement in a run").add_argument("run", type=Path)
    args = parser.parse_args()
    match args.command:
        case "list":
            print(run_list(args.ids, args.codings, args.dossiers))
        case "check":
            n_files, errors = run_check(args.folder, args.codings)
            print("\n".join(errors) if errors else "no errors")
            print(f"{n_files} files, {len(errors)} errors")
            if errors:
                sys.exit(1)
        case "agree":
            counts, agreement, disagreements = run_agree(args.run, CODINGS)
            print(
                f"{counts.n_works_compared} works coded by both ({counts.n_works_none_by_both} with no warning from either); "
                f"{counts.n_works_first_only} by c1 only, {counts.n_works_second_only} by c2 only; "
                f"other entries not matched: c1 {counts.n_other_first}, c2 {counts.n_other_second}"
            )
            for row in agreement:
                print(
                    f"{row.field:10s} {row.n_equal:4d} of {row.n_pairs:4d}  alpha {_format_alpha(row.alpha)}"
                )
            print(f"{len(disagreements)} disagreements")
        case other:
            msg = f"unknown command {other!r}"
            raise ValueError(msg)


if __name__ == "__main__":
    main()
