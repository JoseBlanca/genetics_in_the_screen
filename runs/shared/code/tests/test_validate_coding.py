"""Tests for code/validate_coding.py. Run: uv run --with pytest pytest -q code/tests/

Fixtures: the facts trial's round-1 codings (runs/codification/trials/facts/round1/), copied to a
temporary folder and changed there."""

import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "runs/shared/code"))

import validate_coding as vc  # noqa: E402
import widen_coding  # noqa: E402

ROUND1 = ROOT / "runs/codification/trials/facts/round1"
CLEAN = ROUND1 / "F2/tt21209692.facts.json"  # no errors under the current rules, once updated

# Moved to the practitioners sheet (the curator, 2026-12-20); the round-1 files still have them.
MOVED_TRAITS = ("attitude_to_own_work", "life_outside_work", "method", "manner", "practical_sense",
                "warmth", "fixation", "mental_state", "trait_basis")


def update(data):
    """A round-1 file as it would be coded under the shared rules: without the moved traits, and
    with the slots of the fields."""
    for p in data["participants"]:
        for k in MOVED_TRAITS:
            p.pop(k, None)
    return widen_coding.widen_facts(data)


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

DEFAULTS_P = {"profession": [vc.NA], "units": [vc.NA], "changes": [], "evidence": [], "gender": vc.NA}
DEFAULTS_A = {"unit": vc.NA, "caused_by": [], "backstory": "no", "by_heredity": "no", "by_omission": "no",
              "experimental": "no", "revealed_late": "no", "animal_experiment": "no", "plant_experiment": "no", "cost_to_animal": vc.NA, "technique_reproduction": [vc.NA],
              "technique_care": [vc.NA], "technique_mind": [vc.NA], "practice_status": vc.NA, "instigator": [vc.NONE], "evidence_extra": []}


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
    d = load(ROUND1 / "F2/tt0388629.facts.json")
    assert not [e for e in check(d, "tt0388629").errors if "unit" in e]
    d["actions"][0]["unit"] = "Wano"
    assert has(check(d, "tt0388629"), "unit 'Wano' is not among the work's units")
    d = load(ROUND1 / "F2/tt0388629.facts.json")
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


# ------------------------------------------------------------------ the fields (shared sheets, 2026-12-24)

def first(data, act=None):
    return next(a for a in data["actions"] if a["act"] == act or (act is None and "genetic" in a["field"]))


def medical(data):
    """An operation added to the story: its care, copied with no genetics; medicine is in the background."""
    a = copy.deepcopy(next(x for x in data["actions"] if x["act"] == "care" and x["agency"] == "intentional"))
    a.update(order=max(x["order"] for x in data["actions"]) + 1, technique=[vc.NA], trait=[vc.NONE], by_heredity="no",
             field=["medical"], technique_care=["surgery"], practice_status="established")
    data["actions"].append(a)
    data["fields"].append({"field": "medical", "unit": vc.NA, "relevance": "mention", "identification": "no"})
    return a


def test_an_operation_coded_in_full_has_no_errors():
    d = load()
    medical(d)
    assert check(d).errors == []


def test_an_action_names_its_field_and_none_stands_alone():
    d = load()
    a = medical(d)
    a["field"] = ["medical", "none"]
    assert has(check(d), "field none stands alone")
    a["field"] = ["surgery"]
    assert has(check(d), "'surgery' is not a field")
    a["field"] = []
    assert has(check(d), "field must be a list of fields, or [\"none\"]")
    del a["field"]
    assert has(check(d), "missing field")


def test_the_genetic_field_goes_with_the_genetic_actions():
    d = load()
    a = first(d)
    a.update(field=["none"], practice_status=vc.NA)
    assert has(check(d), f"action {a['order']}: a genetic action without the field genetic")
    d = load()
    a = medical(d)
    a["field"] = ["genetic"]
    assert has(check(d), f"action {a['order']}: the field genetic on an action that is not genetic")


def test_an_argue_has_no_field():
    d = load()
    first(d, act="argue")["field"] = ["medical"]
    assert has(check(d), "an argue has field none")


