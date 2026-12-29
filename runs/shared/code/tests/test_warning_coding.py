"""Tests for code/warning_coding.py: the check of a warnings coder's file and the two coders' agreement."""

import copy
import csv
import dataclasses
import json
import math
import re
from pathlib import Path

import pytest

import warning_coding

ROOT = Path(__file__).resolve().parents[4]
SHEET = ROOT / "runs" / "shared" / "sheets" / "warnings" / "warnings.md"

FACTS = warning_coding.FactsIndex(
    imdb_id="tt1",
    units=(),
    orders=frozenset({1, 2, 3}),
    participants=frozenset({"MI", "DR"}),
    driving=frozendict({"not_applicable": frozenset({"genetic", "medical"})}),
)
FACTS_IN_UNITS = warning_coding.FactsIndex(
    imdb_id="tt2",
    units=("Wano", "Egghead"),
    orders=frozenset({1, 2}),
    participants=frozenset({"MI"}),
    driving=frozendict({"Wano": frozenset({"genetic"}), "Egghead": frozenset({"genetic"})}),
)


def _entry(**changes: object) -> dict[str, object]:
    entry: dict[str, object] = {
        "warning": "A3",
        "other_warning": "not_applicable",
        "field": ["genetic"],
        "unit": "not_applicable",
        "sentence": "A lab makes a plague and an army spreads it, killing a city.",
        "sufferers": "population",
        "weight": "central",
        "how": "shown",
        "stance": "endorsed",
        "framing": "genetic",
        "acts": [1, 3],
        "agents": ["MI"],
        "evidence": ["The army releases the virus [wikipedia_en]"],
    }
    entry.update(changes)
    return entry


def _coding(
    *entries: dict[str, object], imdb_id: str = "tt1", none_reason: str = "not_applicable"
) -> dict[str, object]:
    return {
        "imdb_id": imdb_id,
        "coder": "c1",
        "entries": list(entries),
        "none_reason": none_reason,
        "doubts": [],
    }


# ------------------------------------------------------------------------------------- the check


def test_a_right_coding_has_no_errors() -> None:
    assert warning_coding.check_coding(_coding(_entry(), _entry(warning="D1", acts=[2])), FACTS) == ()


def test_a_coding_with_no_entries_and_a_reason_has_no_errors() -> None:
    assert (
        warning_coding.check_coding(_coding(none_reason="Genetics is only a prize here (W4)."), FACTS) == ()
    )


def test_two_other_entries_are_allowed() -> None:
    other = _entry(
        warning="other", other_warning="People will trust a machine's reading of genes over a person."
    )
    assert warning_coding.check_coding(_coding(other, copy.deepcopy(other)), FACTS) == ()


def test_the_removed_emphasis_field_is_reported_as_unknown() -> None:
    # `emphasis` was dropped from the sheet (the curator, 2026-12-21).
    errors = warning_coding.check_coding(_coding(_entry(emphasis="yes")), FACTS)
    assert errors == ("tt1 entry 1: unknown field emphasis",)


def test_b10_a_forced_cure_of_a_difference_is_a_code() -> None:
    assert warning_coding.check_coding(_coding(_entry(warning="B10")), FACTS) == ()


def test_a_work_in_units_needs_its_unit_labels() -> None:
    coding = _coding(_entry(unit="Egghead", acts=[1]), _entry(unit="Wano", acts=[2]), imdb_id="tt2")
    assert warning_coding.check_coding(coding, FACTS_IN_UNITS) == ()


