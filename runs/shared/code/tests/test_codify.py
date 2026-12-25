"""Tests of the production driver's scope logic (code/codify.py)."""
import json
import sys
from dataclasses import replace
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import codify as K  # noqa: E402


NA = "not_applicable"


def field(name, relevance="relevant", identification="no"):
    return {"field": name, "relevance": relevance, "identification": identification, "content": "c"}


def scope(groups, rel, nn, *fields, **kw):
    """A checker's file; `rel` is the relevance of genetics, unless `fields` are given."""
    fields = list(fields) or ([field("genetic", "relevant" if rel == NA else rel)] if groups else [])
    in_scope = bool(groups) or any(f["relevance"] != "mention" for f in fields)
    d = {"imdb_id": "tt1", "agent": "a", "in_scope": "yes" if in_scope else "no", "fields": fields, "groups": groups,
         "nature_nurture": nn, "storylines": [], "reason": "r", "evidence": ["q"] if in_scope else [], "doubts": []}
    d.update(kw)
    return d


def test_scope_file_valid():
    for d in (scope(["genetics"], "central", NA), scope([], NA, NA), scope(["genetics"], "mention", NA),
              scope(["nature_nurture"], NA, "nature"),
              scope([], NA, NA, field("psychiatric"), field("medical", "mention")),
              scope([], NA, NA, field("medical", "mention")),              # out, its background noted
              scope([], NA, NA, field("genetic", identification="yes")),      # identification by DNA
              scope([], NA, NA, field("genetic")),                            # a being assembled from bodies
              scope(["genetics"], "mention", NA, field("genetic", "mention"), field("medical"))):
        assert K.check_scope_file(d, "tt1") == [], d


def test_scope_file_errors():
    assert K.check_scope_file(scope(["forensics"], NA, NA), "tt1")
    assert K.check_scope_file(scope(["nature_nurture"], "mention", "nature"), "tt1")      # its topic is heredity
    assert K.check_scope_file(scope(["genetics"], "central", NA, relevance="central"), "tt1")  # one place for it
    assert K.check_scope_file(scope(["genetics"], "central", "nature"), "tt1")            # stance without the group
    assert K.check_scope_file(scope(["genetics"], "central", NA, evidence=[]), "tt1")


@pytest.mark.parametrize(("data", "error"), [
    (scope([], NA, NA, field("medical"), in_scope="no"), "in_scope must be yes exactly when"),
    (scope([], NA, NA, field("surgery")), "'surgery' is not a field"),
    (scope([], NA, NA, field("medical"), field("medical")), "medical twice"),
    (scope(["genetics"], NA, NA, field("medical")), "genetics or eugenics: genetic must be among the fields"),
    (scope([], NA, NA, field("medical", "drives")), "relevance 'drives' is not central, relevant or mention"),
    (scope(["nature_nurture"], NA, "nature", field("medical")), "nature_nurture: genetic must drive the story"),
    (scope(["genetics"], "central", NA, field("genetic", identification="yes")), "identification yes only when"),
    (scope([], NA, NA, field("genetic", "mention", "yes")), "identification yes only when"),
])
def test_the_fields_of_a_scope_file_are_checked(data, error):
    assert any(error in e for e in K.check_scope_file(data, "tt1")), K.check_scope_file(data, "tt1")


def test_the_fields_of_a_storyline_are_checked():
    line = {"label": "A", "episodes": ["tt91"], "fields": [field("medical")], "content": "c"}
    good = scope([], NA, NA, field("medical"), storylines=[line])
    assert K.check_scope_file(good, "tt1") == []
    bad = scope([], NA, NA, field("medical"), storylines=[{**line, "fields": [field("veterinary")]}])
    assert any("veterinary drives a storyline and not the series" in e for e in K.check_scope_file(bad, "tt1"))
    del line["fields"]
    assert K.check_scope_file(good, "tt1")


