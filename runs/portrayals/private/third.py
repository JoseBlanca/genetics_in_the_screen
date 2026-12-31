"""Agreement of the two coders of each unit, and the third readers' folders where a value differs. Writes <run>/compare.csv. Run: uv run runs/portrayals/private/third.py pilot|main"""
import csv, json, shutil, sys
from collections import Counter
from build import BASE, batches, render, sample
KEYS = {"a": ("value","without_unblamed_harm","harm","benefit","against_will"), "b": ("value",)}
def kappa(p):
    n = len(p); o = sum(a == b for a, b in p)/n; A = Counter(a for a, _ in p); B = Counter(b for _, b in p); e = sum(A[k]*B[k] for k in A)/n**2
    return (o-e)/(1-e) if e < 1 else 1.0
if __name__ == "__main__":
    run = sys.argv[1]; named = json.loads((BASE/run/"batches.json").read_text(encoding="utf-8")); info = {r["unit"]: r for r in sample}; rows = []; import random
    assert not list((BASE/run/"coders").glob("*-t[0-9][0-9]")), "third readers already made"
    for arm in "ab":
        got, differ = [], []
        for b, units in named.items():
            if not b.startswith(arm): continue
            for u in units:
                x = [json.loads((BASE/run/f"coders/{b}-c{c}/{u}.json").read_text(encoding="utf-8")) for c in "12"]; got.append((u, b, x))
                d = [k for k in KEYS[arm] if x[0][k] != x[1][k]]; rows.append((arm, u, b, *(y.get(k, "not_applicable") for y in x for k in KEYS["a"]), "|".join(d) or "none"))
                if {"value", "without_unblamed_harm"} & set(d): differ.append(u)
        for k in KEYS[arm]: p = [(x[0][k], x[1][k]) for _, _, x in got]; print(f"sheet {arm} {k}: same in {sum(a == b for a, b in p)} of {len(p)} (kappa {kappa(p):.2f})")
        size = {u: sum(f.stat().st_size for f in (BASE/run/"packets"/u).rglob("*") if f.is_file())/1000 for u in differ}; where = {u: b for u, b, _ in got}
        for n, units in enumerate(batches([info[u] for u in sorted(differ)], size, random.Random(20261233)), 1):
            agent = f"{arm}-t{n:02d}"; render(run, agent, f"sheet_{arm}.md", units, "prompt_third.md")
            for r in units:
                for c in "12": shutil.copy(BASE/run/f"coders/{where[r['unit']]}-c{c}/{r['unit']}.json", BASE/run/f"coders/{agent}/{r['unit']}.coder{c}.json")
            print(agent, [r["unit"] for r in units])
    with (BASE/run/"compare.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n"); w.writerow(("sheet","unit","batch",*(f"{k}_{c}" for c in "12" for k in KEYS["a"]),"differ")); w.writerows(rows)
