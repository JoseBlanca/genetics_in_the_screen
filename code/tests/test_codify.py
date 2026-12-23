"""Tests of the production driver's scope logic (code/codify.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import codify as K  # noqa: E402


def scope(groups, rel, nn, **kw):
    d = {"imdb_id": "tt1", "agent": "a", "in_scope": "yes" if groups else "no", "groups": groups,
         "relevance": rel, "nature_nurture": nn, "storylines": [], "reason": "r",
         "evidence": ["q"] if groups else [], "doubts": []}
    d.update(kw)
    return d


def test_scope_file_valid():
    assert K.check_scope_file(scope(["genetics"], "central", "not_applicable"), "tt1") == []
    assert K.check_scope_file(scope([], "not_applicable", "not_applicable"), "tt1") == []


def test_scope_file_errors():
    assert K.check_scope_file(scope(["forensics"], "not_applicable", "not_applicable"), "tt1")
    assert K.check_scope_file(scope(["nature_nurture"], "mention", "nature"), "tt1")      # relevance without genetics
    assert K.check_scope_file(scope(["genetics"], "central", "nature"), "tt1")            # stance without the group
    assert K.check_scope_file(scope(["genetics"], "central", "not_applicable", evidence=[]), "tt1")


def entry(groups, prom, nn):
    return {"scope": {"groups": groups, "prominence": prom, "nature_nurture": nn, "rationale": "r",
                      "origin": "ai", "reviewed": "no"}}


def test_compare_agreed_and_questions():
    a = scope(["genetics"], "central", "not_applicable")
    assert K.compare_scope(a, a, entry(["genetics"], "plot_theme", "not_applicable")) == []
    b = scope(["genetics"], "mention", "not_applicable")
    assert K.compare_scope(a, b, entry(["genetics"], "plot_theme", "not_applicable"))       # checkers differ
    assert K.compare_scope(b, b, entry(["genetics"], "plot_theme", "not_applicable"))       # contradicts prominence
    assert K.compare_scope(a, a, entry(["genetics", "eugenics"], "plot_theme", "not_applicable"))  # entry differs


def test_tracks():
    assert K.track_of([]) == "out"
    assert K.track_of(["nature_nurture", "forensics"]) == "tags_only"
    assert K.track_of(["nature_nurture", "genetics"]) == "full"
    assert K.track_of(["eugenics"]) == "full"


def test_new_entry_scope():
    s = K.new_entry_scope(entry(["genetics"], "mention", "not_applicable")["scope"], ["genetics"], "relevant",
                          "not_applicable", rationale="x", curator=True)
    assert s["prominence"] == "plot_theme" and s["relevance"] == "relevant" and s["origin"] == "curator"
    s = K.new_entry_scope("pending", ["eugenics"], "mention", "not_applicable")
    assert s["prominence"] == "not_applicable" and s["origin"] == "ai"


def test_session_ruling_is_never_recorded_as_the_curators():
    old = {**entry(["eugenics"], "not_applicable", "not_applicable")["scope"], "origin": "curator", "reviewed": "yes"}
    ruling = {"groups": ["genetics"], "relevance": "mention", "nature_nurture": "not_applicable",
              "decided_by": "session", "note": "a passing remark."}
    assert K.ruled_entry_scope(old, ruling, "2026-12-23") == {
        "groups": ["genetics"], "prominence": "mention", "nature_nurture": "not_applicable", "relevance": "mention",
        "rationale": "Scope check (2026-12-23), decided by the session on the curator's delegation: a passing remark.",
        "origin": "ai", "reviewed": "no"}


def test_curator_ruling_is_recorded_as_reviewed():
    ruling = {"groups": ["eugenics"], "relevance": "central", "nature_nurture": "not_applicable",
              "decided_by": "curator", "note": "the breeding is the story."}
    s = K.ruled_entry_scope(entry(["genetics"], "mention", "not_applicable")["scope"], ruling, "2026-12-23")
    assert s["rationale"] == "Curator ruling (2026-12-23): the breeding is the story."
    assert (s["origin"], s["reviewed"]) == ("curator", "yes")


def test_ruling_must_say_who_decided():
    ruling = {"groups": [], "relevance": "not_applicable", "nature_nurture": "not_applicable", "note": "out."}
    with pytest.raises(KeyError):
        K.ruled_entry_scope("pending", ruling, "2026-12-23")


# ------------------------------------------------- batch 2: split, double coding, warnings (2026-12-21)

import json  # noqa: E402

import pytest  # noqa: E402


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data))


@pytest.fixture
def run(tmp_path, monkeypatch):
    works = [{"imdb_id": "tt1", "title": "Film", "type": "film", "double_coded": True},
             {"imdb_id": "tt2", "title": "Other", "type": "film", "double_coded": False},
             {"imdb_id": "tt9", "title": "Series", "type": "series", "double_coded": True}]
    write(tmp_path / "run/works.json", {"works": works})
    write(tmp_path / "run/state.json", {"approved": {}, "agents": {}, "rounds": {},
                                        "track": {"tt1": "full", "tt2": "full", "tt9": "full"}})
    episodes = tmp_path / "dossiers/episodes"
    episodes.mkdir(parents=True)
    for e in ("tt91", "tt92", "tt93"):
        (episodes / f"{e}.md").write_text("x")
    monkeypatch.setattr(K, "DOSSIERS", tmp_path / "dossiers")
    return K.Run(tmp_path / "run")


def test_double_coded_works_get_a_second_facts_coder_and_tagger(run):
    facts = K.plan_stage(run, "facts", "coder")
    assert [(a["name"], a["coder"], a["works"]) for a in facts] == [
        ("facts-b01-c1", 1, ["tt1", "tt2"]), ("facts-b02-c1", 1, ["tt9"]),
        ("facts-d01-c2", 2, ["tt1"]), ("facts-d02-c2", 2, ["tt9"])]
    assert run.agent_for("facts", "tt1")["name"] == "facts-b01-c1"  # the first coder feeds the later stages
    assert {a["name"] for a in K.plan_stage(run, "tags", "coder")} == {"tags-b01-c1", "tags-b02-c1", "tags-d01-c2",
                                                                      "tags-d02-c2"}


def test_conflicts_are_not_coded_a_third_time(run):
    assert len(K.plan_stage(run, "conflicts", "coder")) == 4  # two batches, two analysts each


def test_only_series_are_split(run):
    assert [a["works"] for a in K.plan_stage(run, "split", "coder")] == [["tt9"], ["tt9"]]


def split(agent, *storylines):
    return {"imdb_id": "tt9", "agent": agent, "basis": "units", "storylines": list(storylines), "left_out": [],
            "doubts": []}


def arc(label, *episodes):
    return {"label": label, "kind": "arc", "episodes": list(episodes), "conflict": "c"}


def test_agreed_splits_settle_the_first_splitters_labels(run, capsys):
    a1, a2 = K.plan_stage(run, "split", "coder")
    write(run.output(a1, "tt9"), split("a1", arc("Clones", "tt91", "tt92"), arc("Virus", "tt93")))
    write(run.output(a2, "tt9"), split("a2", arc("Virus arc", "tt93"), arc("The clones", "tt92", "tt91")))
    K.cmd_split_compare(run)
    assert run.split_compare()["agreed"] == ["tt9"]
    assert run.settled("split", "tt9") == run.output(a1, "tt9")
    facts = K.plan_stage(run, "facts", "coder")
    assert K.extra_lines(run, facts[1], "tt9") == [
        "    - settled storylines (units): Clones (arc: tt91, tt92); Virus (arc: tt93)"]
    assert K.extra_lines(run, facts[0], "tt1") == []


def test_differing_splits_go_to_an_adjudicator(run, capsys):
    a1, a2 = K.plan_stage(run, "split", "coder")
    write(run.output(a1, "tt9"), split("a1", arc("Clones", "tt91", "tt92"), arc("Virus", "tt93")))
    write(run.output(a2, "tt9"), {**split("a2"), "basis": "whole"})
    K.cmd_split_compare(run)
    assert list(run.split_compare()["differ"]) == ["tt9"]
    assert run.settled("split", "tt9") is None
    adj, = K.plan_stage(run, "split", "adjudicator")
    assert (adj["name"], adj["works"]) == ("split-adj-tt9", ["tt9"])
    write(run.output(adj, "tt9"), {**split("adj"), "basis": "whole"})
    assert run.settled("split", "tt9") == run.output(adj, "tt9")


def warning_entry(warning, **kw):
    e = {"warning": warning, "other_warning": "not_applicable", "unit": "not_applicable", "sentence": "s",
         "sufferers": "humanity", "weight": "central", "how": "shown", "stance": "endorsed", "framing": "genetic",
         "acts": [1], "agents": ["MI"], "evidence": ["e"]}
    e.update(kw)
    return e


def test_warnings_merge_settles_agreed_works_without_an_adjudicator(run, tmp_path):
    run.state["track"] = {"tt1": "full"}
    facts = K.plan_stage(run, "facts", "coder")
    write(run.output(facts[0], "tt1"), {"imdb_id": "tt1", "units": [], "participants": [{"id": "MI"}],
                                        "actions": [{"order": 1}]})
    c1, c2 = K.plan_stage(run, "warnings", "coder")
    for c in (c1, c2):
        write(run.output(c, "tt1"), {"imdb_id": "tt1", "coder": c["name"], "entries": [warning_entry("A1")],
                                     "none_reason": "not_applicable", "doubts": []})
    settled, errors = K.settle_warnings(run, "tt1")
    assert (errors, settled["entries"], settled["coder"]) == ([], [warning_entry("A1")], "warnings agreed")


# ------------------------------------------------------------------ from the review (2026-12-21)

def warnings_file(c, *entries):
    return {"imdb_id": "tt1", "coder": c, "entries": list(entries), "none_reason": "not_applicable", "doubts": []}


@pytest.fixture
def wrun(run):
    """A run where tt1's facts are settled and both warnings coders have written."""
    run.state["track"] = {"tt1": "full"}
    facts = K.plan_stage(run, "facts", "coder")
    write(run.output(facts[0], "tt1"), {"imdb_id": "tt1", "units": [], "participants": [{"id": "MI"}],
                                        "actions": [{"order": 1}, {"order": 2}]})
    c1, c2 = K.plan_stage(run, "warnings", "coder")
    write(run.output(c1, "tt1"), warnings_file("c1", warning_entry("A1", weight="passing")))
    write(run.output(c2, "tt1"), warnings_file("c2", warning_entry("A1")))
    return run


