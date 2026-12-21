"""Scratch: per trial work, the places the new facts rules (pending items 5-9) could touch,
from the stored facts only (never the plot readers' marks: step 3 tests a script against them).
Run: uv run runs/codification/revision_b2/candidates.py  -> candidates.json and counts"""
import json
from pathlib import Path
R = Path(__file__).resolve().parents[3]; H = Path(__file__).parent
MADE = {"assisted", "selected", "cloned", "engineered", "assembled"}
L = lambda x: x if isinstance(x, list) else [x]
out = {}
for d in sorted((R/"works/codings").iterdir()):
    if not (d/"facts.json").exists(): continue
    F = json.load(open(d/"facts.json")); P = {p["id"]: p for p in F["participants"]}; A = F["actions"]
    c = {}
    prod = {q["id"] for a in A if a["act"] == "create" for q in a["patients"] if q["role"] == "product"}
    mod = {}
    for a in A:
        if a["act"] == "modify":
            for q in a["patients"]:
                p = P.get(q["id"], {})
                if q["role"] == "affected" and "abstract" not in p and p.get("origin") not in MADE:
                    mod.setdefault(q["id"], []).append(a["order"])
    for i, p in P.items():
        if p.get("variant_origin") == "induced" and p.get("origin") not in MADE: mod.setdefault(i, [])
    if mod: c["altered"] = mod
    germs = [i for i, p in P.items() if "microbe" in L(p.get("kind", [])) and i not in prod]
    bio = [a["order"] for a in A if a["act"] != "create" and "biologic" in L(a["technique"])]
    if germs or bio: c["germ"] = {"microbes_without_create": germs, "biologic_acts": bio}
    beings = {i for i, p in P.items() if p.get("origin") in MADE and p.get("mind") != "non_sentient"} | set(mod)
    harm = [a["order"] for a in A if a["act"] in ("damage", "use", "confine") and a["agency"] == "intentional" and not beings & set(a["agents"])]
    if beings and harm: c["orders"] = {"beings": sorted(beings), "harm_without_them": harm}
    obj = [a["order"] for a in A if (a["act"] == "argue" and a["stance"] == "against") or "warning" in L(a["defies"])]
    if obj: c["objections_or_defied_warnings"] = obj
    kin = [a["order"] for a in A if {"identity", "ancestry"} & set(L(a["trait"]))]
    if kin: c["kinship"] = kin
    out[d.name] = {"title": F["title"], "n_actions": len(A), "candidates": c}
json.dump(out, open(H/"candidates.json", "w"), ensure_ascii=False, indent=1)
for k in ("altered", "germ", "orders", "objections_or_defied_warnings", "kinship"): print(k, sum(k in w["candidates"] for w in out.values()))
print("works", len(out), "with any", sum(bool(w["candidates"]) for w in out.values()), "actions in them", sum(w["n_actions"] for w in out.values() if w["candidates"]))
