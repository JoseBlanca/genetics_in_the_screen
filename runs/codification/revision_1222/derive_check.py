"""Scratch: derive every stored work (with revised files from DIR where present) and report the
derivation's errors and the derived values that differ from the stored derived.json.
Run: uv run runs/codification/revision_1222/derive_check.py [--revised DIR] [--json OUT]"""
import argparse, json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R/"code/codification"))
import derive_common as C, derive_portrayal as D
KEYS = ("overall_portrayal", "science_valence", "what_makes_us", "identity_stance", "count_check", "confidence")
ap = argparse.ArgumentParser(); ap.add_argument("--revised", type=Path); ap.add_argument("--json", type=Path)
a = ap.parse_args()
def src(i, s):
    if a.revised:
        hits = sorted(a.revised.glob(f"*/{i}.{s}.json"))
        assert len(hits) < 2, hits
        if hits: return hits[0]
    return R/"works/codings"/i/f"{s}.json"
out = {}; n = 0; skipped = []
for d in sorted((R/"works/codings").iterdir()):
    i = d.name
    if not (d/"judgements.json").exists(): skipped.append(i); continue
    old = json.load(open(d/"derived.json"))
    der, rep = D.derive(C.load_json(src(i, "judgements")), i, C.Facts(C.load_json(src(i, "facts"))),
                        C.Conflicts(C.load_json(src(i, "conflicts"))))
    n += 1
    errs = rep.as_dict()["errors"]
    diff = {k: [old.get(k), der.get(k)] for k in KEYS if old.get(k) != der.get(k)}
    if errs or diff: out[i] = {"errors": errs, "differs": diff}
for i, v in out.items():
    print(i, len(v["errors"]), "errors", v["differs"] or "")
    for e in v["errors"]: print("   ", e.splitlines()[0])
print(n, "derived;", len(skipped), "without judgements (tags only):", " ".join(skipped))
print(sum(bool(v["errors"]) for v in out.values()), "with errors;", sum(bool(v["differs"]) for v in out.values()), "differ")
if a.json: a.json.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
