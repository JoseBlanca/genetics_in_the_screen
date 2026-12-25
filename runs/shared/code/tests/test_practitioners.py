"""Tests of the practitioners step (code/practitioners.py)."""

import copy
import json
import math
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

import practitioners as P

ROOT = Path(__file__).resolve().parents[4]

type Change = Callable[[dict[str, Any]], object]


def _person(pid: str, **fields: object) -> dict[str, Any]:
    base = {
        "id": pid,
        "name": pid,
        "collectivity": "single",
        "mind": "person",
        "expertise": ["lay"],
        "units": ["not_applicable"],
    }
    return base | fields


def _scientist_row(
    pid: str, unit: str = "not_applicable", fields: tuple[str, ...] = ("genetic",)
) -> dict[str, Any]:
    return {"participant": pid, "unit": unit, "fields": list(fields), "weighs_people_first": "not_shown"}


def _facts() -> dict[str, Any]:
    return {
        "imdb_id": "tt1",
        "participants": [
            _person("SC", expertise=["scientist"]),
            _person("BO", expertise=["authority"]),
            _person("BY"),  # took a DNA test: not judged a practitioner, not on the judgements' list
            _person("CO", collectivity="group", expertise=["scientist"]),  # a company: not coded
            _person("DO", mind="sentient"),  # an animal: not coded
            _person("NA", expertise=["scientist"], units=["Arc A", "Ep 2"]),
            {"id": "ID", "abstract": "idea", "units": ["not_applicable"]},
        ],
    }


def _judgements() -> dict[str, Any]:
    rows = [_scientist_row(pid) for pid in ("SC", "BO", "CO", "DO")]
    return {
        "imdb_id": "tt1",
        "scientists": [
            *rows,
            _scientist_row("NA", "Arc A", ("medical", "genetic")),
            _scientist_row("NA", "Ep 2", ("none",)),
        ],
    }


def _people() -> tuple[P.Person, ...]:
    return P.find_people(_facts(), _judgements())


def test_people_are_the_individuals_the_judgements_list() -> None:
    assert [person.id for person in _people()] == ["SC", "BO", "NA"]


def test_a_person_in_units_has_one_record_per_unit_listed() -> None:
    people = {person.id: person for person in _people()}
    assert people["NA"].units == ("Arc A", "Ep 2")
    assert people["SC"].units == ("not_applicable",)


def test_a_judgements_row_for_a_participant_the_facts_lack_is_an_error() -> None:
    judgements = _judgements()
    judgements["scientists"].append(_scientist_row("XX"))
    with pytest.raises(ValueError, match="XX"):
        P.find_people(_facts(), judgements)


def test_the_prompt_lists_each_person_with_expertise_and_units() -> None:
    text = P.format_people(_people())
    assert "NA (NA; scientist; fields: genetic, medical; units: Arc A, Ep 2)" in text
    assert "BO (BO; authority; fields: genetic)" in text


def test_someone_who_does_the_work_of_no_field_is_listed_with_none() -> None:
    judgements = {"scientists": [_scientist_row("SC", fields=("none",))]}
    (person,) = P.find_people(_facts(), judgements)
    assert P.format_people([person]) == "SC (SC; scientist; fields: none)"


def _traits(capacity: str = "scientist", **overrides: str) -> dict[str, str]:
    values = dict.fromkeys(P.TRAITS, P.NOT_SHOWN)
    if capacity not in P.SCIENTIFIC_CAPACITIES:
        values |= dict.fromkeys(P.SCIENTIST_TRAITS, P.NOT_APPLICABLE)
    return values | {"capacity": capacity} | overrides


def _record(pid: str, unit: str = "not_applicable", **overrides: str) -> dict[str, Any]:
    traits = _traits(**overrides)
    unsaid = {P.NOT_SHOWN, P.NOT_APPLICABLE}
    evidence = {trait: "a line [dialogue]" for trait, value in traits.items() if value not in unsaid}
    return {"participant": pid, "unit": unit, "traits": traits, "evidence": evidence, "changes": []}


def _coding() -> dict[str, Any]:
    records = [_record("SC"), _record("BO", capacity="authority", overreach="overreaching")]
    records += [_record("NA", "Arc A", fixation="obsessive"), _record("NA", "Ep 2")]
    return {"imdb_id": "tt1", "coder": "c1", "records": records, "doubts": [], "proposals": []}


def test_a_correct_coding_has_no_errors() -> None:
    assert P.check_coding(_coding(), "tt1", _people()) == ()


