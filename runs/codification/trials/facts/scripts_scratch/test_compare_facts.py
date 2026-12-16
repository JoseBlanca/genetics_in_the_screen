"""Tests for compare_facts.py. Run: uv run pytest -q scripts_scratch/test_compare_facts.py
(from trials/facts/). Fixtures are built from the old codings in a temporary round folder."""

import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import compare_facts as cf  # noqa: E402


def old(wid):
    works = cf.dc.load_works()["works"]
    return json.loads((cf.ROOT / works[wid]["facts"]).read_text())


def new_format(d):
    """Bring an old coding up to the new format's required keys."""
    d = copy.deepcopy(d)
    d.setdefault("central_conflict", "x")
    d.setdefault("units", [])
    d.setdefault("amendments", [])
    for p in d["participants"]:
        p.setdefault("units", ["not_applicable"])
        if "abstract" not in p:
            p.setdefault("story_end", [])
    for a in d["actions"]:
        a.setdefault("unit", "not_applicable")
        a.setdefault("experimental", "no")
        if a.get("act") == "argue":  # never genetic (curator, 2026-12-16)
            a["technique"], a["trait"] = ["not_applicable"], ["none"]
    return d


def make_round(tmp, f1, f2):
    rd = tmp / "roundT"
    for cd, datas in (("F1", f1), ("F2", f2)):
        (rd / cd).mkdir(parents=True)
        for wid, d in datas.items():
            (rd / cd / f"{wid}.facts.json").write_text(json.dumps(d))
    return rd


def test_names():
    assert cf.name_sim("Dr. Lucy Mirando", "Lucy Mirando") >= 0.9
    assert cf.name_sim("the FDA", "FDA") == 1.0
    m = cf.match_names(["Mija", "Okja", "Mirando Corporation"], ["Okja (the super pig)", "Mirando Corp", "Mija"])
    assert m["Mija"] == "Mija" and m["Okja"].startswith("Okja") and m["Mirando Corporation"] == "Mirando Corp"
    assert cf.match_names(["Mija"], ["Jay"]) == {}


def test_identical_codings_agree(tmp_path):
    datas = {w: new_format(old(w)) for w in cf.WORKS}
    rd = make_round(tmp_path, datas, datas)
    res = cf.run(rd, ["F1", "F2"], with_old=False)
    v = res["validation"]["F1"]
    assert all(not e for w, e in v.items() if w != "tt0388629"), v
    assert all("but the work has no units" in e for e in v["tt0388629"])  # old coding: labels, no list
    g = res["agreement"]["F1/F2"]
    for fam, v in g.items():
        assert v["value"] in (1.0, "undefined") or v["pct"] == 1.0, (fam, v)
    md = cf.to_md(res)
    assert "## Agreement" in md


def test_differences_found(tmp_path):
    a = new_format(old("tt3967856"))
    b = copy.deepcopy(a)
    b["context"]["access"] = "imposed"
    act = next(x for x in b["actions"] if x["act"] == "use")
    act["experimental"] = "yes"
    act["purpose"] = list(act["purpose"]) + ["know"]
    rd = make_round(tmp_path, {"tt3967856": a}, {"tt3967856": b})
    res = cf.run(rd, ["F1", "F2"], with_old=False)
    d = res["per_work"]["F1/F2"]["tt3967856"]["diff"]
    assert d["context"]["access"][1] == "imposed"
    assert d["experimental"]["only_b"]
    fx = " ".join(res["fixes"]["F2"])
    assert "experimental act with purpose know [" in fx
    assert "animal_experimentation yes" in fx


def test_story_end_and_validation(tmp_path):
    a = new_format(old("tt0083959"))
    b = copy.deepcopy(a)
    p = next(x for x in b["participants"] if "abstract" not in x)
    last = b["actions"][-1]
    ids = set(last["agents"]) | {q["id"] for q in last["patients"]}
    p["story_end"] = [{"action": last["order"], "fate": "death"}]
    errs = cf.validate(b, "tt0083959")
    if p["id"] not in ids:
        assert any("story_end" in e for e in errs)
    b["actions"][0]["caused_by"] = [999]
    assert any("caused_by 999" in e for e in cf.validate(b, "tt0083959"))
    pa, pb = cf.profile(a), cf.profile(b)
    cmp = cf.compare_pair(pa, pb)
    assert cmp["diff"]["story_end"] and cmp["pairs"]["story_end"] == [("no_end", "death")]


def test_units_validation():
    d = new_format(old("tt0388629"))
    d["units"] = [{"label": "Egghead", "kind": "arc", "central_conflict": "x"}]
    errs = cf.validate(d, "tt0388629")
    assert any("not in units" in e for e in errs)
    for a in d["actions"]:
        a["unit"] = "Egghead"
    for p in d["participants"]:
        p["units"] = ["Egghead"]
    assert not [e for e in cf.validate(d, "tt0388629") if "unit" in e]


def test_declined_help_not_practitioner():
    d = new_format(old("tt21209692"))
    a = copy.deepcopy(next(x for x in d["actions"] if x["agents"]))
    a.update(order=900, act="care", technique=["engineering"], trait=["disease"], success="stopped",
             by_heredity="no", agents=[d["participants"][0]["id"]])
    d["actions"].append(a)
    pr = cf.profile(d)["practitioners"]
    base = cf.profile(new_format(old("tt21209692")))["practitioners"]
    assert set(pr) == set(base)


def test_dice():
    assert cf.dice([(True, True), (True, False)]) == 2 / 3
    assert cf.dice([]) == "undefined"


def test_selection_of_animals_is_not_eugenics():
    d = json.loads((cf.HERE / "round1/F1/tt3967856.facts.json").read_text())
    tags = cf.dt.derive_work(d, {"entries": []}, {}, list(cf.FACT_TAGS))["tags"]
    assert tags["eugenics"] == "no"  # Mirando breeds pigs (selection, company as beneficiary)


def test_argue_is_never_genetic():
    d = new_format(old("tt0901230"))
    a = next(x for x in d["actions"] if x["act"] == "argue")
    assert not cf.validate(d, "tt0901230")
    a["technique"] = ["natural_reproduction"]
    assert any("never genetic" in e for e in cf.validate(d, "tt0901230"))
    assert not cf.dc.Facts.is_genetic(a)
