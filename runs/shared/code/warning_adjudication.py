"""The warnings adjudication: the cases the two coders differ on, put to an adjudicator, and the
merge of the adjudicator's decisions with what the coders agree on.

Moved from the trial's scratch script `runs/codification/warnings_trial/adjudicate.py` (2026-12-21;
`runs/codification/pending_problems.md`). The adjudicator reads only the cases, not whole files,
which kept an adjudicator at about 60,000 tokens in the trial. `runs/shared/code/codify.py` calls these
functions (`render --stage warnings --role adjudicator`, `warnings-merge`); the adjudicator's prompt
is `runs/shared/prompts/warnings_adjudicate.md`.

A case is an entry only one coder made, an entry both made whose closed fields differ, or an
`other` entry (never matched: the coders word them differently). Its id is `<imdb_id>-<n>`, `n`
counting the pairs of entries in the first coder's order; `make_case_keys` records which entry each
id names, so that a coder file changed after the adjudication cannot shift a decision onto another
entry. The decisions file holds, for every case, `{"keep": "yes" | "no", "set": {field: value},
"why": "...", "none_reason"?: "...", "text_from"?: "coder_1" | "coder_2"}`: `set` gives a value for
every field the coders differ in (`{}` when nothing changes); `text_from` says whose sentence and
evidence an entry both made keeps (coder 1's unless given).

The coder files must have passed `warning_coding.check_coding` first; the merged file is checked
again by the caller.
"""

import enum
from collections.abc import Iterable, Mapping, Sequence
from collections.abc import Set as AbstractSet
from dataclasses import dataclass

from story_fields import FIELDS, check_field_names
from warning_coding import (
    CLOSED_FIELDS,
    CODES,
    COMPARED_FIELDS,
    NOT_APPLICABLE,
    STORY_FIELD,
    Code,
    get_compared,
)

# Fields a decision may set: the compared ones, and the code of an `other` entry moved under one.
SETTABLE = frozenset({*COMPARED_FIELDS, "warning", "other_warning"})

type Entry = Mapping[str, object]
type Coding = Mapping[str, object]


class Coder(enum.StrEnum):
    FIRST = "coder_1"
    SECOND = "coder_2"


BOTH = "both"


@dataclass(frozen=True, slots=True, kw_only=True)
class Case:
    case_id: str
    first: Entry | None
    second: Entry | None
    differs: tuple[str, ...]  # the compared fields, when both coders made the entry


@dataclass(frozen=True, slots=True, kw_only=True)
class Decision:
    keep: bool
    values: Mapping[str, object]  # texts, and for `field` a list of the story's fields
    why: str
    none_reason: str = NOT_APPLICABLE
    text_from: Coder = Coder.FIRST


@dataclass(frozen=True, slots=True, kw_only=True)
class Settled:
    """A work's settled warnings, as its `<imdb_id>.warnings.json` holds them."""

    imdb_id: str
    coder: str
    entries: tuple[Mapping[str, object], ...]
    none_reason: str
    doubts: tuple[object, ...]


# ------------------------------------------------------------------------------------ reading


def _get_list(coding: Coding, key: str) -> list[object]:
    items = coding[key]
    if not isinstance(items, list):
        msg = f"{coding['imdb_id']}: {key} is not a list"
        raise TypeError(msg)
    return [*items]


def _get_entries(coding: Coding) -> list[Entry]:
    entries: list[Entry] = []
    for item in _get_list(coding, "entries"):
        if not isinstance(item, dict):
            msg = f"{coding['imdb_id']}: an entry is not an object: {item!r}"
            raise TypeError(msg)
        entries.append(item)
    return entries