@pytest.mark.parametrize(("field", "slot", "value"),
                         [("medical", "technique_care", "surgery"), ("veterinary", "technique_care", "putting_down"),
                          ("reproductive", "technique_reproduction", "ivf"), ("psychiatric", "technique_mind", "shock"),
                          ("psychological", "technique_mind", "talking_therapy"),
                          ("mind_not_stated", "technique_mind", "hypnosis")])
def test_each_technique_slot_goes_with_its_fields(field, slot, value):
    d = load()
    a = medical(d)
    d["fields"][-1]["field"] = field
    a.update(field=[field], technique_care=[vc.NA])
    assert has(check(d), f"{slot} is not_applicable on an act of the field {field}")
    a[slot] = [value]
    assert check(d).errors == []
    other = "technique_care" if slot != "technique_care" else "technique_mind"
    a[other] = ["drug"]
    assert has(check(d), f"{other} on an act of none of its fields")


def test_surrogacy_is_marked_on_any_act_and_does_not_make_it_reproductive():
    # the curator, 2026-12-24: a contested social practice, not assisted reproduction
    d = load()
    a = medical(d)
    a["technique_reproduction"] = ["surrogacy"]
    assert check(d).errors == []
    a["technique_reproduction"] = ["surrogacy", "ivf"]
    assert has(check(d), "technique_reproduction on an act of none of its fields")
    d["fields"][-1]["field"] = "reproductive"
    a.update(field=["reproductive"], technique_care=[vc.NA])
    assert check(d).errors == []
    a["technique_reproduction"] = ["surrogacy"]
    assert has(check(d), "surrogacy alone does not make an act reproductive")


def test_medicine_beside_assisted_reproduction_or_the_mind_is_a_warning():
    d = load()
    a = medical(d)
    d["fields"].append({**d["fields"][-1], "field": "psychiatric"})
    a.update(field=["medical", "psychiatric"], technique_mind=["drug"])
    rep = check(d)
    assert rep.errors == []
    assert any("medical beside psychiatric" in w for w in rep.warnings)


def test_practice_status_is_asked_of_the_acts_of_a_field_done_by_people():
    d = load()
    a = medical(d)
    a["practice_status"] = vc.NA
    assert has(check(d), "practice_status: established, new, unheard_of or not_stated")
    del a["practice_status"]
    _, rep = fill_and_check(d)
    assert has(rep, "missing practice_status")
    d = load()
    first(d, act="argue")["practice_status"] = "new"
    assert has(check(d), "practice_status is not_applicable on this act")


def test_a_profession_goes_with_a_clinician():
    d = load()
    p = next(x for x in d["participants"] if "abstract" not in x and "clinician" not in x["expertise"])
    p["profession"] = ["doctor"]
    assert has(check(d), "profession: only a clinician is a doctor")
    p["expertise"] = ["clinician"]
    assert not has(check(d), "profession")
    del p["profession"]
    _, rep = fill_and_check(d)
    assert has(rep, "missing profession")


def test_every_field_of_an_action_is_among_the_fields_of_its_unit():
    d = load()
    medical(d)
    d["fields"].pop()
    assert has(check(d), "field medical is not among the fields of its unit")


def test_the_field_records():
    d = load()
    d["fields"].append(dict(d["fields"][0]))
    assert has(check(d), "genetic twice in one unit")
    d["fields"][-1].update(field="medical", unit="Wano")
    assert has(check(d), "unit 'Wano' is not among the work's units")
    d["fields"][-1].update(unit=vc.NA, identification="yes")
    assert has(check(d), "identification yes is only for genetic")
    del d["fields"]
    assert has(check(d), "missing fields")


def test_an_idea_about_a_practice_and_the_field_of_an_abstract_participant():
    d = load()
    p = next(x for x in d["participants"] if x.get("abstract") == "idea")
    p.update(claim="practice", field=["medical"])
    assert check(d).errors == []
    p["field"] = ["surgery"]
    assert has(check(d), "'surgery' is not a listed value")
    del p["field"]
    assert has(check(d), "missing field")


def test_context_by_field_when_several_drive_the_story():
    d = load()
    medical(d)
    d["fields"][-1]["relevance"] = "relevant"
    assert has(check(d), "realism: a value for each field that drives the story")
    for k in ("regime", "access", "realism"):
        value = d["context"][k]
        d["context"][k] = [{"field": "genetic", "value": value}, {"field": "medical", "value": vc.NS}]
    assert check(d).errors == []
    d["context"]["realism"].pop()
    assert has(check(d), "realism: no value for medical")
    d["context"]["realism"][0]["field"] = "veterinary"
    assert has(check(d), "does not drive the story")


