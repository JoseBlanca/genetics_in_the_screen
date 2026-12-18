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
