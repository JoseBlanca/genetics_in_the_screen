"""Scratch: per stored work, the places the rules of 2026-12-22 chosen for the targeted revision could
touch (pointers for the revisers, not verdicts). From the stored codings only.
  AC   every AC-H1 entry (conflicts sheet: only for someone the work treats as a person; no entry for
       a creature not treated as one or for how a power was made)
  POR  every portrayal record `mixed` (judgements §10: a cure of the same practice's harm, or a side use
       with no result, does not make it mixed)
  WRN  every warning entry; flagged when it cites an act judged `endorsed` (warnings W6b: a harm the
       work presents as a rescue is not entered)
  CAR  judgement records the derivation now rejects (judgements §4: an element cited on both poles of
       a decided MT carries nothing and is judged from the facts)
  ORI  discover, reveal, conceal actions with trait identity, not_stated or none whose source, topic or
       affected patient was made or altered, or is a germ (facts: trait value `origin`)
Run: uv run runs/codification/revision_1222/candidates.py  -> candidates.json, counts on stdout"""
import json, sys
from pathlib import Path
H = Path(__file__).parent; R = H.parents[2]
sys.path.insert(0, str(R/"code/codification"))
import derive_common as C, derive_portrayal as D
MADE = {"assisted", "selected", "cloned", "engineered", "assembled", "altered"}
L = lambda x: x if isinstance(x, list) else [x]
import csv
TITLE = {r["imdb_id"]: r["title"] for r in csv.DictReader(open(R/"results/codings/works.csv", encoding="utf-8"))}
out = {}
for d in sorted((R/"works/codings").iterdir()):
    i = d.name
    if not (d/"facts.json").exists(): continue
    F = json.load(open(d/"facts.json")); meta = json.load(open(d/"meta.json"))
    c = {}
    P = {p["id"]: p for p in F["participants"]}
    made = {k for k, p in P.items() if p.get("origin") in MADE or any(ch["trait"] == "origin" for ch in p.get("changes", []))
            or "microbe" in L(p.get("kind", []))}
    ori = []
    for a in F["actions"]:
        if a["act"] in ("discover", "reveal", "conceal") and set(L(a["trait"])) & {"identity", "not_stated", "none"} \
                and "origin" not in L(a["trait"]):
            hit = sorted({q["id"] for q in a["patients"] if q["role"] in ("source", "topic", "affected")} & made)
            if hit: ori.append({"action": a["order"], "act": a["act"], "trait": a["trait"], "made_patients": hit})
    if ori: c["ORI"] = ori
    if (d/"conflicts.json").exists():
        E = json.load(open(d/"conflicts.json"))["entries"]
        ac = [{"entry": k, "code": e["code"], "conflict": e["conflict"], "unit": e["unit"], "borne_out": e["borne_out"]}
              for k, e in enumerate(E) if e["code"].startswith("AC-H1")]
        if ac: c["AC"] = ac
    if (d/"judgements.json").exists():
        J = json.load(open(d/"judgements.json"))
        por = [{"unit": p["unit"], "value": p["value"]} for p in J["portrayal"] if p["value"] == "mixed"]
        if por: c["POR"] = por
        endorsed = {(j["ref"], j["unit"]) for j in J["judgements"] if j["element"] == "action" and j["value"] == "endorsed"}
        der, rep = D.derive(J, i, C.Facts(F), C.Conflicts(C.load_json(d/"conflicts.json")))
        car = [e.splitlines()[0] for e in rep.as_dict()["errors"]]
        if car: c["CAR"] = car
    else:
        endorsed = set()
    if (d/"warnings.json").exists():
        Wn = json.load(open(d/"warnings.json"))["entries"]
        w = [{"entry": k, "warning": e["warning"], "unit": e["unit"],
              "cites_endorsed_acts": sorted(a for a in e["acts"] if (a, e["unit"]) in endorsed)} for k, e in enumerate(Wn)]
        if w: c["WRN"] = w
    out[i] = {"title": TITLE[i], "run": meta["run"], "track": meta["track"],
              "n_actions": len(F["actions"]), "n_units": len({u for p in F["participants"] for u in p["units"]}), "candidates": c}
(H/"candidates.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
from collections import Counter
k = Counter(); w = Counter()
for v in out.values():
    for r, x in v["candidates"].items(): k[r] += len(x); w[r] += 1
flag = sum(bool(e["cites_endorsed_acts"]) for v in out.values() for e in v["candidates"].get("WRN", []))
print(len(out), "works; places by rule", dict(k), "; works by rule", dict(w), "; warnings citing endorsed acts", flag)
print("works with a pointer other than WRN:", sum(any(r != "WRN" for r in v["candidates"]) for v in out.values()))
