"""Check one coder's files against their sheet. Run: uv run runs/portrayals/check.py <folder of the coder>"""
import json, re, sys
from pathlib import Path
VALUES = {"positive","negative","mixed","neutral","cannot_tell"}; RANK = {"negative": 0, "mixed": 1, "neutral": 1, "positive": 2}
KEYS = {"harm": {"none","unblamed","blamed","both"}, "benefit": {"none","own","only_repairs"}, "against_will": {"no","presented_as_right","counts_against"}}
def problems(x, u, full):
    want = {"unit","value","reason","doubts"} | ({"without_unblamed_harm", *KEYS} if full else set())
    if set(x) != want: return [f"keys must be exactly {sorted(want)}"]
    bad = []
    if x["unit"] != u or not isinstance(x["doubts"], list) or not str(x["reason"]).strip(): bad.append("unit, reason or doubts")
    if x["value"] not in VALUES: bad.append(f"value {x['value']!r}"); return bad
    if full:
        bad += [f"{k} {x[k]!r}" for k, v in KEYS.items() if x[k] not in v]; v, w = x["value"], x["without_unblamed_harm"]
        if w not in VALUES or (v == "cannot_tell") != (w == "cannot_tell"): bad.append(f"without_unblamed_harm {w!r} with value {v!r}")
        elif v in RANK and RANK[w] < RANK[v]: bad.append("without_unblamed_harm is worse than the value")
        if v != w and x["harm"] in ("none", "blamed"): bad.append("the two values differ but no unblamed harm is recorded")
    return bad
if __name__ == "__main__":
    d = Path(sys.argv[1]); bad = []; units = re.findall(r"^- `(tt\d+-\w+)`", (d/"units.md").read_text(encoding="utf-8"), re.M); full = d.name.startswith("a-")
    for u in units:
        if not (f := d/f"{u}.json").exists(): bad.append(f"{u}: missing"); continue
        try: bad += [f"{u}: {b}" for b in problems(json.loads(f.read_text(encoding="utf-8")), u, full)]
        except (TypeError, json.JSONDecodeError) as e: bad.append(f"{u}: not in the sheet's format ({type(e).__name__}: {e})")
    print("\n".join(bad) or f"ok, {len(units)} units"); sys.exit(bool(bad) or not units)