def _errors_after(change: Change) -> str:
    coding = copy.deepcopy(_coding())
    change(coding)
    return " | ".join(P.check_coding(coding, "tt1", _people()))


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (lambda c: c["records"].pop(0), "SC"),
        (lambda c: c["records"].append(_record("BY")), "BY"),
        (lambda c: c["records"].append(_record("SC")), "twice"),
        (lambda c: c["records"][0]["traits"].pop("warmth"), "warmth"),
        (lambda c: c["records"][0]["traits"].update(mood="sad"), "mood"),
        (lambda c: c["records"][0]["traits"].update(warmth="tepid"), "tepid"),
        (lambda c: c["records"][0]["traits"].update(capacity="not_shown"), "capacity"),
        (lambda c: c["records"][2]["evidence"].pop("fixation"), "evidence"),
        (lambda c: c["records"][1]["traits"].update(warmth="not_shown"), "warmth"),
        (lambda c: c["records"][0]["traits"].update(warmth="not_applicable"), "not_applicable"),
        (
            lambda c: c["records"][1]["changes"].append(
                {"trait": "manner", "to": "eccentric", "when": "x", "evidence": "y"}
            ),
            "manner",
        ),
        (
            lambda c: c["records"][0]["changes"].append(
                {"trait": "fate", "to": "success", "when": "x", "evidence": "y"}
            ),
            "fate",
        ),
        (
            lambda c: c["records"][0]["changes"].append(
                {"trait": "warmth", "to": "hot", "when": "x", "evidence": "y"}
            ),
            "hot",
        ),
        (lambda c: c.update(doubts=None), "null"),
        (lambda c: c.update(imdb_id="tt2"), "tt2"),
    ],
    ids=[
        "person missing",
        "person not on the list",
        "record twice",
        "trait missing",
        "unknown trait",
        "unknown value",
        "capacity not shown",
        "no evidence",
        "a scientist-only trait for an authority",
        "not_applicable for a scientist",
        "change of a scientist-only trait for an authority",
        "change of an ending",
        "change to an unknown value",
        "null",
        "wrong work",
    ],
)
def test_a_wrong_coding_is_reported(change: Change, message: str) -> None:
    assert message in _errors_after(change)


def test_the_traits_match_the_sheet() -> None:
    sheet = (ROOT / "runs/shared/sheets/practitioners/practitioners.md").read_text(encoding="utf-8")
    assert P.read_sheet_traits(sheet) == P.TRAITS


def test_only_scientists_and_clinicians_get_the_scientist_traits() -> None:
    assert P.SCIENTIFIC_CAPACITIES == {"scientist", "clinician"}
    assert {"overreach", "attitude_to_own_work", "organisation", "capacity"}.isdisjoint(P.SCIENTIST_TRAITS)
    assert P.ENDING_TRAITS.isdisjoint(P.SCIENTIST_TRAITS)


@pytest.mark.parametrize(
    ("pairs", "alpha"),
    [
        ([("a", "a"), ("b", "b")], 1.0),
        ([("a", "a"), ("a", "b")], 0.0),
        ([("a", "b"), ("b", "a")], -0.5),
        ([("a", "a"), ("a", "a"), ("b", "b"), ("a", "b")], 0.5333333333333333),
    ],
)
def test_krippendorff_alpha_for_two_coders(pairs: list[tuple[str, str]], alpha: float) -> None:
    assert P.calc_alpha(pairs) == pytest.approx(alpha)


def test_alpha_is_nan_when_every_value_is_the_same() -> None:
    assert math.isnan(P.calc_alpha([("a", "a"), ("a", "a")]))
    assert math.isnan(P.calc_alpha([]))


def test_the_pairs_join_the_two_codings_by_person_and_unit() -> None:
    first = _coding()
    second = copy.deepcopy(first)
    second["records"].reverse()
    second["records"][0]["traits"]["fixation"] = "balanced"  # NA [Ep 2]
    pairs = P.pair_values([first], [second], "fixation")
    assert sorted(pairs) == [
        ("not_applicable", "not_applicable"),
        ("not_shown", "balanced"),
        ("not_shown", "not_shown"),
        ("obsessive", "obsessive"),
    ]


def test_a_person_coded_by_one_coder_only_is_left_out_of_the_pairs() -> None:
    second = copy.deepcopy(_coding())
    second["records"].pop(0)
    assert len(P.pair_values([_coding()], [second], "warmth")) == 3


def test_the_agreement_table_has_one_row_per_trait_with_its_counts() -> None:
    second = copy.deepcopy(_coding())
    second["records"][0]["traits"]["warmth"] = "cold"
    table = P.summarise_agreement([_coding()], [second])
    assert [row.trait for row in table] == list(P.TRAITS)
    warmth = next(row for row in table if row.trait == "warmth")
    assert (warmth.pairs, warmth.equal, warmth.both_shown) == (4, 3, 0)