@pytest.mark.parametrize(
    ("coding", "error"),
    [
        (_coding(_entry(warning="A11")), "tt1 entry 1: warning 'A11' is not a code of the sheet"),
        (_coding(_entry(sufferers="everyone")), "tt1 entry 1: sufferers 'everyone' not in"),
        (_coding(_entry(how="sometimes")), "tt1 entry 1: how 'sometimes' not in"),
        (_coding(_entry(stance=None)), "tt1.entries[0].stance: null"),
        (_coding({k: v for k, v in _entry().items() if k != "how"}), "tt1 entry 1: how missing"),
        (_coding({k: v for k, v in _entry().items() if k != "evidence"}), "tt1 entry 1: evidence missing"),
        (_coding(_entry(colour="red")), "tt1 entry 1: unknown field colour"),
        (_coding(_entry(warning="other")), "tt1 entry 1: other needs other_warning"),
        (_coding(_entry(other_warning="People will...")), "tt1 entry 1: other_warning is only for other"),
        (_coding(_entry(), _entry(acts=[2])), "tt1: A3 [not_applicable] entered twice"),
        (_coding(_entry(acts=[1, 9])), "tt1 entry 1: act 9 is not in the fact coding"),
        (_coding(_entry(acts=["1"])), "tt1 entry 1: acts must be a list of action orders"),
        (_coding(_entry(acts=[True])), "tt1 entry 1: acts must be a list of action orders"),
        (_coding(_entry(agents=["ZZ"])), "tt1 entry 1: agent 'ZZ' is not in the fact coding"),
        (_coding(_entry(agents="MI")), "tt1 entry 1: agents must be a list of participant ids"),
        (_coding(_entry(unit="Egghead")), "tt1 entry 1: unit 'Egghead': the work is not coded in units"),
        (_coding(_entry(evidence=[])), "tt1 entry 1: evidence needs one or two lines"),
        (_coding(_entry(evidence=["a", "b", "c"])), "tt1 entry 1: evidence needs one or two lines"),
        (_coding(_entry(evidence=[3])), "tt1 entry 1: evidence needs one or two lines"),
        (_coding(_entry(sentence="")), "tt1 entry 1: sentence is empty"),
        (_coding(), "tt1: no entries, so none_reason needs a sentence"),
        (_coding(_entry(), none_reason="Nothing."), "tt1: none_reason is only for a coding with no entries"),
        (_coding(_entry(), imdb_id="tt9"), "tt1: the file says imdb_id 'tt9'"),
        ({**_coding(_entry()), "doubts": "none"}, "tt1: doubts must be a list"),
        ({**_coding(_entry()), "notes": "x"}, "tt1: unknown field notes"),
        ({**_coding(_entry()), "entries": "none"}, "tt1: entries must be a list"),
    ],
    ids=[
        "unknown code",
        "unknown sufferers",
        "unknown how",
        "null",
        "missing field",
        "missing evidence",
        "unknown field",
        "other without its sentence",
        "a sentence on a listed code",
        "a code twice in one unit",
        "an act the facts lack",
        "an act that is not a number",
        "an act that is a bool",
        "an agent the facts lack",
        "agents not a list",
        "a unit in a work not in units",
        "no evidence",
        "three evidence lines",
        "evidence not text",
        "empty sentence",
        "no entries and no reason",
        "a reason beside entries",
        "another work's id",
        "doubts not a list",
        "unknown top field",
        "entries not a list",
    ],
)
def test_a_broken_coding_is_reported(coding: dict[str, object], error: str) -> None:
    errors = warning_coding.check_coding(coding, FACTS)
    assert any(found.startswith(error) for found in errors), errors


@pytest.mark.parametrize(
    ("change", "error"),
    [
        ({"warning": ["A3"]}, "tt1 entry 1: warning ['A3'] is not a code of the sheet"),
        ({"how": ["shown"]}, "tt1 entry 1: how ['shown'] not in"),
        ({"agents": [["MI"]]}, "tt1 entry 1: agents must be a list of participant ids"),
        ({"unit": ["x"]}, "tt1 entry 1: unit ['x']: the work is not coded in units"),
    ],
    ids=["warning", "closed field", "agent", "unit"],
)
def test_a_list_where_a_value_belongs_is_reported_not_a_crash(change: dict[str, object], error: str) -> None:
    errors = warning_coding.check_coding(_coding(_entry(**change)), FACTS)
    assert any(found.startswith(error) for found in errors), errors


def test_a_list_unit_in_a_work_in_units_is_reported_not_a_crash() -> None:
    errors = warning_coding.check_coding(_coding(_entry(unit=["Wano"]), imdb_id="tt2"), FACTS_IN_UNITS)
    assert "tt2 entry 1: unit ['Wano']: not a unit of the fact coding" in errors


def test_a_work_in_units_rejects_not_applicable_and_unknown_units() -> None:
    coding = _coding(_entry(), _entry(warning="D1", unit="Loguetown"), imdb_id="tt2")
    errors = warning_coding.check_coding(coding, FACTS_IN_UNITS)
    assert "tt2 entry 1: unit 'not_applicable': not a unit of the fact coding" in errors
    assert "tt2 entry 2: unit 'Loguetown': not a unit of the fact coding" in errors


def test_a_danger_of_another_driving_field_has_no_framing() -> None:
    assert (
        warning_coding.check_coding(_coding(_entry(field=["medical"], framing="not_applicable")), FACTS) == ()
    )
    assert warning_coding.check_coding(_coding(_entry(field=["genetic", "medical"])), FACTS) == ()


