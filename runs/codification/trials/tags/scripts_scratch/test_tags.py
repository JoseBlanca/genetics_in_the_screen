import sys
"""Tests for derive_tags.py and compare_tags.py on fixtures. Run: uv run scripts_scratch/test_tags.py"""
import json, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAGS = HERE.parent
sys.path.insert(0, str(TAGS))
sys.path.insert(0, next(str(p / "code/codification") for p in Path(__file__).resolve().parents if (p / "code/codification").is_dir()))
import derive_tags as D
import compare_tags as C

FIX = HERE / "fixtures"
if FIX.exists():
    shutil.rmtree(FIX)
FIX.mkdir()
TL = json.loads((TAGS.parents[3] / "docs/agent_docs/sheets/B/tag_list.json").read_text())
WANTED = D.derived_tags(TL)


def P(pid, kind=("human",), **kw):
    d = {"id": pid, "name": pid, "kind": list(kind), "origin": "natural", "genetic_status": ["none"],
         "variant_origin": "not_applicable", "collectivity": "single", "life_stage": "adult",
         "narrative_role": "supporting", "changes": []}
    d.update(kw)
    return d


def A(order, act, agents=("X",), technique=("not_applicable",), trait=("none",), purpose=("not_stated",),
      patients=(), by_heredity="no", agency="intentional", beneficiary=("none",)):
    return {"order": order, "act": act, "agents": list(agents), "agency": agency,
            "technique": list(technique), "trait": list(trait), "purpose": list(purpose),
            "by_heredity": by_heredity, "beneficiary": list(beneficiary),
            "patients": [{"id": i, "role": r} for i, r in patients]}


def facts(parts, actions, relations=(), coding_basis="complete", **ctx):
    c = {"based_on_real_events": "fiction", "time": "contemporary", "regime": "exceptional",
         "access": "not_applicable", "audience": "adult", "social_axis": ["none"]}
    c.update(ctx)
    return {"imdb_id": "tt0", "participants": parts, "actions": actions, "relations": list(relations),
            "context": c, "coding_basis": coding_basis}


def run(f, conflicts=None, meta=None):
    return D.derive_work(f, conflicts or {"entries": []}, meta or {}, WANTED)["tags"]


checks = 0
def yes(tags, *names):
    global checks
    for n in names:
        assert tags[n] == "yes", (n, tags[n]); checks += 1
def no(tags, *names):
    global checks
    for n in names:
        assert tags[n] == "no", (n, tags[n]); checks += 1

# --- empty work: everything no
t = run(facts([P("X")], []))
assert set(t) == set(WANTED); no(t, *WANTED)

# --- technique tags
t = run(facts([P("X"), P("Y")], [A(1, "create", technique=["cloning", "engineering"], patients=[("Y", "product")]),
                                 A(2, "modify", technique=["evolution"], patients=[("Y", "affected")])]))
yes(t, "cloning", "genetic_engineering", "evolution"); no(t, "mutants", "gene_therapy")

# --- mutants: mutagenesis; undesigned modify; new_mutation participant; contagion and designed unexplained not
yes(run(facts([P("X"), P("Y")], [A(1, "modify", technique=["mutagenesis"], patients=[("Y", "affected")])])), "mutants")
yes(run(facts([P("X"), P("Y")], [A(1, "modify", agency="nonvolitional", technique=["unexplained"], patients=[("Y", "affected")])])), "mutants")
yes(run(facts([P("X", variant_origin="new_mutation")], [])), "mutants")
no(run(facts([P("X"), P("Y")], [A(1, "modify", agency="nonvolitional", technique=["contagion"], patients=[("Y", "affected")])])), "mutants")
no(run(facts([P("X"), P("Y")], [A(1, "modify", technique=["unexplained"], patients=[("Y", "affected")])])), "mutants")

# --- testing
t = run(facts([P("X"), P("Y")], [A(1, "discover", technique=["molecular_test"], trait=["identity"], patients=[("Y", "source")])]))
yes(t, "dna_identification"); no(t, "predictive_testing")
t = run(facts([P("X"), P("Y")], [A(1, "discover", technique=["molecular_test"], trait=["disease"], patients=[("Y", "source")])]))
yes(t, "predictive_testing", "hereditary_disease"); no(t, "dna_identification")
no(run(facts([P("X"), P("Y")], [A(1, "use", technique=["molecular_test"], trait=["whole_genome"], patients=[("Y", "source")])])), "predictive_testing")
yes(run(facts([P("X"), P("E")], [A(1, "create", technique=["assisted_reproduction", "selection"], trait=["sex"], patients=[("E", "product")])])), "predictive_testing")

