"""Scratch: derive every stored work from works/codings, with revised files from a folder where
present, and compare with the stored derived.json.
Run: uv run runs/codification/revision_b2/derive_store.py [--revised DIR] """
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R/"code/codification"))
import derive_common as C, derive_portrayal as D
rev = Path(sys.argv[2]) if len(sys.argv) > 2 else None
def src(i, s):
    if rev:
        hits = sorted(rev.glob(f"*/{i}.{s}.json"))
        assert len(hits) < 2, hits
        if hits: return hits[0]
    return R/"works/codings"/i/f"{s}.json"
KEYS = ("overall_portrayal", "science_valence", "what_makes_us", "identity_stance", "count_check", "confidence")
n = bad = moved = 0
for d in sorted((R/"works/codings").iterdir()):
    i = d.name; old = json.load(open(d/"derived.json"))
    try:
        der, rep = D.derive(C.load_json(src(i, "judgements")), i, C.Facts(C.load_json(src(i, "facts"))),
                            C.Conflicts(C.load_json(src(i, "conflicts"))))
    except Exception as e:
        print(i, "FAILED", type(e).__name__, e); bad += 1; continue
    n += 1; errs = rep.as_dict()["errors"]
    if errs: bad += 1; print(i, len(errs), "errors:", *[e.splitlines()[0] for e in errs[:6]], sep="\n   ")
    diff = [k for k in sorted(set(old) | set(der)) if old.get(k) != der.get(k)]
    if diff: moved += 1; print(i, "differs in", diff, {k: (old.get(k), der.get(k)) for k in KEYS if old.get(k) != der.get(k)})
print(n, "derived;", bad, "with errors;", moved, "differ from the store")