def test_a_failed_merge_removes_the_old_settled_file(wrun, capsys):
    adj, = K.plan_stage(wrun, "warnings", "adjudicator")
    K.write_warning_cases(wrun, adj)  # as render does
    write(K.Run.out_dir(wrun, adj) / "decisions.json", {"tt1-1": {"keep": "yes", "set": {"weight": "central"},
                                                          "why": "w"}})
    assert K.cmd_warnings_merge(wrun) == 0
    settled = wrun.path / "warnings/settled/tt1.warnings.json"
    assert json.loads(settled.read_text())["entries"][0]["weight"] == "central"
    (K.Run.out_dir(wrun, adj) / "decisions.json").write_text("{}")
    assert K.cmd_warnings_merge(wrun) == 1
    assert not settled.exists()


def test_the_check_rejects_what_the_merge_rejects(wrun):
    adj, = K.plan_stage(wrun, "warnings", "adjudicator")
    K.write_warning_cases(wrun, adj)  # as render does
    write(K.Run.out_dir(wrun, adj) / "decisions.json", {"tt1-1": {"keep": "yes", "why": "w",
                                                          "set": {"weight": "central", "other_warning": "x"}}})
    _, errors = K.settle_warnings(wrun, "tt1")
    assert any("other_warning" in e for e in errors)


