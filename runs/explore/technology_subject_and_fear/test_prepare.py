"""Regression tests for who counts as a being made or changed by genetics (the error found on 2026-12-28).
Run: PYTHONPATH=runs/explore/technology_subject_and_fear uv run pytest runs/explore/technology_subject_and_fear/test_prepare.py"""
import pytest

from prepare import find_making


def person(who, origin="natural", changes=(), kind="human"):
    return {"id": who, "kind": [kind], "origin": origin, "changes": [{"trait": t, "value": "x"} for t in changes]}


def act(order, kind, *patients, agency="intentional", technique="engineering"):
    return {"order": order, "act": kind, "agency": agency, "technique": [technique], "agents": ["DR"],
            "patients": [{"id": who, "role": role, "outcomes": [{"domain": d, "valence": "harm"} for d in domains]} for who, role, domains in patients]}


def made(people, acts, decisions=None):
    return {b: [a["order"] for a, _ in how] for b, how in find_making("tt1", {p["id"]: p for p in people}, acts, decisions or {}).items()}


def test_someone_who_only_loses_money_by_a_change_is_not_a_changed_being():
    people = [person("GZ", "altered"), person("SH")]
    acts = [act(10, "modify", ("GZ", "affected", ["body"]), ("SH", "affected", ["wealth"]))]
    assert made(people, acts, {("tt1", "SH", "all"): "no"}) == {"GZ": [10]}


def test_a_case_without_coded_evidence_and_without_a_decision_stops_the_run():
    with pytest.raises(ValueError, match="tt1 SH"):
        made([person("SH")], [act(10, "modify", ("SH", "affected", ["wealth"]))])


@pytest.mark.parametrize(
    ("who", "domains"),
    [(person("A", "altered"), []), (person("A", changes=["origin"]), []), (person("A", changes=["kind"]), ["body"]), (person("A"), ["genome"])],
    ids=["altered before the story", "altered in the story", "its kind changes", "its genome is affected"],
)
def test_coded_evidence_of_a_change_is_enough(who, domains):
    assert made([who], [act(1, "modify", ("A", "affected", domains))]) == {"A": [1]}


def test_a_change_of_job_or_side_is_no_evidence():
    with pytest.raises(ValueError, match="tt1 A"):
        made([person("A", changes=["affiliation"])], [act(1, "modify", ("A", "affected", []))])


def test_a_decision_by_reading_goes_before_the_coded_evidence():
    assert made([person("HUM")], [act(3, "modify", ("HUM", "affected", ["genome"]))], {("tt1", "HUM", "all"): "no"}) == {}


def test_a_being_decided_as_changed_is_kept():
    assert made([person("INF")], [act(3, "modify", ("INF", "affected", ["body"]), technique="contagion")], {("tt1", "INF", "all"): "yes"}) == {"INF": [3]}


def test_a_clone_harmed_by_the_change_of_another_keeps_only_the_act_that_made_it():
    acts = [act(1, "create", ("MAX", "product", [])), act(9, "modify", ("JON", "affected", ["body"]), ("MAX", "affected", ["liberty"]))]
    assert made([person("MAX", "cloned"), person("JON", "altered")], acts, {("tt1", "MAX", "9"): "no"}) == {"MAX": [1], "JON": [9]}


def test_products_need_no_decision_and_sources_and_natural_changes_do_not_count():
    people = [person("CL"), person("DONOR"), person("WILD", "altered")]
    acts = [act(1, "create", ("CL", "product", []), ("DONOR", "source", ["body"])), act(2, "modify", ("WILD", "affected", ["body"]), agency="none")]
    assert made(people, acts) == {"CL": [1]}


def test_acts_without_a_genetic_technique_do_not_count():
    assert made([person("CY", "altered")], [act(1, "modify", ("CY", "affected", ["body"]), technique="surgery")]) == {}


def test_a_thing_needs_no_decision_and_is_no_being():
    assert made([person("CELLS", kind="thing")], [act(5, "modify", ("CELLS", "affected", []))]) == {}