@pytest.mark.parametrize(
    ("change", "error"),
    [
        ({"field": ["veterinary"]}, "tt1 entry 1: field 'veterinary' does not drive the story"),
        ({"field": []}, "tt1 entry 1: field must be a list of the fields the danger is attached to"),
        ({"field": "genetic"}, "tt1 entry 1: field must be a list of the fields"),
        ({"field": ["genetic", "genetic"]}, "tt1 entry 1: a field written twice"),
        ({"field": ["medical"]}, "tt1 entry 1: framing is not_applicable without the field genetic"),
        ({"framing": "not_applicable"}, "tt1 entry 1: framing is not_applicable without the field genetic"),
    ],
    ids=[
        "a field in the background",
        "no field",
        "a text",
        "twice",
        "framing of medicine",
        "no framing of genetics",
    ],
)
def test_a_broken_field_or_framing_is_reported(change: dict[str, object], error: str) -> None:
    errors = warning_coding.check_coding(_coding(_entry(**change)), FACTS)
    assert any(found.startswith(error) for found in errors), errors


def test_a_field_drives_only_its_own_units() -> None:
    facts = dataclasses.replace(
        FACTS_IN_UNITS,
        driving=frozendict({"Wano": frozenset({"medical"}), "Egghead": frozenset({"genetic"})}),
    )
    coding = _coding(_entry(unit="Wano", acts=[1]), imdb_id="tt2")
    assert "tt2 entry 1: field 'genetic' does not drive the story of its unit" in (
        warning_coding.check_coding(coding, facts)
    )


def test_the_order_of_the_fields_is_no_disagreement() -> None:
    first = [_coding(_entry(field=["genetic", "medical"]))]
    second = [_coding(_entry(field=["medical", "genetic"]))]
    assert warning_coding.find_disagreements(first, second) == ()
    (row,) = warning_coding.find_disagreements(first, [_coding(_entry())])
    assert (row.field, row.first, row.second) == ("field", "genetic+medical", "genetic")


def test_the_codes_are_those_of_the_sheet() -> None:
    text = SHEET.read_text(encoding="utf-8")
    sheet_codes = set(re.findall(r"^\| ([ABCDEF]\d+) \|", text, re.MULTILINE))
    # the sheet's §4: 10 + 10 + 5 + 3 (B10 added by the curator, 2026-12-21) + 5 (E, 2026-12-26) + 4 (F, 2026-12-27 and 2026-12-29)
    assert len(sheet_codes) == 37
    assert {str(code) for code in warning_coding.Code} == sheet_codes | {"other"}


def test_the_closed_values_are_those_of_the_sheet() -> None:
    text = SHEET.read_text(encoding="utf-8")
    for field, values in warning_coding.CLOSED_FIELDS.items():
        if field == "framing":  # its not_applicable is said in the row's first sentence
            values = values - {"not_applicable"}
        row = re.search(rf"^\| `{field}` \|(.*)$", text, re.MULTILINE)
        assert row is not None, field
        # The values are the backticked words that open the row's text or follow "·", ".", ":" or "?".
        listed = set(re.findall(r"(?:^ |· |\. |: |\? )`(\w+)`", row.group(1)))
        assert listed == values, field


def test_read_facts_gets_units_in_story_order_orders_and_participants(tmp_path: Path) -> None:
    facts = {
        "imdb_id": "tt2",
        "fields": [
            {"field": "genetic", "unit": "Wano", "relevance": "relevant", "identification": "no"},
            {"field": "medical", "unit": "Wano", "relevance": "mention", "identification": "no"},
        ],
        "units": [{"label": "Wano", "kind": "arc"}, {"label": "Egghead", "kind": "arc"}],
        "participants": [{"id": "MI"}, {"id": "ID", "abstract": "idea"}],
        "actions": [{"order": 1}, {"order": 4}],
    }
    path = tmp_path / "facts.json"
    path.write_text(json.dumps(facts), encoding="utf-8")
    assert warning_coding.read_facts(path) == warning_coding.FactsIndex(
        imdb_id="tt2",
        units=("Wano", "Egghead"),
        orders=frozenset({1, 4}),
        participants=frozenset({"MI", "ID"}),
        driving=frozendict({"Wano": frozenset({"genetic"}), "Egghead": frozenset()}),
    )


def test_read_facts_names_the_file_when_a_key_is_missing(tmp_path: Path) -> None:
    path = tmp_path / "facts.json"
    path.write_text(
        json.dumps({"imdb_id": "tt2", "fields": [], "units": [], "participants": []}), encoding="utf-8"
    )
    with pytest.raises(ValueError, match=r"facts\.json: actions missing"):
        warning_coding.read_facts(path)


