"""Two codings of the plot fields compared. Run: uv run runs/plots/sequences/fields_agreement.py f1 g1"""
import json, random, statistics as st, sys
from check_fields import ROOT, in_order
from common import HERE
from from_facts import find_central, in_order as acts_in_order, make_roles
A, B = ({f.stem: json.loads(f.read_text(encoding="utf-8"))["entries"] for f in sorted((HERE / d).glob("tt*.json"))} for d in sys.argv[1:3])
rng = random.Random(1); cen = n = 0; J = []; C = []; guess = 0; miss = [0, 0]
for i in A:
    F = json.loads((ROOT / i / "facts.json").read_text(encoding="utf-8")); name = {p["id"]: p["name"] for p in F["participants"]}; acts = {a["order"]: a for a in F["actions"]}
    a, b = A[i][0], B[i][0]; n += 1; cen += a["central"] == b["central"]; x, y = set(a["turning_points"]), set(b["turning_points"])
    J.append(2 * len(x & y) / (len(x) + len(y))); C.append(st.mean(2 * len(x & set(rng.sample(sorted(acts), min(len(y), len(acts))))) / (len(x) + len(y)) for _ in range(200)))
    P, R = make_roles(F, acts_in_order(F)); g = find_central(P, R, acts_in_order(F)); guess += g == a["central"]
    miss[0] += len(a["missing_turns"]); miss[1] += len(b["missing_turns"])
    print(f"\n{F['title']} | {name.get(a['central'], 'none')} / {name.get(b['central'], 'none')} | script guesses {name.get(g)} | actions {len(acts)}\n   both {[(k, acts[k]['act']) for k in in_order(F['actions']) if k in x & y]}  only first {[(k, acts[k]['act']) for k in sorted(x - y)]}  only second {[(k, acts[k]['act']) for k in sorted(y - x)]}")
    for w, e in (("first", a), ("second", b)):
        for m in e["missing_turns"]: print(f"   missing ({w}): {m}")
print(f"\n{n} works; same central {cen}; script's guess is the first coder's {guess}; turning points shared {st.mean(J):.0%} (by chance {st.mean(C):.0%}); missing turns {miss}")