def test_a_missing_coder_file_is_named(wrun):
    c2 = wrun.agent_for("warnings", "tt1", "coder", 2)
    wrun.output(c2, "tt1").unlink()
    _, errors = K.settle_warnings(wrun, "tt1")
    assert errors == ["tt1: no file of warnings coder 2"]


def test_decisions_moved_onto_another_entry_are_an_error(wrun):
    adj, = K.plan_stage(wrun, "warnings", "adjudicator")
    K.write_warning_cases(wrun, adj)
    write(K.Run.out_dir(wrun, adj) / "decisions.json", {"tt1-1": {"keep": "yes", "set": {"weight": "central"},
                                                          "why": "w"}})
    c1 = wrun.agent_for("warnings", "tt1", "coder", 1)
    write(wrun.output(c1, "tt1"), warnings_file("c1", warning_entry("B3", weight="passing")))
    c2 = wrun.agent_for("warnings", "tt1", "coder", 2)
    write(wrun.output(c2, "tt1"), warnings_file("c2", warning_entry("B3")))
    _, errors = K.settle_warnings(wrun, "tt1")
    assert any("cases changed" in e for e in errors)


def test_a_series_that_differs_at_a_later_compare_gets_an_adjudicator(run, capsys):
    run.state["works_extra"] = None
    run.works.append({"imdb_id": "tt8", "title": "Second series", "type": "series", "double_coded": False})
    run.state["track"]["tt8"] = "full"
    agents = K.plan_stage(run, "split", "coder")
    by = {(a["works"][0], a["coder"]): a for a in agents}
    write(run.output(by["tt9", 1], "tt9"), split("a1", arc("A", "tt91"), arc("B", "tt92")))
    write(run.output(by["tt9", 2], "tt9"), split("a2", arc("A", "tt91", "tt92"), arc("C", "tt93")))
    K.cmd_split_compare(run)
    assert "tt8" in capsys.readouterr().out  # the series not ready are named
    assert [a["works"] for a in K.plan_stage(run, "split", "adjudicator")] == [["tt9"]]
    s8 = {**split("b1", arc("A", "tt91"), arc("B", "tt92")), "imdb_id": "tt8"}
    write(run.output(by["tt8", 1], "tt8"), s8)
    write(run.output(by["tt8", 2], "tt8"), {**s8, "basis": "whole", "storylines": []})
    K.cmd_split_compare(run)
    assert sorted(a["works"][0] for a in K.plan_stage(run, "split", "adjudicator")) == ["tt8", "tt9"]