def test_format_works_lists_the_files_and_the_units_in_story_order() -> None:
    works = [("tt1", "Film", FACTS), ("tt2", "Series", FACTS_IN_UNITS)]
    assert warning_coding.format_works(works, Path("run/codings"), Path("run/dossiers")) == (
        "- tt1 Film: run/dossiers/tt1.md, run/dossiers/tt1.enrichment.md, run/codings/tt1/facts.json; "
        "units: none (the whole work: unit not_applicable)\n"
        "- tt2 Series: run/dossiers/tt2.md, run/dossiers/tt2.enrichment.md, run/codings/tt2/facts.json; "
        "units: Wano, Egghead"
    )


def test_format_works_names_the_facts_in_the_codings_folder_given() -> None:
    line = warning_coding.format_works([("tt1", "Film", FACTS)], Path("runs/batch2/codings"), Path("d"))
    assert "runs/batch2/codings/tt1/facts.json;" in line


# ------------------------------------------------------------------------------------ agreement

SENTENCE = _entry()["sentence"]
FIRST = (
    _coding(
        _entry(),
        _entry(warning="D1", stance="rejected", acts=[2]),
        _entry(warning="other", other_warning="X."),
    ),
    _coding(_entry(warning="B7"), imdb_id="tt3"),
)
SECOND = (
    _coding(_entry(how="both"), _entry(warning="C1"), _entry(warning="other", other_warning="Y.")),
    _coding(_entry(warning="B7"), imdb_id="tt3"),
)


def test_agreement_counts_the_entries_made_by_both_and_the_fields_on_them() -> None:
    # by hand: listed entries tt1 A3, tt1 D1, tt1 C1, tt3 B7 made by either; tt1 A3 and tt3 B7 by both.
    # On those two, `how` differs once (shown, both), every other field agrees.
    rows = {row.field: row for row in warning_coding.calc_agreement(FIRST, SECOND)}
    assert (rows["entry"].n_pairs, rows["entry"].n_equal) == (4, 2)
    assert math.isnan(rows["entry"].alpha)
    assert (rows["how"].n_pairs, rows["how"].n_equal) == (2, 1)
    assert (rows["stance"].n_pairs, rows["stance"].n_equal) == (2, 2)
    assert set(rows) == {"entry", *warning_coding.COMPARED_FIELDS}


def test_agreement_gives_krippendorffs_alpha_on_a_field() -> None:
    # stance pairs (endorsed, endorsed), (rejected, rejected), (endorsed, rejected): by hand,
    # D_e = (6² - 3² - 3²) / (6·5) = 0.6, D_o = 2/6, alpha = 1 - (1/3)/0.6 = 0.4444.
    first = [
        _coding(_entry(stance=s), imdb_id=i)
        for s, i in (("endorsed", "a"), ("rejected", "b"), ("endorsed", "c"))
    ]
    second = [
        _coding(_entry(stance=s), imdb_id=i)
        for s, i in (("endorsed", "a"), ("rejected", "b"), ("rejected", "c"))
    ]
    rows = {row.field: row for row in warning_coding.calc_agreement(first, second)}
    assert rows["stance"].alpha == pytest.approx(0.4444, abs=1e-4)  # 4 digits, as the hand count


def test_a_repeated_code_in_one_unit_stops_the_agreement_instead_of_replacing_an_entry() -> None:
    with pytest.raises(ValueError, match=r"tt1: A3 \[not_applicable\] entered twice"):
        warning_coding.calc_agreement([_coding(_entry(), _entry(how="both"))], [_coding(_entry())])


def test_disagreements_list_one_coders_entries_the_differing_fields_and_both_coders_other_entries() -> None:
    rows = warning_coding.find_disagreements(FIRST, SECOND)
    assert [(row.imdb_id, row.warning, row.field, row.first, row.second) for row in rows] == [
        ("tt1", "A3", "how", "shown", "both"),
        ("tt1", "C1", "entry", "absent", SENTENCE),
        ("tt1", "D1", "entry", SENTENCE, "absent"),
        ("tt1", "other", "entry", "X.", "absent"),
        ("tt1", "other", "entry", "absent", "Y."),
    ]


def test_count_run_counts_the_works_left_out_and_the_other_entries() -> None:
    first = {"tt1": FIRST[0], "tt3": FIRST[1], "tt4": _coding(imdb_id="tt4", none_reason="No danger.")}
    second = {"tt1": SECOND[0], "tt4": _coding(imdb_id="tt4", none_reason="None."), "tt5": SECOND[1]}
    assert warning_coding.count_run(first, second) == warning_coding.RunCounts(
        n_works_compared=2,
        n_works_first_only=1,
        n_works_second_only=1,
        n_works_none_by_both=1,
        n_other_first=1,
        n_other_second=1,
    )


