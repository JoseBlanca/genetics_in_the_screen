"""Exploration: what goes with a negative portrayal of medical research: no consent, harm, or motive?

Reads the works counted in v1's research bar (v1/inputs/medicine.csv) and their settled codings
(runs/shared/codings). `--all` takes every medical work that research drives (runs h, i). Writes works.csv.
Per work, over its medical_research acts that happened (not `stopped`):
  consent   violated: some subject overridden, unaware, deceived or coerced; none_asked: only `no_one` (animals,
            corpses, those who cannot decide); agreed: somebody agreed (or it is the scientist) and nobody
            was violated; no_subject: nobody's consent is coded, or not stated
  subject   harm to body, life, mind or genome of a patient of these acts
  others    the same harm in later acts that these caused, to someone who is no subject
  benefit   benefit to body, life or mind of anyone, in these acts or in what they caused
  aim       of the people who do or order research (derived aims): helping only, both, no helping
Run: uv run runs/explore/research_faults/faults.py [--all]
"""
import csv, json, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MED = ROOT / "runs/shared/codings"
BODILY = {"body", "life", "mind", "genome"}
VIOLATED = {"overridden", "unaware", "deceived", "coerced"}
SELFISH = {"commercial", "malevolent", "military", "personal", "power", "revenge", "ideological"}
P = ("negative", "mixed", "neutral", "positive")


def load(i, n):
    return json.loads((MED / i / f"{n}.json").read_text(encoding="utf-8"))


def ids():
    if "--all" in sys.argv:
        return [d.name for d in sorted(MED.iterdir()) if load(d.name, "meta")["run"][-1] in "hi"]
    with (ROOT / "results/why_they_fear_us/v1/inputs/medicine.csv").open(encoding="utf-8") as f:
        return [r["imdb_id"] for r in csv.DictReader(f) if r["activity"] == "research" and r["portrayal"] in P]


def describe(i):
    facts, derived = load(i, "facts"), load(i, "derived")
    portrayal = {b["field"]: b["portrayal"] for b in derived["by_field"]}.get("medical_research")
    if not portrayal:
        return None
    acts = {a["order"]: a for a in facts["actions"]}
    own = {o for o, a in acts.items() if "medical_research" in a["field"] and a["success"] != "stopped"}
    after, grew = set(own), True
    while grew:
        new = {o for o, a in acts.items() if o not in after and set(a["caused_by"]) & after}
        after |= new
        grew = bool(new)
    consent, subjects, self_exp = set(), set(), False
    subject_harm = benefit = False
    for o in own:
        a = acts[o]
        for p in a["patients"]:
            if p["id"] in a["agents"] and p["role"] == "affected" and a["act"] in {"use", "modify"}:
                self_exp = True
            elif p["consent"] not in {"not_applicable", "not_stated"}:
                consent.add(p["consent"])
            if p["role"] in {"affected", "source", "product"}:
                subjects.add(p["id"])
                subject_harm |= p["role"] != "product" and any(x["valence"] == "harm" and x["domain"] in BODILY for x in p["outcomes"])
    others = False
    for o in after:
        for p in acts[o]["patients"]:
            for x in p["outcomes"]:
                if x["domain"] in BODILY:
                    benefit |= x["valence"] == "benefit"
                    others |= x["valence"] == "harm" and o not in own and p["id"] not in subjects
    aims = {x for p in derived["practitioners"] if p["field"] == "medical_research" for x in p["research_purpose"]}
    good, bad = "benevolent" in aims, bool(aims & SELFISH)
    return {"imdb_id": i, "title": facts["title"], "portrayal": portrayal,
            "consent": "violated" if consent & VIOLATED else "agreed" if "agreed" in consent or self_exp
            else "none_asked" if "no_one" in consent else "no_subject",
            "self_experiment": "yes" if self_exp else "no",
            "subject": "harmed" if subject_harm else "unharmed", "others": "harmed" if others else "unharmed",
            "benefit": "yes" if benefit else "no",
            "aim": "helping only" if good and not bad else "helping and other" if good else "no helping"}


def show(label, rows):
    c = Counter(r["portrayal"] for r in rows)
    if rows:
        print(f"{label:58} n={len(rows):3}  " + "  ".join(f"{p} {c[p]:2} ({100 * c[p] / len(rows):3.0f}%)" for p in P if p != "neutral"))


rows = [r for r in map(describe, ids()) if r]
show("all", rows)
for k in ("consent", "self_experiment", "subject", "others", "benefit", "aim"):
    print("--", k)
    for v in sorted({r[k] for r in rows}):
        show(v, [r for r in rows if r[k] == v])
for r in rows:
    r["harm"] = "harm" if "harmed" in (r["subject"], r["others"]) else "no harm"
    r["wrong"] = "violated" if r["consent"] == "violated" else "not violated"
    r["good_aim"] = "no helping" if r["aim"] == "no helping" else "helping"
for a, b in (("wrong", "harm"), ("wrong", "good_aim"), ("harm", "good_aim"), ("harm", "benefit"), ("wrong", "benefit"), ("good_aim", "benefit")):
    print("--", a, "x", b)
    for v in sorted({(r[a], r[b]) for r in rows}):
        show(" / ".join(v), [r for r in rows if (r[a], r[b]) == v])
print("-- three")
for v in sorted({(r["wrong"], r["harm"], r["good_aim"]) for r in rows}):
    show(" / ".join(v), [r for r in rows if (r["wrong"], r["harm"], r["good_aim"]) == v])
clean = [r for r in rows if r["wrong"] == "not violated" and r["good_aim"] == "helping"]
print("-- nobody violated and a helping aim: by harm"); 
for h in ("harm", "no harm"):
    for r in clean:
        if r["harm"] == h: print("  ", h, r["portrayal"], r["imdb_id"], r["title"], r["consent"], r["subject"][:5], r["others"][:5], "benefit", r["benefit"])
if "--all" not in sys.argv:
    with (Path(__file__).parent / "works.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
