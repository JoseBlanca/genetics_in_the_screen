"""Scratch: the adjudicators' cases, and the merge of their decisions with what the coders agree on.
Run: uv run adjudicate.py cases | merge"""
import json, sys
from pathlib import Path
H = Path(__file__).parent; R = H.parents[2]; FIELDS = ("sufferers", "weight", "how", "stance", "emphasis", "framing"); N = 10
TEXT_OF_2 = {"tt0204993-12"}  # the adjudicator took coder 2's chain, so its sentence and evidence too
load = lambda c: {p.name.split(".")[0]: json.load(open(p)) for p in H.glob(f"{c}_b*/*.warnings.json")}
one, two = load("c1"), load("c2"); assert one.keys() == two.keys() and len(one) == 98
def pairs(i):
    """(id, unit, warning, entry1, entry2) in the first coder's order; an unmatched or `other` entry has one side None."""
    a, b = one[i]["entries"], two[i]["entries"]; key = lambda e: (e["unit"], e["warning"]); out = []
    mb = {key(e): e for e in b if e["warning"] != "other"}
    for e in a: out.append((e, mb.pop(key(e), None) if e["warning"] != "other" else None))
    out += [(None, e) for e in b if e["warning"] == "other" or key(e) in mb]
    return out
cases = {}
for i in sorted(one):
    for n, (a, b) in enumerate(pairs(i), 1):
        diff = [f for f in FIELDS if a and b and a[f] != b[f]]
        if not (a and b) or diff: cases.setdefault(i, {})[f"{i}-{n}"] = (a, b, diff)
def split():
    size = lambda i: sum(3 if not (a and b) else len(d) for a, b, d in cases[i].values())
    bins = [[] for _ in range(N)]
    for i in sorted(cases, key=lambda i: -size(i)): min(bins, key=lambda b: sum(map(size, b))).append(i)
    return bins
def show(e): return "\n".join([f"  - sentence: {e['sentence']}"] + ([f"  - general warning: {e['other_warning']}"] if e["warning"] == "other" else []) + [f"  - {', '.join(f'{f}: {e[f]}' for f in FIELDS)}", f"  - acts {e['acts']}, agents {e['agents']}", f"  - evidence: {' / '.join(e['evidence'])}"])
if sys.argv[1] == "cases":
    for k, ids in enumerate(split(), 1):
        d = H/f"adj_{k:02d}"; d.mkdir(exist_ok=True); s = ""; n = 0
        for i in sorted(ids):
            title = json.load(open(R/"works/codings"/i/"facts.json"))["title"]; s += f"\n# {i} {title}\n"
            agreed = [f"{a['unit']}: {a['warning']} ({a['sentence']})" for a, b in pairs(i) if a and b]
            s += "Entries both coders made:\n" + "".join(f"- {x}\n" for x in agreed) if agreed else "No entry made by both coders.\n"
            for c, (a, b, diff) in cases[i].items():
                n += 1; e = a or b; s += f"\n## {c}: unit {e['unit']}, {e['warning']}\n"
                if diff: s += "Differ in: " + "; ".join(f"**{f}**: {a[f]} | {b[f]}" for f in diff) + "\n"
                else: s += f"Entered by coder {1 if a else 2} only.\n"
                s += "".join(f"- coder {x}:\n{show(y)}\n" for x, y in ((1, a), (2, b)) if y)
            for x, w in ((1, one[i]), (2, two[i])):
                if w["doubts"]: s += f"\nDoubts of coder {x}: {json.dumps(w['doubts'], ensure_ascii=False)}\n"
        (d/"cases.md").write_text(s); print(d.name, len(ids), "works", n, "cases", len(s)//4, "tokens")
else:
    dec = {}
    for p in sorted(H.glob("adj_*/decisions.json")): dec.update(json.load(open(p)))
    want = {c for x in cases.values() for c in x}; assert dec.keys() == want, (sorted(want - dec.keys())[:9], sorted(dec.keys() - want)[:9])
    out = H/"settled"; out.mkdir(exist_ok=True)
    for i in sorted(one):
        es = []
        for n, (a, b) in enumerate(pairs(i), 1):
            v = dec.get(f"{i}-{n}", {"keep": "yes"}); assert v["keep"] in ("yes", "no")
            if v["keep"] == "no": continue
            e = dict(b if f"{i}-{n}" in TEXT_OF_2 else a or b)
            if a and b:
                e["acts"] = sorted(set(a["acts"]) | set(b["acts"])); e["agents"] = list(dict.fromkeys(a["agents"] + b["agents"]))
                missing = [f for f in FIELDS if a[f] != b[f] and f not in v.get("set", {})]; assert not missing, (i, n, missing)
            e.update(v.get("set", {}))
            same = next((x for x in es if (x["unit"], x["warning"]) == (e["unit"], e["warning"]) and e["warning"] != "other"), None)
            assert same is None, (i, n, "a second entry of", e["warning"], e["unit"])
            es.append(e)
        none = "not_applicable" if es else next((x["none_reason"] for x in (one[i], two[i]) if x["none_reason"] != "not_applicable"), None)
        none = none or dec[next(iter(cases[i]))].get("none_reason"); assert none, i
        dbt = [x for p in (one[i], two[i]) for x in p["doubts"]] if i in cases else one[i]["doubts"]
        (out/f"{i}.warnings.json").write_text(json.dumps({"imdb_id": i, "coder": "warnings adjudication 2026-12-20", "entries": es, "none_reason": none, "doubts": dbt}, ensure_ascii=False, indent=1) + "\n")
    print(sum(len(json.load(open(p))["entries"]) for p in out.glob("*.json")), "entries settled")
