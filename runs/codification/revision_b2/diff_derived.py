"""Scratch: per work, what moves in derived.json with the revised facts, and which changed acts are judged."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R/"code/codification")); H = Path(__file__).parent
import derive_common as C, derive_portrayal as D
def leaves(x, p=""):
    if isinstance(x, dict): return {k2: v2 for k, v in x.items() for k2, v2 in leaves(v, f"{p}.{k}").items()}
    if isinstance(x, list) and x and isinstance(x[0], dict):
        return {k2: v2 for n, v in enumerate(x) for k2, v2 in leaves(v, f"{p}[{v.get('id') or v.get('participant') or v.get('person') or n}|{v.get('unit','')}]").items()}
    return {p: json.dumps(x, ensure_ascii=False)}
for f in sorted((H/"merged/all").glob("*.facts.json")):
    i = f.name.split(".")[0]; d = R/"works/codings"/i; s = lambda n: f.with_name(f"{i}.{n}.json") if f.with_name(f"{i}.{n}.json").exists() else d/f"{n}.json"
    old = json.load(open(d/"derived.json")); fa = json.load(open(f)); ju = json.load(open(s("judgements")))
    der, rep = D.derive(C.load_json(s("judgements")), i, C.Facts(C.load_json(f)), C.Conflicts(C.load_json(s("conflicts"))))
    a, b = leaves(old), leaves(der); ch = [(k, a.get(k), b.get(k)) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
    errs = rep.as_dict()["errors"]
    if ch or errs: print(f"\n## {i} {fa['title']}", *[f"  ERR {e}" for e in errs], *[f"  {k}: {str(x)[:500]} → {str(y)[:500]}" for k, x, y in ch], sep="\n")