# --- gene therapy
yes(run(facts([P("X"), P("Y")], [A(1, "modify", technique=["engineering"], purpose=["heal"], patients=[("Y", "affected")])])), "gene_therapy")
yes(run(facts([P("X"), P("Y")], [A(1, "care", technique=["biologic"], purpose=["heal"], patients=[("Y", "affected")])])), "gene_therapy")
no(run(facts([P("X"), P("Y")], [A(1, "care", technique=["none"], trait=["disease"], purpose=["heal"], patients=[("Y", "affected")])])), "gene_therapy")

# --- engineered pathogens
yes(run(facts([P("X"), P("V", kind=["microbe"], origin="engineered")], [A(1, "create", technique=["engineering"], purpose=["weapon"], patients=[("V", "product")])])), "engineered_pathogens")
no(run(facts([P("X"), P("V", kind=["microbe"], origin="engineered")], [A(1, "create", technique=["engineering"], purpose=["heal"], patients=[("V", "product")])])), "engineered_pathogens")
no(run(facts([P("X"), P("V", kind=["microbe"])], [A(1, "damage", agents=["V"], patients=[("X", "affected")])])), "engineered_pathogens")  # natural
yes(run(facts([P("X"), P("V", kind=["microbe"], origin="engineered")], [A(1, "damage", agents=["V"], patients=[("X", "affected")])])), "engineered_pathogens")

# --- disease participant
yes(run(facts([P("X", genetic_status=["disease_variant"])], [])), "hereditary_disease")

# --- eugenics
yes(run(facts([P("X"), P("Y")], [A(1, "reject", purpose=["shape_heredity"], by_heredity="yes", patients=[("Y", "affected")])])), "eugenics", "genetic_discrimination")
yes(run(facts([P("X"), P("U", collectivity="population")], [A(1, "prevent", by_heredity="yes", technique=["none"], patients=[("U", "prevented")])])), "eugenics")
no(run(facts([P("X"), P("D", kind=["animal"])], [A(1, "reject", purpose=["shape_heredity"], patients=[("D", "affected")])])), "eugenics")
yes(run(facts([P("X"), P("U", collectivity="population")], [A(1, "create", technique=["selection"], patients=[("U", "product")])])), "eugenics")

# --- discrimination
no(run(facts([P("X"), P("S", kind=["alien"])], [A(1, "rule", by_heredity="yes", patients=[("S", "affected")])])), "genetic_discrimination")
yes(run(facts([P("X")], [], social_axis=["minority_allegory"])), "genetic_discrimination")
no(run(facts([P("X")], [], social_axis=["class", "race_ethnicity"])), "genetic_discrimination")
no(run(facts([P("X"), P("Y")], [A(1, "damage", by_heredity="yes", patients=[("Y", "affected")])])), "genetic_discrimination")

# --- enhancement
yes(run(facts([P("X"), P("Y")], [A(1, "modify", technique=["engineering"], purpose=["enhance"], patients=[("Y", "affected")])])), "human_enhancement")
yes(run(facts([P("X"), P("S", collectivity="population")], [A(1, "create", technique=["cloning"], trait=["ability"], purpose=["weapon"], patients=[("S", "product")])])), "human_enhancement")
no(run(facts([P("X"), P("S", kind=["alien"])], [A(1, "create", technique=["engineering"], trait=["ability"], purpose=["weapon"], patients=[("S", "product")])])), "human_enhancement")
no(run(facts([P("X"), P("Y")], [A(1, "modify", technique=["mutagenesis"], trait=["ability"], purpose=["control"], patients=[("Y", "affected")])])), "human_enhancement")