def _parse_decision(case_id: str, item: object, where: str) -> Decision:
    place = f"{where} {case_id}"
    if not isinstance(item, dict):
        msg = f"{place}: not an object"
        raise ValueError(msg)  # noqa: TRY004 (a malformed decisions file is a value error of the file)
    missing = [key for key in ("keep", "set", "why") if key not in item]
    if missing:
        msg = f"{place}: missing {', '.join(missing)}"
        raise ValueError(msg)
    if item["keep"] not in ("yes", "no"):
        msg = f"{place}: keep must be yes or no, not {item['keep']!r}"
        raise ValueError(msg)
    values = item["set"]
    if not isinstance(values, dict) or not all(
        isinstance(value, str) or name == STORY_FIELD for name, value in values.items()
    ):
        msg = f"{place}: set must map fields to values, not {values!r}"
        raise ValueError(msg)
    texts = {key: item[key] for key in ("why", "none_reason") if key in item}
    if not all(isinstance(text, str) for text in texts.values()):
        msg = f"{place}: why and none_reason must be texts"
        raise ValueError(msg)
    text_from = item.get("text_from", Coder.FIRST)
    if text_from not in tuple(Coder):
        msg = f"{place}: text_from must be coder_1 or coder_2, not {text_from!r}"
        raise ValueError(msg)
    return Decision(
        keep=item["keep"] == "yes",
        values=frozendict(values),
        why=str(texts["why"]),
        none_reason=str(texts["none_reason"]) if "none_reason" in texts else NOT_APPLICABLE,
        text_from=Coder(text_from),
    )


def parse_decisions(raw: Mapping[str, object], where: str) -> frozendict[str, Decision]:
    """The adjudicator's decisions file, as read from its JSON; `where` names the file."""
    return frozendict({case_id: _parse_decision(case_id, item, where) for case_id, item in raw.items()})


# ------------------------------------------------------------------------------------- cases


def _get_key(entry: Entry) -> tuple[object, object]:
    return (entry["unit"], entry["warning"])


def _index_listed(coding: Coding) -> dict[tuple[object, object], Entry]:
    """A coder's entries under a listed code, by unit and code; W7 allows one each."""
    index: dict[tuple[object, object], Entry] = {}
    for entry in _get_entries(coding):
        if entry["warning"] == Code.OTHER:
            continue
        if _get_key(entry) in index:
            msg = f"{coding['imdb_id']}: {entry['warning']} twice in unit {entry['unit']}"
            raise ValueError(msg)
        index[_get_key(entry)] = entry
    return index


def pair_entries(first: Coding, second: Coding) -> tuple[tuple[Entry | None, Entry | None], ...]:
    """The two coders' entries matched by unit and code, in the first coder's order, then the second
    coder's unmatched ones; an `other` entry is never matched. A code entered twice in a unit by one
    coder is an error."""
    _index_listed(first)
    unmatched = _index_listed(second)
    pairs: list[tuple[Entry | None, Entry | None]] = []
    for entry in _get_entries(first):
        match = unmatched.pop(_get_key(entry), None) if entry["warning"] != Code.OTHER else None
        pairs.append((entry, match))
    pairs += [
        (None, entry)
        for entry in _get_entries(second)
        if entry["warning"] == Code.OTHER or _get_key(entry) in unmatched
    ]
    return tuple(pairs)


def find_cases(imdb_id: str, first: Coding, second: Coding) -> tuple[Case, ...]:
    """The pairs the adjudicator decides: one side missing, or closed fields that differ."""
    cases = []
    for number, (one, two) in enumerate(pair_entries(first, second), start=1):
        differs = tuple(
            f
            for f in COMPARED_FIELDS
            if one is not None and two is not None and get_compared(one, f) != get_compared(two, f)
        )
        if one is None or two is None or differs:
            cases.append(Case(case_id=f"{imdb_id}-{number}", first=one, second=two, differs=differs))
    return tuple(cases)


def make_case_keys(cases: Iterable[Case]) -> frozendict[str, str]:
    """Which entry each case id names: `unit|code|side`, side `both`, `coder_1` or `coder_2`."""
    keys = {}
    for case in cases:
        shown = case.first if case.first is not None else case.second
        assert shown is not None  # a case has at least one side
        side = (
            BOTH
            if case.first is not None and case.second is not None
            else (Coder.FIRST if case.first is not None else Coder.SECOND)
        )
        keys[case.case_id] = f"{shown['unit']}|{shown['warning']}|{side}"
    return frozendict(keys)


