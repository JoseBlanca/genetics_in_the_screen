"""Tests for code/validate_coding.py. Run: uv run --with pytest pytest -q code/tests/

Fixtures: the facts trial's round-1 codings (runs/codification/trials/facts/round1/), copied to a
temporary folder and changed there."""

import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

import validate_coding as vc  # noqa: E402

ROUND1 = ROOT / "runs/codification/trials/facts/round1"
CLEAN = ROUND1 / "F2/tt21209692.facts.json"  # no errors under the current rules, once updated

# Moved to the practitioners sheet (the curator, 2026-12-20); the round-1 files still have them.
MOVED_TRAITS = ("attitude_to_own_work", "life_outside_work", "method", "manner", "practical_sense",
                "warmth", "fixation", "mental_state", "trait_basis")


def update(data):
    """A round-1 file as it would be coded under the current rules: without the moved traits."""
    for p in data["participants"]:
        for k in MOVED_TRAITS:
            p.pop(k, None)
    return data


def load(path=CLEAN):
    return update(json.loads(path.read_text()))


def check(data, imdb_id="tt21209692"):
    rep = vc.Report("test")
    vc.validate_facts(data, rep, imdb_id)
    return rep


def fill_and_check(data, imdb_id="tt21209692"):
    rep = vc.Report("test")
    d = copy.deepcopy(data)
    vc.fill_defaults(d, rep)
    vc.validate_facts(d, rep, imdb_id)
    return d, rep


def has(rep, text):
    return any(text in e for e in rep.errors)


# -------------------------------------------------------------------------- the clean file

def test_clean_file_has_no_errors():
    assert check(load()).errors == []


def test_all_round1_files_parse_and_validate_without_crashing():
    for f in sorted(ROUND1.glob("F*/*.facts.json")):
        rep = check(json.loads(f.read_text()), f.name.split(".")[0])
        assert isinstance(rep.errors, list)


# ---------------------------------------------------------------------------------- filling

DEFAULTS_P = {"units": [vc.NA], "changes": [], "evidence": [], "gender": vc.NA}
DEFAULTS_A = {"unit": vc.NA, "caused_by": [], "backstory": "no", "by_heredity": "no", "by_omission": "no",
              "experimental": "no", "revealed_late": "no", "instigator": [vc.NONE], "evidence_extra": []}


def sparse(data):
    """What a coder may write under decision 4: drop slots at their plain defaults."""
    d = copy.deepcopy(data)
    for p in d["participants"]:
        for k, v in DEFAULTS_P.items():
            if p.get(k) == v:
                del p[k]
    for a in d["actions"]:
        for k, v in DEFAULTS_A.items():
            if a.get(k) == v:
                del a[k]
        if a["act"] not in vc.GENETIC_ACTS and a.get("expression") == vc.NA:
            del a["expression"]
        if a["act"] not in ("argue", "reveal") and a.get("stance") == vc.NA:
            del a["stance"]
    for r in d["relations"]:
        if r.get("revealed_late") == "no":
            del r["revealed_late"]
        if r.get("changes") == []:
            del r["changes"]
    return d


def test_fill_restores_the_defaults():
    full = load()
    thin = sparse(full)
    assert thin != full
    filled, rep = fill_and_check(thin)
    assert rep.errors == []
    assert rep.filled
    assert filled == full


def test_fill_never_fills_a_choice():
    d = load()
    a = next(x for x in d["actions"] if x["act"] == "care" and x["agency"] == "intentional")
    q = a["patients"][0]
    del q["consent"]
    _, rep = fill_and_check(d)
    assert has(rep, "missing consent")
    assert not any("consent" in f and f"action {a['order']}" in f for f in rep.filled)


def test_fill_consent_not_applicable_for_addressee():
    d = load()
    a = next(x for x in d["actions"] if x["act"] == "argue")
    q = next(x for x in a["patients"] if x["role"] == "addressee")
    del q["consent"]
    filled, rep = fill_and_check(d)
    assert not rep.errors
    assert any(f.endswith('consent = "not_applicable"') for f in rep.filled)