def test_access_is_not_applicable_where_the_field_has_no_intervention_by_people():
    d = load()
    d["context"]["regime"] = [{"field": "genetic", "value": "natural_only"}]
    d["context"]["access"] = [{"field": "genetic", "value": "unequal"}]
    assert has(check(d), "context.access")
    d["context"]["access"][0]["value"] = vc.NA
    assert check(d).errors == []


def test_the_techniques_of_other_fields_are_filled():
    d = load()
    a = medical(d)
    del a["technique"], a["trait"], a["technique_mind"], a["animal_experiment"]
    filled, rep = fill_and_check(d)
    b = next(x for x in filled["actions"] if x["order"] == a["order"])
    assert rep.errors == []
    assert (b["technique"], b["trait"], b["technique_mind"], b["animal_experiment"]) == ([vc.NA], [vc.NONE], [vc.NA], "no")


def test_a_vaccine_made_is_medical_and_its_genetic_technique_is_filled():
    a = {"order": 1, "act": "create", "agency": "intentional", "field": ["medical"], "technique_care": ["vaccine"]}
    vc.fill_action(a, {}, vc.Report("test"), "action 1")
    assert a["technique"] == [vc.NA]


def test_cloning_is_never_assisted_reproduction():
    # the curator, 2026-12-24: also when the story shows the pregnancy or an artificial womb
    d = load()
    a = medical(d)
    d["fields"][-1]["field"] = "reproductive"
    a.update(field=["genetic", "reproductive"], technique=["cloning"], technique_care=[vc.NA],
             technique_reproduction=["artificial_womb"])
    assert has(check(d), "cloning is never reproductive")
    a["technique"] = ["selection"]
    assert not has(check(d), "cloning is never reproductive")


# ------------------------------------------------- what the review of 2026-12-25 found untested or unchecked

@pytest.mark.parametrize(("change", "error"), [
    ({"field": ["medical", "medical"]}, "a field written twice"),
    ({"technique_care": ["surgry"]}, "'surgry' is not a listed value"),
    ({"practice_status": "usual"}, "'usual' is not a listed value"),
    ({"animal_experiment": "maybe"}, "'maybe' is not a listed value"),
], ids=["field twice", "technique", "practice_status", "animal_experiment"])
def test_a_wrong_value_on_an_act_of_a_field_is_an_error(change, error):
    d = load()
    medical(d).update(change)
    assert has(check(d), error), check(d).errors


def test_an_act_of_medicine_needs_its_technique_slot():
    d = load()
    del medical(d)["technique_care"]
    assert has(check(d), "missing technique_care")


def test_a_practice_status_on_an_act_with_no_human_agent_is_a_warning():
    d = load()
    a = medical(d)
    for p in d["participants"]:
        if p["id"] in a["agents"]:
            p["kind"] = ["machine"]
    message = f"action {a['order']}: practice_status"
    assert any(message in w for w in check(d).warnings)
    a["practice_status"] = vc.NA
    rep = check(d)
    assert not any(message in e for e in [*rep.errors, *rep.warnings])


def test_an_unheard_of_practice_is_a_value():
    d = load()
    medical(d)["practice_status"] = "unheard_of"
    assert check(d).errors == []


@pytest.mark.parametrize("profession", [["doctor", "doctor"], ["doctor", vc.NA]], ids=["twice", "beside none"])
def test_a_profession_is_written_once_and_not_applicable_stands_alone(profession):
    d = load()
    p = next(x for x in d["participants"] if "abstract" not in x)
    p.update(expertise=["clinician"], profession=profession)
    assert has(check(d), "profession: each one once, and not_applicable alone")
    p["profession"] = [vc.NA]
    assert has(check(d), "a clinician needs a profession")


def test_the_field_of_an_idea_is_written_once():
    d = load()
    p = next(x for x in d["participants"] if x.get("abstract") == "idea")
    p["field"] = ["genetic", "genetic"]
    assert has(check(d), "a field written twice")
    p["field"] = ["genetic", "none"]
    assert has(check(d), "field none stands alone")