# --- donor conception
couple = [{"a": "H", "relation": "partner_of", "b": "W"}]
no(run(facts([P("X"), P("H"), P("W"), P("E")], [A(1, "create", technique=["assisted_reproduction"], patients=[("E", "product"), ("W", "affected"), ("H", "source")])], couple)), "donor_conception")
yes(run(facts([P("X"), P("H"), P("W"), P("E"), P("DN")], [A(1, "create", technique=["assisted_reproduction"], patients=[("E", "product"), ("W", "affected"), ("DN", "source")])], couple)), "donor_conception")
yes(run(facts([P("DN"), P("C", origin="assisted")], [], [{"a": "DN", "relation": "genetic_source_of", "b": "C"}])), "donor_conception")

# --- context
yes(run(facts([P("X")], [], based_on_real_events="dramatised_real")), "based_on_true_story")
no(run(facts([P("X")], [], based_on_real_events="real_setting")), "based_on_true_story")
yes(run(facts([P("X")], [], time="far_future", regime="normalised", access="imposed")), "dystopia")
no(run(facts([P("X")], [], time="far_future", regime="normalised", access="universal")), "dystopia")
yes(run(facts([P("X")], [], time="contemporary", regime="normalised", access="unequal")), "dystopia")
yes(run(facts([P("X")], [], time="near_future", regime=[{"society": "C", "value": "normalised"}, {"society": "O", "value": "natural_only"}],
              access=[{"society": "C", "value": "unequal"}, {"society": "O", "value": "not_applicable"}])), "dystopia")
no(run(facts([P("X")], [], time="near_future", regime=[{"society": "C", "value": "normalised"}, {"society": "O", "value": "natural_only"}],
             access=[{"society": "C", "value": "universal"}, {"society": "O", "value": "unequal"}])), "dystopia")
yes(run(facts([P("X")], [], coding_basis="anthology")), "anthology")

# --- conflicts
F = facts([P("S"), P("H"), P("R", kind=["animal"])],
          [A(1, "use", agents=["S"], purpose=["know"], patients=[("H", "affected"), ("R", "affected")]),
           A(2, "damage", agents=["S"], purpose=["punish"], patients=[("H", "affected")])])
mv = lambda code, victims, acts: {"code": code, "conflict": "c", "victims": victims, "acts": acts, "evidence": {"actions": acts, "dossier": []}}
# experimentation from the facts, no conflict needed
t = run(F, {"entries": [{"code": "AC-H1", "conflict": "n"}]})
yes(t, "human_experimentation", "animal_experimentation", "nature_nurture")   # old coding: use + know, consent unknown
t = run(F, {"entries": []})
yes(t, "human_experimentation"); no(t, "nature_nurture")
F3 = facts([P("S"), P("H")], [A(1, "use", agents=["S"], purpose=["know"], patients=[("H", "affected")])])
F3["actions"][0]["experimental"] = "yes"; F3["actions"][0]["patients"][0]["consent"] = "agreed"
no(run(F3, {"entries": []}), "human_experimentation")                         # agreed, unharmed
F3["actions"][0]["patients"][0]["outcomes"] = [{"domain": "body", "valence": "harm"}]
yes(run(F3, {"entries": []}), "human_experimentation")                        # agreed but harmed
F3["actions"][0]["experimental"] = "no"; F3["actions"][0]["patients"][0]["consent"] = "unaware"
no(run(F3, {"entries": []}), "human_experimentation")                         # not research
F2 = facts([P("S"), P("H")], [A(1, "modify", agents=["S"], technique=["engineering"], purpose=["enhance"], patients=[("H", "affected")])])
yes(run(F2, {"entries": []}), "human_experimentation")
no(run(facts([P("S"), P("H")], [A(2, "damage", agents=["S"], purpose=["punish"], patients=[("H", "affected")])]), {"entries": []}), "human_experimentation")