def test_fill_writes_the_file(tmp_path):
    f = tmp_path / "tt21209692.facts.json"
    f.write_text(json.dumps(sparse(load())))
    rep = vc.process(f, fill=True)
    assert rep.errors == [] and rep.filled
    assert json.loads(f.read_text()) == load()


def test_check_without_fill_reports_missing_slots(tmp_path):
    f = tmp_path / "tt21209692.facts.json"
    f.write_text(json.dumps(sparse(load())))
    rep = vc.process(f, fill=False)
    assert rep.errors and not rep.filled


# ------------------------------------------------------------------------------- the checks

def test_null():
    d = load()
    d["actions"][0]["motive"] = None
    assert has(check(d), "null")


def test_unknown_value():
    d = load()
    d["actions"][0]["act"] = "kill"
    assert has(check(d), "'kill' is not a listed value")


def test_several_must_be_list():
    d = load()
    d["actions"][0]["purpose"] = "heal"
    assert has(check(d), "must be a list")


def test_references():
    d = load()
    d["actions"][0]["agents"] = ["XX"]
    d["actions"][1]["caused_by"] = [999]
    rep = check(d)
    assert has(rep, "agents 'XX' is not a participant")
    assert has(rep, "caused_by 999 is not an action")


def test_story_end():
    d = load()
    p = next(x for x in d["participants"] if x.get("story_end"))
    other = next(a for a in d["actions"]
                 if p["id"] not in set(a["agents"]) | {q["id"] for q in a["patients"]})
    p["story_end"] = [{"action": other["order"], "fate": "death"}]
    assert has(check(d), "not agent or patient of its story_end action")
    p["story_end"] = [{"action": 999, "fate": "death"}]
    assert has(check(d), "story_end action 999 is not an action")
    p["story_end"] = [{"action": other["order"], "fate": "reward"}]
    assert has(check(d), "'reward' is not a listed value")


def test_argue_never_genetic():
    d = load()
    a = next(x for x in d["actions"] if x["act"] == "argue")
    a["technique"] = ["engineering"]
    assert has(check(d), "an argue is never genetic")


def test_consent_by_role():
    d = load()
    a = next(x for x in d["actions"] if x["act"] == "argue")
    q = next(x for x in a["patients"] if x["role"] == "addressee")
    q["consent"] = "agreed"
    assert has(check(d), "consent is not_applicable")


def test_one_topic():
    d = load()
    a = next(x for x in d["actions"] if x["act"] == "argue")
    a["patients"] = [q for q in a["patients"] if q["role"] != "topic"]
    assert has(check(d), "exactly one topic")


def test_agency_rules():
    d = load()
    a = d["actions"][0]
    a["agency"] = "nonvolitional"
    a["purpose"] = ["heal"]
    rep = check(d)
    assert has(rep, "purpose is not_applicable for agency nonvolitional")


def test_units():
    d = json.loads((ROUND1 / "F2/tt0388629.facts.json").read_text())
    assert not [e for e in check(d, "tt0388629").errors if "unit" in e]
    d["actions"][0]["unit"] = "Wano"
    assert has(check(d, "tt0388629"), "unit 'Wano' is not among the work's units")
    d = json.loads((ROUND1 / "F2/tt0388629.facts.json").read_text())
    p = next(x for x in d["participants"] if "abstract" not in x)
    p["narrative_role"] = "protagonist"
    assert has(check(d, "tt0388629"), "narrative_role is a list")


def test_imdb_id_matches_file_name():
    assert has(check(load(), "tt0000000"), "does not match the file name")


@pytest.mark.parametrize("trait", MOVED_TRAITS)
def test_moved_traits_are_errors(trait):
    # the eight traits and their basis are coded by the practitioners step (the curator, 2026-12-20)
    d = load()
    p = next(x for x in d["participants"] if x.get("mind") == "person" and x.get("collectivity") == "single")
    p[trait] = {} if trait == "trait_basis" else "not_stated"
    assert has(check(d), f"{trait}: coded by the practitioners step, not here")