def test_a_field_that_drives_the_story_with_no_act_is_a_warning():
    d = load()
    d["fields"].append({"field": "medical", "unit": vc.NA, "relevance": "central", "identification": "no"})
    message = "medical drives the story but no action has it"
    assert any(message in w for w in check(d).warnings)
    d["fields"].pop()
    medical(d)
    d["fields"][-1]["relevance"] = "central"
    assert not any(message in w for w in check(d).warnings)


def test_a_facet_has_one_value_for_each_field_and_society():
    d = load()
    value = d["context"]["regime"]
    d["context"]["regime"] = [{"field": "genetic", "value": value}, {"field": "genetic", "value": vc.NS}]
    assert has(check(d), "regime: two values for one field and society")


@pytest.mark.parametrize("key", ["regime", "access", "realism"])
def test_every_facet_by_field_needs_a_value_for_each_driving_field(key):
    d = load()
    medical(d)
    d["fields"][-1]["relevance"] = "relevant"
    d["context"][key] = [{"field": "genetic", "value": vc.NS}]
    assert has(check(d), f"{key}: no value for medical")


@pytest.mark.parametrize(("regime", "access", "wrong"), [
    ("natural_only", [{"society": "S", "value": "unequal"}], True),
    ("natural_only", [{"society": "S", "value": vc.NA}], False),
    ([{"field": "genetic", "value": "natural_only"}], [{"field": "genetic", "society": "S", "value": "unequal"}], True),
    ([{"society": "S", "value": "natural_only"}, {"society": "T", "value": "normalised"}],
     [{"society": "S", "value": vc.NA}, {"society": "T", "value": "unequal"}], False),
], ids=["access by society", "none anywhere", "society within a field", "each society its own"])
def test_a_natural_regime_has_no_access_however_the_two_are_split(regime, access, wrong):
    assert vc.natural_with_access(regime, access) is wrong


# ------------------------------------------------------------------ after the trial (2026-12-26)

def test_an_act_may_both_treat_and_study():
    d = load()
    a = medical(d)
    a.update(field=["medical", "medical_research"], technique_care=["drug"])
    d["fields"].append({"field": "medical_research", "unit": vc.NA, "relevance": "mention", "identification": "no"})
    rep = check(d)
    assert not rep.errors and not any("beside medical" in w for w in rep.warnings)


def test_research_on_the_mind_is_not_also_medical_research():
    d = load()
    a = medical(d)
    a.update(field=["medical_research", "psychological"], technique_mind=["experiment"])
    assert any("medical_research beside psychological" in w for w in check(d).warnings)


@pytest.mark.parametrize("value", ["emergency", "isolation"])
def test_the_new_kinds_of_care(value):
    d = load()
    medical(d)["technique_care"] = [value]
    assert not check(d).errors


@pytest.mark.parametrize(
    ("act", "expertise", "allowed"),
    [("discover", "legal", True), ("reject", "lay", True), ("damage", "lay", True), ("care", "lay", False),
     ("discover", "clinician", False), ("damage", "scientist", False)])
def test_practice_status_may_not_apply_to_an_outsiders_act(act, expertise, allowed):
    a = {"act": act, "agency": "intentional", "field": ["medical"], "agents": ["DR"]}
    assert vc.may_lack_practice_status(a, {"DR": {"expertise": [expertise]}}) is allowed


def test_research_alone_takes_a_technique_of_care():
    d = load()
    a = medical(d)
    d["fields"][-1]["field"] = "medical_research"
    a.update(field=["medical_research"], technique_care=["drug"])
    assert not check(d).errors


@pytest.mark.parametrize("value", ["paramedic", "student"])
def test_the_new_professions(value):
    assert value in vc.V["profession"]


@pytest.mark.parametrize(("act", "is_error"), [("damage", False), ("rule", False), ("use", True), ("care", True)])
def test_an_outsiders_act_passes_the_check_without_practice_status(act, is_error):
    d = load()
    a = medical(d)
    a.update(act=act, practice_status=vc.NA)
    for x in a["agents"]:
        next(p for p in d["participants"] if p["id"] == x).update(expertise=["lay"], profession=[vc.NA])
    assert has(check(d), "practice_status: established") is is_error


@pytest.mark.parametrize(
    ("success", "field", "warned"),
    [("failed", "reproductive", False), ("stopped", "reproductive", False), ("achieved", "reproductive", True)])
