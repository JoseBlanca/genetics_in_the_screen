"""Checks of the R004 tables and of the rules behind them. Run after the scripts:
uv run pytest runs/explore/treatment_outcomes/test_r004.py"""
import csv
import json
import runpy
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
RUNS = HERE.parents[1]


def module(path):
    return SimpleNamespace(**runpy.run_path(str(path)))


def table(name):
    with (HERE / name).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def person(consent="agreed", role="affected", who="A", **outcomes):
    return {"id": who, "role": role, "consent": consent, "outcomes": [{"domain": d, "valence": v} for d, v in outcomes.items()]}


def act(*patients, success="achieved", purpose=("heal",)):
    return {"patients": list(patients), "success": success, "purpose": list(purpose)}


def test_only_the_treated_give_an_outcome():
    outcome = module(HERE / "acts.py").outcome
    assert outcome([act(person(body="benefit"))]) == "helps"
    assert outcome([act(person(body="benefit"), person(consent="not_applicable", who="B", mind="harm"))]) == "helps"
    assert outcome([act(person(body="benefit"), person(role="source", who="B", life="harm"))]) == "helps"
    assert outcome([act(person(body="benefit"), person(who="B", life="harm"))]) == "both"


def test_the_genome_counts_for_harm_only():
    outcome = module(HERE / "acts.py").outcome
    assert outcome([act(person(genome="harm"))]) == "harms"
    assert outcome([act(person(genome="benefit"))]) == "not_told"


def test_without_a_health_outcome():
    outcome = module(HERE / "acts.py").outcome
    assert outcome([]) == "no_treatment_act"
    assert outcome([act(person(body="benefit"), success="stopped")]) == "blocked"
    assert outcome([act(person(), success="failed")]) == "failed"
    assert outcome([act(person(), success="failed"), act(person(), success="partly")]) == "not_told"


def test_genetics_is_not_shown_as_meeting_a_condition_nobody_coded():
    last = {r["field"]: r["works"] for r in table("matched.csv") if r["condition_added"] == "no harm to others in the act"}
    assert last == {"medicine": "20", "psychology": "8", "psychiatry": "4", "genetics": "not coded"}


def test_enhancement_alone_is_not_medical_treatment():
    medicine = {r["title"]: r["derived_result"] for r in table("works.csv") if r["field"] == "medicine"}
    assert medicine["They Call It Murder"] != "helps"
    assert medicine["The Truth About Beauty"] == "helps"
    assert not [r for r in table("acts.csv") if r["field"] == "medicine" and not {"heal", "relieve", "protect", "spare_parts"} & set(r["purpose"].split("|"))]


def test_works_never_judged_are_counted():
    got = {r["field"]: (r["works_meeting"], r["works_judged"], r["endorsed_every_act"], r["endorsed_mean_share"], r["pct_endorsed_mean_share"], r["endorsed_some_act"])
           for r in table("matched_without_novelty.csv") if r["consent"] == "agreed" and r["harm_to_others"] == "none to others"}
    assert got == {"medicine": ("25", "22", "20", "20.0", "91", "20"), "psychology": ("12", "10", "9", "9.0", "90", "9"),
                   "psychiatry": ("6", "6", "4", "4.0", "67", "4"), "genetics": ("27", "24", "17", "18.8", "78", "20")}


def test_the_reasons_use_the_blind_reading():
    c = Counter()
    for r in table("reasons_table.csv"):
        if r["reason"].startswith("payer: "):
            c[r["reason"]] += int(r["works"])
    assert c == {"payer: taken": 11, "payer: given": 1, "payer: unclear": 2, "payer: nobody": 1}


def test_the_blind_table_has_the_columns_of_the_first():
    a, b = table("payers_blind.csv"), table("payers.csv")
    assert list(a[0]) == list(b[0])
    assert (a[0]["works"], a[0]["negative"], a[0]["pct_negative"], a[0]["ci_negative"]) == ("14", "7", "50", "27-73")


def test_a_well_meaning_impostor_is_imposed_under_the_psychology_rule_only():
    imposed = module(RUNS / "imposed_care/private/results.py").imposed
    a = {"stance": ["agreed"], "by_whom": "impostor_means_to_help"}
    assert {d: imposed(a, d) for d in ("psychiatry narrow", "psychiatry wide", "psychology", "common")} == {
        "psychiatry narrow": False, "psychiatry wide": False, "psychology": True, "common": False}


def test_the_payers_sheets_are_consistent():
    for p in (RUNS / "payers/main/coders").glob("*/tt*.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        assert (d["payer"] == "taken") == any(x["agreed"] == "no" for x in d["payers"]), p.name