def test_a_series_facts_must_follow_its_settled_split(run, capsys):
    a1, a2 = K.plan_stage(run, "split", "coder")
    for a in (a1, a2):
        write(run.output(a, "tt9"), split(a["name"], arc("Clones", "tt91", "tt92"), arc("Virus", "tt93")))
    K.cmd_split_compare(run)
    facts = {"units": [{"label": "Clones", "kind": "arc"}], "coding_basis": "complete"}
    assert K.check_units_of(run, "tt9", facts) == ["tt9: storyline Virus (arc) is not a unit"]
    assert K.check_units_of(run, "tt1", facts) == []  # a film is not split


def test_series_are_blocked_until_their_split_is_settled(run):
    run.state["approved"] = {"enrich": "x", "split": "x"}
    facts = K.plan_stage(run, "facts", "coder")
    series = next(a for a in facts if a["works"] == ["tt9"])
    assert "tt9: no settled split" in K.blockers(run, series)


def test_is_double_needs_the_key(run):
    run.works[1].pop("double_coded")
    with pytest.raises(KeyError):
        run.is_double("tt2")


def test_nature_nurture_works_get_facts_and_conflicts_but_no_portrayal_stages() -> None:
    # The curator, 2026-12-22: tags_only works are coded for their answer to what makes us.
    for stage in ("facts", "conflicts", "enrich", "tags"):
        assert "tags_only" in K.STAGES[stage]["tracks"], stage
    for stage in ("judgements", "practitioners", "warnings", "revise", "split"):
        assert "tags_only" not in K.STAGES[stage]["tracks"], stage