def test_only_a_making_that_came_to_nothing_may_lack_a_product(success, field, warned):
    d = load()
    a = medical(d)
    d["fields"][-1]["field"] = field
    a.update(act="create", field=[field], technique_reproduction=["insemination"], technique_care=[vc.NA],
             success=success, expression=vc.NA, trait=[vc.NONE])
    warnings = check(d).warnings
    assert any("a create with no product" in w for w in warnings) is warned
    assert not any("expression not_applicable" in w for w in warnings)
    a["trait"] = ["disease"]
    assert any("expression not_applicable" in w for w in check(d).warnings)


# ------------------------------------------------- the study of nature (the curator, 2026-12-25 and 27)

def nature(data):
    """A zoologist catches an animal to study it, added to the story as a field of its own."""
    a = medical(data)
    data["fields"][-1].update(field="nature_study", relevance="relevant")
    data["defends_nature"] = "no"
    a.update(act="use", field=["nature_study"], technique_care=[vc.NA], cost_to_animal="disturbance")
    for facet in vc.FIELD_FACETS:
        value = data["context"][facet]
        data["context"][facet] = [{"field": f, "value": value} for f in ("genetic", "nature_study")]
    for x in a["agents"]:
        next(p for p in data["participants"] if p["id"] == x).update(
            kind=["human"], collectivity="single", expertise=["scientist"], profession=["zoologist"])
    return a


def test_a_study_of_nature_coded_in_full_has_no_errors():
    d = load()
    nature(d)
    assert check(d).errors == []


@pytest.mark.parametrize("slot", ["cost_to_animal", "plant_experiment"])
def test_a_study_of_nature_needs_its_cost_and_the_plant_question_has_a_default(slot):
    d = load()
    a = nature(d)
    a["plant_experiment"] = "yes"
    del a[slot]
    filled, rep = fill_and_check(d)
    assert has(rep, "missing cost_to_animal") is (slot == "cost_to_animal")
    if slot == "plant_experiment":
        assert filled["actions"][-1]["plant_experiment"] == "no"


def test_an_experiment_on_an_animal_in_any_field_says_what_it_cost():
    d = load()
    a = medical(d)
    a["animal_experiment"] = "yes"
    assert has(check(d), "cost_to_animal is not_applicable on an experiment on an animal")
    del a["cost_to_animal"]
    _, rep = fill_and_check(d)
    assert has(rep, "missing cost_to_animal")
    a["cost_to_animal"] = "injury_or_death"
    assert check(d).errors == []


def test_the_cost_to_an_animal_is_not_asked_of_other_acts():
    d = load()
    a = medical(d)
    del a["cost_to_animal"]
    filled, rep = fill_and_check(d)
    assert (filled["actions"][-1]["cost_to_animal"], rep.errors) == (vc.NA, [])
    a["cost_to_animal"] = "none"
    assert has(check(d), "cost_to_animal on an act that studies no animal")


def test_telling_what_a_study_found_costs_the_animal_nothing_to_code():
    d = load()
    a = nature(d)
    a.update(act="reveal", stance=vc.NA)
    del a["cost_to_animal"]
    filled, rep = fill_and_check(d)
    assert filled["actions"][-1]["cost_to_animal"] == vc.NA
    assert not has(rep, "cost_to_animal")


@pytest.mark.parametrize(("change", "error"), [
    ({"cost_to_animal": "death"}, "'death' is not a listed value"),
    ({"plant_experiment": "maybe"}, "'maybe' is not a listed value"),
], ids=["cost", "plants"])
def test_a_wrong_value_on_a_study_of_nature_is_an_error(change, error):
    d = load()
    nature(d).update(change)
    assert has(check(d), error)


def test_whoever_studies_nature_has_a_profession():
    d = load()
    a = nature(d)
    p = next(p for p in d["participants"] if p["id"] == a["agents"][0])
    p["profession"] = [vc.NA]
    assert has(check(d), f"participant {p['id']}: studies nature: needs a profession")
    p.update(expertise=["lay"], profession=["amateur_naturalist"])
    assert check(d).errors == []
    p["profession"] = ["doctor"]
    assert has(check(d), "profession: only a clinician is a doctor")