def test_the_disagreements_list_each_differing_trait_with_both_evidence_lines() -> None:
    second = copy.deepcopy(_coding())
    second["records"][0]["traits"]["warmth"] = "cold"
    second["records"][0]["evidence"]["warmth"] = "cold line [dialogue]"
    rows = P.list_disagreements([_coding()], [second])
    assert rows == [
        {
            "imdb_id": "tt1",
            "participant": "SC",
            "unit": "not_applicable",
            "trait": "warmth",
            "coder1": "not_shown",
            "coder2": "cold",
            "evidence1": "",
            "evidence2": "cold line [dialogue]",
        }
    ]


@pytest.mark.parametrize(
    ("capacity", "error"), [("other", False), ("authority", True)], ids=["other", "authority"]
)
def test_not_applicable_for_who_does_no_genetic_work(capacity: str, error: bool) -> None:
    # organisation, attitude_to_own_work, overreach: not_applicable for capacity other (curator, 2026-12-22)
    coding = copy.deepcopy(_coding())
    record = coding["records"][1]
    record["traits"]["capacity"] = capacity
    for trait in ("organisation", "attitude_to_own_work", "overreach"):
        record["traits"][trait] = P.NOT_APPLICABLE
        record["evidence"].pop(trait, None)
    errors = " | ".join(P.check_coding(coding, "tt1", _people()))
    assert ("not_applicable" in errors) is error, errors


def test_the_disagreements_list_differing_changes_of_a_trait() -> None:
    # changes were left out of the list (feedback of batch 2, 2026-12-22)
    second = copy.deepcopy(_coding())
    second["records"][0]["changes"] = [
        {"trait": "warmth", "to": "cold", "when": "after the deaths", "evidence": "cold line [dialogue]"}
    ]
    rows = P.list_disagreements([_coding()], [second])
    assert rows == [
        {
            "imdb_id": "tt1",
            "participant": "SC",
            "unit": "not_applicable",
            "trait": "changes of warmth",
            "coder1": "none",
            "coder2": "cold (after the deaths)",
            "evidence1": "",
            "evidence2": "cold line [dialogue]",
        }
    ]


# ------------------------------------------- reading folders (pending_problems, 2026-12-20)


def _write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


def _codings_folder(root: Path) -> Path:
    codings = root / "codings"
    _write_json(codings / "tt1" / "facts.json", {**_facts(), "title": "One"})
    _write_json(codings / "tt1" / "judgements.json", _judgements())
    return codings


def test_check_reads_the_people_from_the_codings_folder_given(tmp_path: Path) -> None:
    codings = _codings_folder(tmp_path)
    _write_json(tmp_path / "out" / "tt1.practitioners.json", _coding())
    assert P.run_check(tmp_path / "out", codings) == (1, ())


def test_check_of_an_empty_folder_is_an_error(tmp_path: Path) -> None:
    (tmp_path / "out").mkdir()
    with pytest.raises(FileNotFoundError, match="no <imdb_id>.practitioners.json"):
        P.run_check(tmp_path / "out", _codings_folder(tmp_path))


def test_a_work_in_two_folders_of_one_coder_is_an_error(tmp_path: Path) -> None:
    for folder in ("c1_b01", "c1_b02"):
        _write_json(tmp_path / folder / "tt1.practitioners.json", _coding())
    with pytest.raises(ValueError, match="two folders"):
        P.read_codings([tmp_path / "c1_b01", tmp_path / "c1_b02"])


def test_a_person_and_unit_recorded_twice_is_an_error_when_pairing() -> None:
    twice = copy.deepcopy(_coding())
    twice["records"].append(copy.deepcopy(twice["records"][0]))
    with pytest.raises(ValueError, match="twice"):
        P.pair_values([twice], [_coding()], "warmth")


def test_check_reports_the_errors_of_every_file(tmp_path: Path) -> None:
    codings = _codings_folder(tmp_path)
    _write_json(codings / "tt2" / "facts.json", {**_facts(), "imdb_id": "tt2", "title": "Two"})
    _write_json(codings / "tt2" / "judgements.json", {**_judgements(), "imdb_id": "tt2"})
    _write_json(tmp_path / "out" / "tt1.practitioners.json", _coding())
    wrong = copy.deepcopy(_coding())
    wrong["imdb_id"] = "tt2"
    wrong["records"].pop(0)
    _write_json(tmp_path / "out" / "tt2.practitioners.json", wrong)
    n_files, errors = P.run_check(tmp_path / "out", codings)
    assert (n_files, errors) == (2, ("tt2: SC [not_applicable] has no record",))