def test_the_checkers_are_compared_on_groups_and_stance_when_their_fields_agree():
    a = scope(["genetics"], "central", NA)
    assert K.compare_scope(a, scope(["genetics", "eugenics"], "central", NA)) == [
        "groups: ['genetics'] / ['eugenics', 'genetics']"]
    nature, nurture = (scope(["nature_nurture"], NA, stance) for stance in ("nature", "nurture"))
    assert K.compare_scope(nature, nurture) == ["nature vs nurture: nature / nurture"]


def test_the_checkers_are_compared_on_the_fields_of_the_episodes_both_list():
    def series(*lines):
        lines = [{"label": f"L{k}", "episodes": e, "fields": [field(f)], "content": "c"} for k, (e, f) in enumerate(lines)]
        return scope([], NA, NA, field("medical"), field("psychiatric"), storylines=lines)

    first = series((["tt91"], "medical"), (["tt92"], "psychiatric"))
    assert K.compare_scope(first, series((["tt92"], "psychiatric"), (["tt91"], "medical"))) == []
    assert K.compare_scope(first, series((["tt91"], "medical"), (["tt93"], "psychiatric"))) == []
    assert K.compare_scope(first, series((["tt91"], "psychiatric"), (["tt92"], "psychiatric"))) == [
        "fields of tt91: medical / psychiatric"]


def test_the_checkers_are_compared_on_groups_and_the_relevance_of_every_field():
    a = scope(["genetics"], "central", NA)
    assert K.compare_scope(a, a) == []
    assert K.compare_scope(a, scope(["genetics"], "relevant", NA)) == ["relevance: genetic (central) / genetic (relevant)"]
    assert K.compare_scope(a, scope(["genetics"], "mention", NA)) == ["relevance: genetic (central) / none"]
    mention = scope(["genetics"], NA, NA, field("genetic", "central"), field("medical", "mention"))
    assert K.compare_scope(a, mention) == []  # noted, not coded: no question for the curator
    two = scope(["genetics"], NA, NA, field("genetic", "central"), field("medical"))
    assert K.compare_scope(a, two) == ["relevance: genetic (central) / genetic (central), medical (relevant)"]
    medical, central = scope([], NA, NA, field("medical")), scope([], NA, NA, field("medical", "central"))
    assert K.compare_scope(medical, central) == ["relevance: medical (relevant) / medical (central)"]
    dna = scope([], NA, NA, field("genetic", identification="yes"))
    assert K.compare_scope(dna, scope([], NA, NA, field("genetic"))) == ["identification: yes / no"]


@pytest.mark.parametrize(("groups", "fields", "expected"), [
    (["genetics"], [field("genetic", "central"), field("medical")], "central"),
    (["eugenics"], [field("genetic", "mention")], "mention"),
    (["nature_nurture"], [field("genetic", "central")], NA),                # heredity as a topic, no genetics
    ([], [field("genetic", "central", "yes")], NA),                         # identification by DNA
    ([], [field("medical", "central")], NA),
])
def test_the_genetic_relevance_is_derived_from_its_field(groups, fields, expected):
    assert K.genetic_relevance(fields, groups) == expected


def test_tracks():
    genetic, medical = field("genetic"), field("medical")
    assert K.track_of([], []) == "out"
    assert K.track_of([], [field("medical", "mention")]) == "out"
    assert K.track_of([], [medical]) == "full"
    assert K.track_of([], [field("genetic", identification="yes")]) == "full"
    assert K.track_of(["nature_nurture", "forensics"], [genetic]) == "tags_only"
    assert K.track_of(["nature_nurture"], [genetic, field("reproductive")]) == "full"
    assert K.track_of(["nature_nurture", "genetics"], [genetic]) == "full"
    assert K.track_of(["genetics"], [field("genetic", "mention")]) == "full"  # a mention, as in the genetic sheets
    assert K.track_of(["eugenics"], [genetic]) == "full"


# ------------------------------------------------- batch 2: split, double coding, warnings (2026-12-21)

SHARED = Path(__file__).resolve().parents[2]
GENETIC_FACTS = [{"field": "genetic", "unit": NA, "relevance": "relevant", "identification": "no"}]


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data))


