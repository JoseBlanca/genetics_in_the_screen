"""Agreement of the two blind readings of round 2. Run from the project root."""
import json
from collections import Counter, defaultdict
from pathlib import Path
H = Path("runs/plots/hand_check/round2")
def load(p): return {(s["imdb_id"], s["story"]): s for n in "123" for s in json.loads((H / f"{p}{n}/marks.json").read_text())}
A, B = load("r"), load("s"); assert A.keys() == B.keys(), A.keys() ^ B.keys()
tab = defaultdict(Counter); dis = []
for k in A:
    assert A[k]["moves"].keys() == B[k]["moves"].keys()
    for m, v in A[k]["moves"].items():
        w = B[k]["moves"][m]; tab[m][v["mark"], w["mark"]] += 1
        if v["mark"] != w["mark"]: dis.append((m, A[k]["title"][:28], v["mark"], w["mark"]))
tot = sum(tab.values(), Counter()); N = sum(tot.values())
def kappa(c, yes):
    n = sum(c.values()); po = sum(x for (a, b), x in c.items() if yes(a) == yes(b)) / n
    pa = sum(x for (a, b), x in c.items() if yes(a)) / n; pb = sum(x for (a, b), x in c.items() if yes(b)) / n
    pe = pa * pb + (1 - pa) * (1 - pb); return po, (po - pe) / (1 - pe) if pe < 1 else None
print(dict(tot), "same mark", sum(x for (a, b), x in tot.items() if a == b) / N)
print("yes vs not yes", kappa(tot, lambda m: m == "yes")); print("yes/unsure vs no", kappa(tot, lambda m: m != "no"))
for m, c in tab.items(): print(f"{m:20} yy {c['yes','yes']:2} nn {c['no','no']:2} yes/no {c['yes','no']+c['no','yes']} with unsure {sum(x for (a,b),x in c.items() if a!=b and 'unsure' in (a,b))}")
print(*dis, sep="\n")