def test_fill_does_not_write_the_moved_traits():
    d = load()
    p = next(x for x in d["participants"] if "expertise" in x and "scientist" in x["expertise"])
    filled, rep = fill_and_check(d)
    assert not rep.errors
    q = next(x for x in filled["participants"] if x["id"] == p["id"])
    assert not set(MOVED_TRAITS) & set(q)


def test_origin_altered_and_trait_kinship_are_listed():
    # pending items 5 and 9 (the curator, 2026-12-20)
    d = load()
    p = next(x for x in d["participants"] if "abstract" not in x)
    p["origin"] = "altered"
    a = next(x for x in d["actions"] if x["trait"] not in (["none"], ["not_applicable"]))
    a["trait"] = ["kinship"]
    rep = check(d)
    assert not has(rep, "'altered' is not a listed value")
    assert not has(rep, "'kinship' is not a listed value")


def test_cli(tmp_path, capsys):
    f = tmp_path / "tt21209692.facts.json"
    f.write_text(json.dumps(load()))
    assert vc.main(["facts", str(tmp_path)]) == 0
    d = load()
    d["actions"][0]["act"] = "kill"
    f.write_text(json.dumps(d))
    rpt = tmp_path / "r.json"
    assert vc.main(["facts", str(f), "--report", str(rpt)]) == 1
    assert json.loads(rpt.read_text())[str(f)]["errors"]


def test_story_end_has_no_default():
    d = load()
    p = next(x for x in d["participants"] if "abstract" not in x)
    del p["story_end"]
    assert has(check(d), "missing story_end (no default: write it)")


def test_create_coded_not_applicable_is_not_genetic():
    # ordinary IVF or ordinary medicine (curator, 2026-12-18)
    assert not vc.is_genetic({"act": "create", "technique": ["not_applicable"], "by_heredity": "no"}, {})
    assert vc.is_genetic({"act": "create", "technique": ["not_applicable"], "by_heredity": "yes"}, {})
    assert vc.is_genetic({"act": "create", "technique": ["assisted_reproduction"]}, {})


# ------------------------------------------- placed_after and changes of list traits (2026-12-21)

@pytest.mark.parametrize(("placed_after", "error"), [(0, False), (1, False), ("x", True), (999, True), (True, True)],
                         ids=["before_all", "earlier_action", "not_an_order", "no_such_action", "true_is_not_1"])
def test_placed_after_names_0_or_an_earlier_action(placed_after, error):
    d = load()
    last = max(a["order"] for a in d["actions"])
    d["actions"][-1]["placed_after"] = placed_after
    assert d["actions"][-1]["order"] == last
    assert has(check(d), "placed_after") is error


def test_placed_after_a_later_action_is_an_error():
    d = load()
    first = min(d["actions"], key=lambda a: a["order"])
    first["placed_after"] = max(a["order"] for a in d["actions"])
    assert has(check(d), "placed_after")


@pytest.mark.parametrize(("value", "error"), [(["human", "animal"], False), ("human, animal", True),
                                              ("human", True), (["human", "dragon"], True)],
                         ids=["list", "comma_string", "bare_string", "unknown_value"])
def test_change_of_a_list_trait_is_a_list_of_values(value, error):
    d = load()
    p = next(x for x in d["participants"] if "abstract" not in x)
    p["changes"] = [{"trait": "kind", "value": value, "after": d["actions"][0]["order"],
                     "because_of": "development"}]
    assert has(check(d), "change of kind") is error


def test_an_action_placed_after_itself_is_an_error():
    d = load()
    last = d["actions"][-1]
    last["placed_after"] = last["order"]
    assert has(check(d), "placed_after")


@pytest.mark.parametrize(("act", "error"), [("reveal", False), ("conceal", False), ("discover", False),
                                            ("care", True)],
                         ids=["reveal", "conceal", "discover", "care"])
def test_trait_origin_is_only_for_discover_reveal_and_conceal(act, error):
    # trait value `origin` (curator, 2026-12-22): whether something was made, changed or is natural
    d = load()
    a = d["actions"][0]
    a["act"], a["trait"] = act, ["origin"]
    messages = [e for e in check(d).errors if "origin" in str(e)]
    assert bool(messages) is error, messages