def _format_entry(entry: Entry) -> list[str]:
    lines = [f"  - sentence: {entry['sentence']}"]
    if entry["warning"] == Code.OTHER:
        lines.append(f"  - general warning: {entry['other_warning']}")
    lines.append("  - " + ", ".join(f"{f}: {get_compared(entry, f)}" for f in COMPARED_FIELDS))
    lines.append(f"  - acts {entry['acts']}, agents {entry['agents']}")
    evidence = entry["evidence"]
    shown = " / ".join(map(str, evidence)) if isinstance(evidence, list) else str(evidence)
    lines.append(f"  - evidence: {shown}")
    return lines


def _format_work(imdb_id: str, title: str, first: Coding, second: Coding) -> list[str]:
    lines = [f"# {imdb_id} {title}", ""]
    agreed = [
        f"- {one['unit']}: {one['warning']} ({one['sentence']})"
        for one, two in pair_entries(first, second)
        if one is not None and two is not None
    ]
    lines += ["Entries both coders made:", *agreed] if agreed else ["No entry made by both coders."]
    for case in find_cases(imdb_id, first, second):
        shown = case.first if case.first is not None else case.second
        assert shown is not None  # a case has at least one side
        lines += ["", f"## {case.case_id}: unit {shown['unit']}, {shown['warning']}"]
        if case.differs:
            assert case.first is not None  # differs only when both are there
            assert case.second is not None
            lines.append(
                "Differ in: "
                + "; ".join(
                    f"**{f}**: {get_compared(case.first, f)} | {get_compared(case.second, f)}"
                    for f in case.differs
                )
            )
        else:
            lines.append(f"Entered by coder {1 if case.first is not None else 2} only.")
        for number, entry in ((1, case.first), (2, case.second)):
            if entry is not None:
                lines += [f"- coder {number}:", *_format_entry(entry)]
    for number, coding in ((1, first), (2, second)):
        if coding["doubts"]:
            lines += ["", f"Doubts of coder {number}: {coding['doubts']}"]
    return [*lines, ""]


def format_cases(works: Iterable[tuple[str, str, Coding, Coding]]) -> str:
    """The adjudicator's `cases.md`: for each work with cases, what both coders entered and each case."""
    lines: list[str] = []
    for imdb_id, title, first, second in works:
        if find_cases(imdb_id, first, second):
            lines += _format_work(imdb_id, title, first, second)
    return "\n".join(lines)


# ------------------------------------------------------------------------------------- merge


def check_decision_ids(decisions: Mapping[str, Decision], case_ids: AbstractSet[str]) -> None:
    """An adjudicator's decisions name only cases of its own works."""
    stray = sorted(set(decisions) - case_ids)
    if stray:
        msg = f"decisions for no case of these works: {stray}"
        raise ValueError(msg)


def _is_story_field(value: object) -> bool:
    return (
        isinstance(value, list)
        and bool(value)
        and all(field in FIELDS for field in value)
        and not check_field_names(value)
    )


def _check_decisions(cases: Sequence[Case], decisions: Mapping[str, Decision], imdb_id: str) -> None:
    wanted = {case.case_id for case in cases}
    given = {case_id for case_id in decisions if case_id.rsplit("-", 1)[0] == imdb_id}
    if wanted - given:
        msg = f"{imdb_id}: no decision for {sorted(wanted - given)}"
        raise ValueError(msg)
    if given - wanted:
        msg = f"{imdb_id}: decisions for no such case: {sorted(given - wanted)}"
        raise ValueError(msg)
    for case in cases:
        decision = decisions[case.case_id]
        unset = [f for f in case.differs if f not in decision.values]
        if decision.keep and unset:
            msg = f"{case.case_id}: the decision sets no value for {unset}"
            raise ValueError(msg)
        for name, value in decision.values.items():
            allowed = CLOSED_FIELDS.get(name)  # None: a field with no closed list
            if (
                name not in SETTABLE
                or (allowed is not None and value not in allowed)
                or (name == "warning" and value not in CODES)
                or (name == STORY_FIELD and not _is_story_field(value))
            ):
                msg = f"{case.case_id}: cannot set {name} to {value!r}"
                raise ValueError(msg)