# --- metadata
m = lambda **kw: dict({"imdb_title_type": "movie", "runtime_minutes": "100", "imdb_genres": "Drama", "wikidata_genres": []}, **kw)
f0 = facts([P("X")], [])
yes(run(f0, meta=m(imdb_title_type="short", runtime_minutes="12")), "short")
yes(run(f0, meta=m(runtime_minutes="30")), "short")
no(run(f0, meta=m(imdb_title_type="tvEpisode", runtime_minutes="25")), "short")
no(run(f0, meta=m(runtime_minutes="\\N")), "short")
yes(run(f0, meta=m(imdb_title_type="tvMovie")), "tv_film")
yes(run(f0, meta=m(imdb_title_type="tvMiniSeries")), "miniseries")
yes(run(f0, meta=m(wikidata_genres=["silent film", "drama film"])), "silent")
t = run(f0, meta=m(imdb_genres="Animation,Comedy"))
yes(t, "animated"); no(t, "anime")
t = run(f0, meta=m(wikidata_genres=["animated film"]))
yes(t, "animated")
t = run(f0, meta=m(imdb_genres="Action,Animation", wikidata_genres=["action anime and manga"]))
yes(t, "anime"); no(t, "animated")
no(run(f0, meta=m(wikidata_genres=["animal film"])), "animated", "anime")

# --- derive main writes files and survives a broken work
wdir = FIX / "derive"
(wdir / "conf").mkdir(parents=True)
(wdir / "good.facts.json").write_text(json.dumps(facts([P("X")], [A(1, "create", technique=["cloning"], patients=[("X", "product")])])))
(wdir / "bad.facts.json").write_text("{not json")
works = {"anchors": ["tt1", "tt2"], "round1": [], "round2": [],
         "works": {"tt1": {"facts": str(wdir / "good.facts.json")}, "tt2": {"facts": str(wdir / "bad.facts.json")}}}
(wdir / "works.json").write_text(json.dumps(works))
(wdir / "meta.json").write_text(json.dumps({"tt1": m()}))
rc = D.main(["--works", str(wdir / "works.json"), "--metadata", str(wdir / "meta.json"), "--conflicts-dir", str(wdir / "conf"),
             "--root", "/", "--out", str(wdir / "out")])
assert rc == 1
d = json.loads((wdir / "out/tt1.tags.json").read_text())
assert d["imdb_id"] == "tt1" and d["tags"]["cloning"] == "yes" and set(d["basis"]) == set(WANTED)
assert not (wdir / "out/tt2.tags.json").exists()
checks += 3

# ================================================================== compare_tags
# alpha on a hand-computed case: (y,y),(y,n),(n,n),(n,n) -> 1 - 7*2/30
a, p, n = C.alpha([[("yes", "yes")], [("yes", "no")], [("no", "no")], [("no", "no")]])
assert abs(a - round(1 - 7 * 2 / 30, 3)) < 1e-9 and p == 0.75 and n == 4
assert C.alpha([[("no", "no")], [("no", "no")]])[0] == "undefined"
assert C.alpha([])[0] == "undefined"
# across weighting: one work with 4 pairs (2 agree) counts as one unit with pct 0.5
assert C.alpha([[("yes", "yes"), ("yes", "no"), ("no", "yes"), ("no", "no")]])[1] == 0.5
checks += 4

HAND = TL["hand_coded_in_trial"]
rd = FIX / "round"
dd = FIX / "derived"
dd.mkdir()


def coder_file(coder, work, yes_tags, **over):
    tags = {t: ("yes" if t in yes_tags else "no") for t in HAND}
    d = {"imdb_id": work, "tags": tags, "evidence": {t: "a line" for t in yes_tags}, "doubts": []}
    d.update(over)
    (rd / coder).mkdir(parents=True, exist_ok=True)
    (rd / coder / f"{work}.tags.json").write_text(json.dumps(d))


plan = {  # work -> coder -> yes tags
    "tt1": {"A1": ["cloning", "aliens"], "A2": ["cloning"], "B1": ["cloning", "aliens"], "B2": ["cloning", "aliens"]},
    "tt2": {"A1": [], "A2": [], "B1": ["twins"], "B2": []},
    "tt3": {"A1": ["cloning"], "A2": ["cloning"], "B1": [], "B2": ["cloning"]},
    "tt4": {"A1": ["aliens"], "A2": ["aliens"], "B1": ["aliens"], "B2": ["aliens"]},
}
for w, cs in plan.items():
    for c, ys in cs.items():
        coder_file(c, w, ys)