def test_write_agreement_writes_fixed_columns_and_sentinels(tmp_path: Path) -> None:
    path = tmp_path / "agreement.csv"
    warning_coding.write_agreement(warning_coding.calc_agreement(FIRST, SECOND), path)
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert rows[0] == {"field": "entry", "n_pairs": "4", "n_equal": "2", "alpha": "not_applicable"}
    assert [row["field"] for row in rows[1:]] == [
        "sufferers",
        "weight",
        "how",
        "stance",
        "framing",
        "field",
    ]


# -------------------------------------------------------------------------------------- running


def _write_facts(codings: Path, imdb_id: str) -> None:
    folder = codings / imdb_id
    folder.mkdir(parents=True)
    facts = {
        "imdb_id": imdb_id,
        "title": "T",
        "fields": [
            {"field": "genetic", "unit": "not_applicable", "relevance": "relevant", "identification": "no"}
        ],
        "units": [],
        "participants": [{"id": "MI"}],
        "actions": [{"order": 1}, {"order": 2}, {"order": 3}],
    }
    (folder / "facts.json").write_text(json.dumps(facts), encoding="utf-8")


def _write_coding(folder: Path, coding: dict[str, object]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{coding['imdb_id']}.warnings.json").write_text(json.dumps(coding), encoding="utf-8")


@pytest.fixture
def codings(tmp_path: Path) -> Path:
    folder = tmp_path / "codings"
    for imdb_id in ("tt1", "tt3", "tt4"):
        _write_facts(folder, imdb_id)
    return folder


def test_run_check_counts_the_files_and_reports_their_errors(tmp_path: Path, codings: Path) -> None:
    _write_coding(tmp_path / "c1_b01", _coding(_entry()))
    _write_coding(tmp_path / "c1_b01", _coding(_entry(acts=[9]), imdb_id="tt3"))
    n_files, errors = warning_coding.run_check(tmp_path / "c1_b01", codings)
    assert n_files == 2
    assert errors == ("tt3 entry 1: act 9 is not in the fact coding",)


def test_run_check_on_a_folder_with_no_files_is_an_error(tmp_path: Path, codings: Path) -> None:
    (tmp_path / "empty").mkdir()
    with pytest.raises(FileNotFoundError, match="no <imdb_id>.warnings.json file"):
        warning_coding.run_check(tmp_path / "empty", codings)


def test_run_agree_reads_every_batch_folder_and_writes_the_three_tables(
    tmp_path: Path, codings: Path
) -> None:
    run = tmp_path / "run"
    _write_coding(run / "c1_b01", _coding(_entry()))
    _write_coding(run / "c1_b02", _coding(_entry(warning="B7"), imdb_id="tt3"))
    _write_coding(run / "c1_b02", _coding(_entry(), imdb_id="tt4"))
    _write_coding(run / "c1_b01_old", _coding(_entry(how="voiced")))  # not a batch folder: ignored
    _write_coding(run / "c2_b01", _coding(_entry(how="both")))
    _write_coding(run / "c2_b01", _coding(_entry(warning="B7"), imdb_id="tt3"))
    counts, agreement, disagreements = warning_coding.run_agree(run, codings)
    assert (counts.n_works_compared, counts.n_works_first_only, counts.n_works_second_only) == (2, 1, 0)
    rows = {row.field: row for row in agreement}
    assert (rows["entry"].n_pairs, rows["entry"].n_equal) == (2, 2)
    assert [(row.imdb_id, row.field, row.first, row.second) for row in disagreements] == [
        ("tt1", "how", "shown", "both")
    ]
    assert {path.name for path in run.glob("*.csv")} == {"agreement.csv", "counts.csv", "disagreements.csv"}


def test_run_agree_stops_on_a_work_in_two_folders_of_one_coder(tmp_path: Path, codings: Path) -> None:
    run = tmp_path / "run"
    _write_coding(run / "c1_b01", _coding(_entry()))
    _write_coding(run / "c1_b02", _coding(none_reason="No danger."))
    _write_coding(run / "c2_b01", _coding(_entry()))
    with pytest.raises(ValueError, match="tt1 is in two folders of one coder"):
        warning_coding.run_agree(run, codings)


def test_run_agree_stops_on_a_file_that_fails_the_check(tmp_path: Path, codings: Path) -> None:
    run = tmp_path / "run"
    _write_coding(run / "c1_b01", _coding(_entry(), _entry(how="both")))
    _write_coding(run / "c2_b01", _coding(_entry()))
    with pytest.raises(ValueError, match="fails the check"):
        warning_coding.run_agree(run, codings)