def _get_items[T](entry: Entry, key: str, kind: type[T], imdb_id: str) -> list[T]:
    """A list field of an entry (`acts`: ints, `agents`: ids), each item of the given type."""
    value = entry[key]
    if not isinstance(value, list) or not all(isinstance(item, kind) for item in value):
        msg = f"{imdb_id}: {key} of {entry['warning']} is not a list of {kind.__name__}: {value!r}"
        raise TypeError(msg)
    return [item for item in value if isinstance(item, kind)]


def _make_entry(one: Entry | None, two: Entry | None, decision: Decision, imdb_id: str) -> dict[str, object]:
    base = two if (one is None or (decision.text_from == Coder.SECOND and two is not None)) else one
    assert base is not None  # a pair has at least one side
    merged = dict(base)
    if one is not None and two is not None:
        acts = _get_items(one, "acts", int, imdb_id) + _get_items(two, "acts", int, imdb_id)
        agents = _get_items(one, "agents", str, imdb_id) + _get_items(two, "agents", str, imdb_id)
        merged["acts"] = sorted(set(acts))
        merged["agents"] = list(dict.fromkeys(agents))
    merged.update(decision.values)
    return merged


def _get_none_reason(first: Coding, second: Coding, decisions: Iterable[Decision], imdb_id: str) -> str:
    given = [str(c["none_reason"]) for c in (first, second) if c["none_reason"] != NOT_APPLICABLE]
    given += [d.none_reason for d in decisions if d.none_reason != NOT_APPLICABLE]
    if not given:
        msg = f"{imdb_id}: no entry is left and no none_reason is given"
        raise ValueError(msg)
    return given[0]


def merge_work(
    imdb_id: str, first: Coding, second: Coding, decisions: Mapping[str, Decision], label: str
) -> Settled:
    """The settled warnings of a work: every entry both coders made with the same fields (their
    acts and agents joined), and every case as its decision says."""
    cases = find_cases(imdb_id, first, second)
    _check_decisions(cases, decisions, imdb_id)
    agreed = Decision(keep=True, values={}, why="agreed")
    entries: list[dict[str, object]] = []
    for number, (one, two) in enumerate(pair_entries(first, second), start=1):
        case_id = f"{imdb_id}-{number}"
        decision = decisions.get(case_id, agreed)
        if not decision.keep:
            continue
        merged = _make_entry(one, two, decision, imdb_id)
        if merged["warning"] != Code.OTHER and any(_get_key(e) == _get_key(merged) for e in entries):
            msg = f"{imdb_id}: a second entry of {merged['warning']} in unit {merged['unit']}"
            raise ValueError(msg)
        entries.append(merged)
    used = [decisions[c.case_id] for c in cases]
    none_reason = NOT_APPLICABLE if entries else _get_none_reason(first, second, used, imdb_id)
    doubts = _get_list(first, "doubts") + (_get_list(second, "doubts") if cases else [])
    return Settled(
        imdb_id=imdb_id,
        coder=label,
        entries=tuple(frozendict(entry) for entry in entries),
        none_reason=none_reason,
        doubts=tuple(doubts),
    )


def make_settled_json(settled: Settled) -> dict[str, object]:
    """The settled warnings as the JSON of `<imdb_id>.warnings.json`."""
    return {
        "imdb_id": settled.imdb_id,
        "coder": settled.coder,
        "entries": [dict(entry) for entry in settled.entries],
        "none_reason": settled.none_reason,
        "doubts": list(settled.doubts),
    }