# invalid files: missing a tag, bad value, extra uncoded tag, evidence for no, null, wrong id, broken JSON
bad = {t: "no" for t in HAND}
del bad["twins"]
bad["anthology"] = "no"
bad["pets"] = "maybe"
coder_file("A1", "tt5", [], tags=bad, evidence={"aliens": "x"}, doubts=None)
coder_file("A2", "tt5", [], imdb_id="tt9")
(rd / "B1" / "tt5.tags.json").write_text("{oops")
(rd / "B2" / "tt5.tags.json").write_text('{"imdb_id": "tt5", "tags": {"cloning": "yes", "cloning": "no"}, "evidence": {}, "doubts": []}')
for w, cl in {"tt1": "yes", "tt2": "no", "tt3": "no", "tt4": "no"}.items():
    tags = {t: "no" for t in WANTED}
    tags["cloning"] = cl
    (dd / f"{w}.tags.json").write_text(json.dumps({"imdb_id": w, "tags": tags, "basis": {t: "b" for t in WANTED}}))

r = C.compare(rd, dd, TL)
ve = r["validation_errors"]
assert set(ve) == {"A1/tt5.tags.json", "A2/tt5.tags.json", "B1/tt5.tags.json", "B2/tt5.tags.json"}, ve
s = " ".join(ve["A1/tt5.tags.json"])
for frag in ["tag 'twins' missing", "'anthology' is not coded by hand", "'pets' has value 'maybe'",
             "evidence given for no tag 'aliens'", "null at $.doubts", "'doubts' is not a list"]:
    assert frag in s, (frag, s)
assert any("does not match" in e for e in ve["A2/tt5.tags.json"])
assert any("not valid JSON" in e for e in ve["B1/tt5.tags.json"])
assert any("more than once" in e for e in ve["B2/tt5.tags.json"])
assert any("tags missing" in e for e in ve["B2/tt5.tags.json"])
checks += 10
# usable values still used: tt5 enters (A1, A2, B2 have values)
assert "tt5" in r["works"]
cl = r["per_tag"]["cloning"]
# cloning: tt1 all yes; tt3 A yes,yes B no,yes; tt5 B2 says no (last dup), A1/A2 no
assert cl["yes"] == {"A1": 2, "A2": 2, "B1": 1, "B2": 2}, cl["yes"]
assert cl["within_A"]["pct"] == 1.0 and cl["within_B"]["pct"] < 1.0
assert r["per_tag"]["twins"]["few_yes"] and r["per_tag"]["twins"]["works_with_yes"] == 1
assert r["per_tag"]["aliens"]["works_with_yes"] == 2 and r["per_tag"]["aliens"]["few_yes"]
assert r["per_tag"]["nazi"]["within_A"]["alpha"] == "undefined"
cells = {(d["work"], d["tag"]) for d in r["disagreements"]}
assert ("tt1", "aliens") in cells and ("tt2", "twins") in cells and ("tt3", "cloning") in cells and ("tt4", "aliens") not in cells
checks += 6
# calibration: cloning derived yes,no,no,no ; majority tt1 yes, tt3 yes (3 of 4), tt2 no, tt4 no; tt5 no derived file
cal = r["calibration"]["cloning"]
assert cal["majority"]["n"] == 4 and cal["majority"]["pct"] == 0.75, cal
assert cal["coders"]["A1"]["derived_no_coder_yes"] == 1 and cal["coders"]["B1"]["pct"] == 1.0
assert any(d["work"] == "tt3" and d["tag"] == "cloning" for d in r["calibration_disagreements"])
assert r["derived_missing"] == ["tt5"]
assert set(r["calibration"]) == {t for t in WANTED if t in HAND}
checks += 5
# tie case
coder_file("B1", "tt3", ["cloning"]); coder_file("B2", "tt3", [])
r2 = C.compare(rd, dd, TL)
assert r2["calibration"]["cloning"]["majority"]["ties"] == 0  # 3 yes now
coder_file("A2", "tt3", [])
r2 = C.compare(rd, dd, TL)
assert r2["calibration"]["cloning"]["majority"]["ties"] == 1
checks += 2
# main writes the outputs; empty round dir does not crash
assert C.main([str(rd)]) == 0 and (rd / "comparison.json").exists() and "## Calibration" in (rd / "comparison.md").read_text()
empty = FIX / "empty"; empty.mkdir()
assert C.main([str(empty), "--derived", str(dd)]) == 0
checks += 2
print(f"all {checks} checks passed")