@pytest.fixture
def run(tmp_path):
    works = [{"imdb_id": "tt1", "title": "Film", "type": "film", "stories": "all", "leads": [], "double_coded": True},
             {"imdb_id": "tt2", "title": "Other", "type": "film", "stories": "all", "leads": [], "double_coded": False},
             {"imdb_id": "tt9", "title": "Series", "type": "series", "stories": "all", "leads": [], "double_coded": True}]
    settings = {"sheets": str(SHARED / "sheets"), "prompts": str(SHARED / "prompts"),
                "dossiers": str(tmp_path / "dossiers"), "codings": str(tmp_path / "codings"),
                "first_stage": "scope"}
    write(tmp_path / "run/works.json", {"settings": settings, "works": works})
    write(tmp_path / "run/state.json", {"approved": {}, "agents": {}, "rounds": {},
                                        "track": {"tt1": "full", "tt2": "full", "tt9": "full"}})
    episodes = tmp_path / "dossiers/episodes"
    episodes.mkdir(parents=True)
    for e in ("tt91", "tt92", "tt93"):
        (episodes / f"{e}.md").write_text("x")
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
    e = {"warning": warning, "other_warning": "not_applicable", "field": ["genetic"], "unit": "not_applicable", "sentence": "s",
         "sufferers": "humanity", "weight": "central", "how": "shown", "stance": "endorsed", "framing": "genetic",
         "acts": [1], "agents": ["MI"], "evidence": ["e"]}
    e.update(kw)
    return e