@pytest.mark.parametrize("value", ["zoologist", "botanist", "ecologist_naturalist", "ethologist_primatologist", "marine_biologist",
                                   "insect_or_bird_specialist", "palaeontologist", "biologist_not_stated", "amateur_naturalist"])
def test_the_professions_of_those_who_study_nature(value):
    assert value in vc.V["profession"]


def test_the_defence_of_nature_is_asked_of_a_work_that_studies_it():
    d = load()
    nature(d)
    d["defends_nature"] = vc.NA
    assert has(check(d), "defends_nature: yes or no when the study of nature is a field of the work")
    del d["defends_nature"]
    _, rep = fill_and_check(d)
    assert has(rep, "missing defends_nature")
    d = load()
    del d["defends_nature"]
    filled, rep = fill_and_check(d)
    assert (filled["defends_nature"], rep.errors) == (vc.NA, [])
    d["defends_nature"] = "yes"
    assert has(check(d), "defends_nature is not_applicable")


# ------------------------------------------------- applied knowledge of nature (the curator, 2026-12-28)

def practice(data):
    """A hired crew sprays a plague of insects, added to the story as a field of its own."""
    a = nature(data)
    data["fields"][-1]["field"] = "nature_practice"
    data["defends_nature"] = vc.NA
    a.update(field=["nature_practice"], practice_kind=["pest_control"], cost_to_animal="injury_or_death")
    for facet in vc.FIELD_FACETS:
        data["context"][facet][-1]["field"] = "nature_practice"
    for x in a["agents"]:
        next(p for p in data["participants"] if p["id"] == x).update(expertise=["lay"], profession=["pest_controller"])
    return a


def test_a_practice_on_nature_coded_in_full_has_no_errors():
    d = load()
    practice(d)
    assert check(d).errors == []


@pytest.mark.parametrize(("slot", "error"), [
    ("practice_kind", "missing practice_kind"),
    ("cost_to_animal", "missing cost_to_animal"),
])
def test_a_practice_on_nature_needs_its_kind_and_its_cost(slot, error):
    d = load()
    del practice(d)[slot]
    _, rep = fill_and_check(d)
    assert has(rep, error)


@pytest.mark.parametrize(("value", "error"), [
    (["hunting"], "'hunting' is not a listed value"),
    ([vc.NA], "practice_kind is not_applicable on an act of nature_practice"),
])
def test_a_wrong_kind_of_practice_is_an_error(value, error):
    d = load()
    practice(d)["practice_kind"] = value
    assert has(check(d), error)


def test_the_kind_of_practice_is_asked_only_of_that_field():
    d = load()
    a = nature(d)
    del a["practice_kind"]
    filled, rep = fill_and_check(d)
    assert (filled["actions"][-1]["practice_kind"], rep.errors) == ([vc.NA], [])
    a["practice_kind"] = ["conservation"]
    assert has(check(d), "practice_kind on an act that is not of nature_practice")


def test_one_plant_tended_for_itself_is_a_kind_of_practice():
    d = load()
    practice(d)["practice_kind"] = ["one_plant"]
    assert check(d).errors == []


def test_a_coding_settled_before_the_field_existed_is_still_right():
    d = load()
    nature(d)
    for a in d["actions"]:
        del a["practice_kind"]
    assert check(d).errors == []


def test_whoever_works_on_nature_has_a_profession():
    d = load()
    a = practice(d)
    p = next(p for p in d["participants"] if p["id"] == a["agents"][0])
    p["profession"] = [vc.NA]
    assert has(check(d), f"participant {p['id']}: works on nature: needs a profession")


def test_an_act_can_study_nature_and_apply_what_is_known():
    d = load()
    a = practice(d)
    a["field"] = ["nature_study", "nature_practice"]
    d["fields"].append({**d["fields"][-1], "field": "nature_study"})
    d["defends_nature"] = "no"
    for facet in vc.FIELD_FACETS:
        d["context"][facet].append({"field": "nature_study", "value": d["context"][facet][-1]["value"]})
    assert check(d).errors == []


@pytest.mark.parametrize("value", ["farmer_grower", "pest_controller", "ranger_warden", "conservationist", "wildlife_carer", "agronomist", "amateur_practitioner"])
def test_the_professions_of_those_who_work_on_nature(value):
    assert value in vc.V["profession"]