def test_warnings_merge_settles_agreed_works_without_an_adjudicator(run, tmp_path):
    run.state["track"] = {"tt1": "full"}
    facts = K.plan_stage(run, "facts", "coder")
    write(run.output(facts[0], "tt1"), {"imdb_id": "tt1", "fields": GENETIC_FACTS, "units": [], "participants": [{"id": "MI"}],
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
    write(run.output(facts[0], "tt1"), {"imdb_id": "tt1", "fields": GENETIC_FACTS, "units": [], "participants": [{"id": "MI"}],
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


# ------------------------------------------------------------------ the shared sheets (2026-12-24)

def checked(run, *files):
    """Both scope checkers' files for the works of the run."""
    agents = K.plan_stage(run, "scope", "coder")
    for a in agents:
        for d in files:
            if d["imdb_id"] in a["works"]:
                write(run.output(a, d["imdb_id"]), {**d, "agent": a["name"]})
    return agents


def snapshot(folder):
    return {p: p.stat().st_mtime_ns for p in folder.iterdir()}


def test_scope_settles_works_with_no_entry_and_writes_only_in_the_run(run, tmp_path, capsys):
    line = {"label": "A", "episodes": ["tt91"], "fields": [field("medical")], "content": "c"}
    checked(run, scope([], NA, NA, field("medical")), scope(["nature_nurture"], NA, "nurture", imdb_id="tt2"),
            scope([], NA, NA, field("medical"), imdb_id="tt9", storylines=[line]))
    before = snapshot(K.ROOT / "works/entries")
    K.cmd_scope_compare(run)
    K.cmd_scope_settle(run)
    assert snapshot(K.ROOT / "works/entries") == before
    assert run.state["track"] == {"tt1": "full", "tt2": "tags_only", "tt9": "full"}
    settled = json.loads(run.settled("scope", "tt1").read_text())
    assert settled["fields"] == [field("medical")]
    assert settled["source"] == "agreed"


def test_agreed_works_keep_the_background_fields_of_both_checkers(run, capsys):
    run.works = [run.info("tt1")]
    c1, c2 = K.plan_stage(run, "scope", "coder")
    write(run.output(c1, "tt1"), scope([], NA, NA, field("medical"), field("veterinary", "mention")))
    write(run.output(c2, "tt1"), scope([], NA, NA, field("psychological", "mention"), field("medical")))
    K.cmd_scope_compare(run)
    K.cmd_scope_settle(run)
    fields = json.loads(run.settled("scope", "tt1").read_text())["fields"]
    assert [(f["field"], f["relevance"]) for f in fields] == [
        ("medical", "relevant"), ("psychological", "mention"), ("veterinary", "mention")]


def test_a_ruling_settles_the_fields_and_is_checked(run, tmp_path, capsys):
    run.works = [run.info("tt1")]
    run.state["track"] = {}
    c1, c2 = K.plan_stage(run, "scope", "coder")
    write(run.output(c1, "tt1"), scope([], NA, NA, field("medical")))
    write(run.output(c2, "tt1"), scope([], NA, NA))
    K.cmd_scope_compare(run)
    K.cmd_scope_settle(run)
    assert run.settled("scope", "tt1") is None
    assert "unresolved (1): tt1" in capsys.readouterr().out
    ruling = {"groups": [], "nature_nurture": NA, "storylines": [], "fields": [field("medical")],
              "decided_by": "curator", "note": "the operation is the story"}
    write(tmp_path / "rulings.json", {"tt1": {**ruling, "fields": [field("surgery")]}})
    with pytest.raises(ValueError, match="tt1: .*'surgery' is not a field"):
        K.cmd_scope_settle(run, tmp_path / "rulings.json")
    write(tmp_path / "rulings.json", {"tt1": ruling})
    K.cmd_scope_settle(run, tmp_path / "rulings.json", dry_run=True)
    assert run.settled("scope", "tt1") is None
    assert run.state["track"] == {}
    K.cmd_scope_settle(run, tmp_path / "rulings.json")
    assert run.state["track"] == {"tt1": "full"}
    write(tmp_path / "rulings.json", {"tt5": ruling})
    with pytest.raises(ValueError, match="tt5: a ruling for a work that is not in the run"):
        K.cmd_scope_settle(run, tmp_path / "rulings.json")


LINE = {"label": "A", "episodes": ["tt91"], "fields": [field("genetic")], "content": "c"}


@pytest.mark.parametrize(("change", "error"), [
    ({"groups": ["genetic"]}, "unknown groups"),
    ({"nature_nurture": "natur"}, "nature_nurture 'natur'"),
    ({"nature_nurture": "nature"}, "nature_nurture must be set exactly when the group is"),
    ({"decided_by": "curater"}, "decided_by 'curater' is not curator or session"),
    ({"fields": [field("medical")]}, "genetic must be among the fields"),
    ({"storylines": [{k: v for k, v in LINE.items() if k != "episodes"}]}, "storyline 'A': no episodes"),
    ({"storylines": [{**LINE, "fields": [field("medical")]}]}, "medical drives a storyline and not the series"),
], ids=["group", "stance", "stance without its group", "who", "group without its field", "episodes", "storyline"])
def test_a_wrong_value_in_a_ruling_is_refused(change, error):
    ruling = {"groups": ["genetics"], "nature_nurture": NA, "storylines": [LINE], "fields": [field("genetic")],
              "decided_by": "session", "note": "n"}
    K.check_ruling("tt1", ruling)
    with pytest.raises(ValueError, match=error):
        K.check_ruling("tt1", ruling | change)


def test_the_settled_scope_of_a_series_holds_all_that_was_agreed(run, capsys):
    run.works = [run.info("tt9")]
    line = {"label": "A", "episodes": ["tt91"], "fields": [field("genetic")], "content": "c"}
    checked(run, scope(["genetics", "nature_nurture"], NA, "nurture", field("genetic"), imdb_id="tt9", storylines=[line]))
    K.cmd_scope_compare(run)
    K.cmd_scope_settle(run)
    settled = json.loads(run.settled("scope", "tt9").read_text())
    del settled["checkers"]
    assert settled == {"imdb_id": "tt9", "fields": [field("genetic")], "groups": ["genetics", "nature_nurture"],
                       "relevance": "relevant", "nature_nurture": "nurture", "storylines": [line],
                       "source": "agreed", "note": ""}


def settle_scope(run, imdb_id, *fields, storylines=()):
    write(run.path / f"scope/settled/{imdb_id}.scope.json", {"groups": [], "fields": list(fields),
                                                             "storylines": list(storylines)})


def test_the_later_prompts_list_the_settled_fields(run):
    settle_scope(run, "tt1", field("genetic", identification="yes"), field("medical", "mention"))
    for stage in ("facts", "conflicts", "warnings"):
        agent = {"stage": stage, "role": "coder"}
        assert K.field_lines(run, agent, "tt1") == [
            "    - fields: genetic (relevant; identification: yes), medical (mention)"]
    assert K.field_lines(run, {"stage": "tags", "role": "coder"}, "tt1") == []
    assert K.field_lines(run, {"stage": "scope", "role": "coder"}, "tt1") == []


def test_a_series_lists_the_fields_of_its_storylines_and_after_the_facts_of_its_units(run):
    line = {"label": "Ward", "episodes": ["tt91"], "fields": [field("medical")], "content": "c"}
    settle_scope(run, "tt9", field("medical"), storylines=[line])
    assert K.field_lines(run, {"stage": "split", "role": "coder"}, "tt9") == [
        "    - fields: medical (relevant)", "    - fields of its storylines: Ward (tt91): medical (relevant)"]
    facts = K.plan_stage(run, "facts", "coder")
    records = [{"field": "medical", "unit": "Ward", "relevance": "relevant", "identification": "no"},
               {"field": "genetic", "unit": "Clones", "relevance": "relevant", "identification": "no"}]
    write(run.output(facts[1], "tt9"), {"fields": records, "units": [{"label": "Ward"}, {"label": "Clones"}]})
    assert K.field_lines(run, {"stage": "judgements", "role": "coder"}, "tt9") == [
        "    - fields: Ward: medical (relevant); Clones: genetic (relevant)"]


def test_the_facts_follow_the_settled_fields(run):
    settle_scope(run, "tt1", field("genetic"), field("medical", "mention"))
    genetic = GENETIC_FACTS[0]
    assert K.check_fields_of(run, "tt1", {"fields": [genetic]}) == []
    assert K.check_fields_of(run, "tt1", {"fields": [genetic, {**genetic, "field": "veterinary", "relevance": "mention"}]}) == []
    assert K.check_fields_of(run, "tt1", {"fields": [genetic, {**genetic, "field": "medical"}]}) == [
        "tt1: the fields that drive the story are genetic (relevant), medical (relevant); settled: genetic (relevant)"]
    assert K.check_fields_of(run, "tt1", {"fields": [{**genetic, "relevance": "central"}]}) == [
        "tt1: the fields that drive the story are genetic (central); settled: genetic (relevant)"]
    assert K.check_fields_of(run, "tt1", {"fields": [{**genetic, "identification": "yes"}]}) == [
        "tt1: identification is yes; settled: no"]


def test_the_units_of_a_series_are_driven_by_its_settled_fields(run):
    settle_scope(run, "tt9", field("genetic"), field("medical"))
    genetic = {**GENETIC_FACTS[0], "unit": "A"}
    medical = {**genetic, "field": "medical", "unit": "B", "relevance": "central"}
    listed = "settled: genetic (relevant), medical (relevant)"
    assert K.check_fields_of(run, "tt9", {"fields": [genetic, medical]}) == []
    assert K.check_fields_of(run, "tt9", {"fields": [genetic, medical, {**genetic, "field": "veterinary"}]}) == [
        f"tt9: veterinary drives a unit; {listed}"]
    # a field lost between the scope and the facts would lose the series from that field's count
    assert K.check_fields_of(run, "tt9", {"fields": [genetic]}) == [f"tt9: medical drives no unit; {listed}"]
    assert K.check_fields_of(run, "tt9", {"fields": [genetic, {**medical, "relevance": "mention"}]}) == [
        f"tt9: medical drives no unit; {listed}"]
    assert K.check_fields_of(run, "tt9", {"fields": [{**genetic, "identification": "yes"}, medical]}) == [
        "tt9: identification is yes in the units; settled: no"]


def test_facts_are_not_checked_before_the_scope_is_settled(run):
    assert K.check_fields_of(run, "tt1", {"fields": GENETIC_FACTS}) == ["tt1: the scope is not settled"]


def test_the_check_of_a_facts_file_compares_it_with_the_settled_scope(run, tmp_path, monkeypatch):
    settle_scope(run, "tt1", field("medical"))
    write(tmp_path / "tt1.facts.json", {"fields": GENETIC_FACTS, "units": [], "coding_basis": "complete"})
    monkeypatch.setattr(K.vc, "process", lambda path, fill: K.vc.Report("tt1"))  # the file's own form apart
    assert K.check_file("facts", tmp_path / "tt1.facts.json", "tt1", run=run) == [
        "tt1: the fields that drive the story are genetic (relevant); settled: medical (relevant)"]


def test_prompts_name_the_folders_of_the_run_and_no_open_placeholder(run):
    settle_scope(run, "tt1", field("medical"))
    settle_scope(run, "tt2", field("medical"))
    for stage in ("scope", "enrich", "facts"):
        text = K.render(run, K.plan_stage(run, stage, "coder")[0])
        assert "runs/shared/sheets/" in text, stage
        assert ("- fields: medical (relevant)" in text) == (stage == "facts"), stage
        for name in ("{SHEETS}", "{DOSSIERS}", "{RUN}", "{WORKS}", "{OUTDIR}"):
            assert name not in text, (stage, name)


def test_no_prompt_names_a_sample_a_comparison_or_the_old_folder():
    for p in (*(SHARED / "prompts").glob("*.md"), SHARED / "sheets/scope_check.md", SHARED / "sheets/enrich_dossiers.md"):
        text = p.read_text().lower()
        for word in ("runs/medical", "hypothes", "comparison", "matched pair", "random sample", "bridge"):
            assert word not in text, (p.name, word)


def write_evidence(run, imdb_id, sections):
    folder = run.settings.dossiers
    (folder / f"{imdb_id}.md").write_text("## Synopsis\n")
    path = folder / f"{imdb_id}.enrichment.md"
    path.write_text("\n".join(sections))
    return path


def test_an_enrichment_without_the_shared_sections_is_not_done(run):
    p = write_evidence(run, "tt1", ["# Film: enrichment", "## What characters say about genetics"])
    assert K.check_file("enrich", p, "tt1", run=run) == [f"no section '{K.USUAL}'"]
    write_evidence(run, "tt1", [K.USUAL])
    assert K.check_file("enrich", p, "tt1", run=run) == []


def test_the_enrichment_of_an_episode_says_what_its_series_is(run):
    run.info("tt2")["type"] = "episode"
    p = write_evidence(run, "tt2", [K.USUAL])
    assert K.check_file("enrich", p, "tt2", run=run) == ["no section '## The series'"]
    write_evidence(run, "tt2", [K.USUAL, "## The series"])
    assert K.check_file("enrich", p, "tt2", run=run) == []


def test_an_enrichment_is_not_done_without_the_dossier(run):
    p = write_evidence(run, "tt1", [K.USUAL])
    (run.settings.dossiers / "tt1.md").unlink()
    assert K.check_file("enrich", p, "tt1", run=run) == ["no dossier tt1.md"]
    (run.settings.dossiers / "tt1.md").write_text("notes")
    assert K.check_file("enrich", p, "tt1", run=run) == ["tt1.md has no section '## Synopsis'"]


def test_a_run_can_gather_the_evidence_before_the_scope_check(run):
    run.settings = replace(run.settings, first_stage="enrich")
    run.state["track"] = {}
    agents = K.plan_stage(run, "enrich", "coder")
    assert [i for a in agents for i in a["works"]] == ["tt1", "tt2", "tt9"]
    assert K.blockers(run, agents[0]) == []  # neither a scope nor a dossier yet
    text = "\n".join(K.works_lines(run, agents[0]))
    assert "- tt1 — Film — no dossier yet: write it, `" in text
    scope_agent = K.plan_stage(run, "scope", "coder")[0]
    assert "stage enrich not approved" in K.blockers(run, scope_agent)


def test_nothing_is_coded_before_the_scope_is_settled(run):
    run.settings = replace(run.settings, first_stage="enrich")
    run.state["approved"] = {"enrich": "x"}
    for stage in ("facts", "tags", "split"):
        assert "stage scope not approved" in K.blockers(run, K.plan_stage(run, stage, "coder")[0]), stage


def test_works_without_a_dossier_go_in_smaller_batches(run):
    run.works = [{**run.info("tt1"), "imdb_id": f"tt{n}0"} for n in range(1, 8)]
    run.settings = replace(run.settings, first_stage="enrich")
    write_evidence(run, "tt70", [])
    assert [a["works"] for a in K.plan_stage(run, "enrich", "coder")] == [
        ["tt10", "tt20", "tt30"], ["tt40", "tt50", "tt60"], ["tt70"]]


def test_series_with_leads_share_an_enrichment_agent_and_the_others_have_one_each(run):
    series = {**run.info("tt9"), "stories": "reproductive", "leads": ["Pilot"]}
    run.works = [{**series, "imdb_id": f"tt{n}0"} for n in range(1, 5)] + [{**series, "imdb_id": "tt50", "leads": []}]
    run.settings = replace(run.settings, first_stage="enrich")
    agents = K.plan_stage(run, "enrich", "coder")
    assert [a["works"] for a in agents] == [["tt10", "tt20", "tt30"], ["tt40"], ["tt50"]]
    assert {a["model"] for a in agents} == {"opus"}


def test_an_enrichment_that_exists_is_to_be_completed(run):
    write_evidence(run, "tt1", [])
    agent = K.plan_stage(run, "enrich", "coder")[0]
    assert "; enrichment, to be completed `" in K.works_lines(run, {**agent, "works": ["tt1"]})[0]


def test_the_prompts_say_that_only_the_episode_is_coded(run):
    run.info("tt1")["type"] = "episode"
    settle_scope(run, "tt1", field("medical"))
    for stage in ("scope", "facts", "tags"):
        lines = K.scope_of_work_lines(run, {"stage": stage}, "tt1")
        assert lines == ["    - a single episode: only what happens in it is coded; what its enrichment says "
                         "under \"The series\" is context, not evidence"], stage
    assert K.scope_of_work_lines(run, {"stage": "facts"}, "tt2") == []


def test_a_series_can_be_coded_only_for_its_stories_on_a_field(run):
    run.info("tt9")["stories"] = "reproductive"
    assert K.scope_of_work_lines(run, {"stage": "enrich"}, "tt9") == [
        "    - find and write only the episodes with a story on this field: reproductive"]
    run.info("tt9")["leads"] = ["Ward (tt91)", "Donor (tt92)"]
    assert K.scope_of_work_lines(run, {"stage": "enrich"}, "tt9") == [
        "    - find and write only the episodes with a story on this field: reproductive",
        "    - leads, to be checked (there may be other episodes): Ward (tt91); Donor (tt92)"]
    for stage in ("scope", "split", "facts"):  # the leads are for the enrichment only
        assert K.scope_of_work_lines(run, {"stage": stage}, "tt9") == [
            "    - of this series, only the episodes that have a dossier are coded"], stage


def test_init_takes_the_works_from_a_file(tmp_path, capsys):
    work = {"imdb_id": "tt7", "title": "New film", "type": "film", "year": 1933, "stories": "all", "leads": [], "double_coded": True}
    write(tmp_path / "list.json", [{**work, "sample": "x"}])
    K.cmd_init(tmp_path / "new", tmp_path / "list.json", "enrich")
    run = K.Run(tmp_path / "new")
    assert run.works == [work]
    assert run.settings.dossiers == (tmp_path / "new/dossiers").resolve()


def test_settled_codings_go_to_the_folder_of_the_settings(run, tmp_path, capsys):
    run.state["track"] = {"tt2": "tags_only"}
    settle_scope(run, "tt2", field("genetic"))
    for stage, data in (("facts", {"units": []}), ("tags", {"tags": {}})):
        write(run.output(K.plan_stage(run, stage, "coder")[0], "tt2"), data)
    K.plan_stage(run, "conflicts", "coder")
    adj = K.plan_stage(run, "conflicts", "adjudicator")[0]
    write(run.output(adj, "tt2"), {"entries": []})
    before = snapshot(K.ROOT / "works/codings")
    K.cmd_settle(run)
    assert snapshot(K.ROOT / "works/codings") == before
    assert {p.name for p in (tmp_path / "codings/tt2").iterdir()} == {
        "scope.json", "tags.json", "facts.json", "conflicts.json", "meta.json"}
