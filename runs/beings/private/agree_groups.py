"""Agreement by the way a work came to be coded twice, and weighted to the 416 works (plan_main.md: the works coded twice are not a random sample). Run: uv run runs/beings/private/agree_groups.py -> results/main/agreement_groups.csv"""
import json
from collections import Counter

import pandas as pd
from agree import kappa
from main_data import HERE, OUT, make, read, read_settled

second = json.loads((HERE / "main_second.json").read_text(encoding="utf-8"))
a, b = (make(c, read_settled()) for c in ("c1", "c2"))
k = a.index.intersection(b.index)
a, b = a.loc[k], b.loc[k]
rows = []
for q in ("R1", "by_the_work", "breaks", "escapes", "judge_breaking_away", "break_dangerous", "harm_after_break"):
    p = pd.DataFrame({"x": a[q].astype(str), "y": b[q].astype(str)})
    p["w"] = [1 / second[i]["probability"] for i in k.get_level_values(0)]
    p["g"] = [second[i]["group"] for i in k.get_level_values(0)]
    n = p.w.sum()
    same = p.w[p.x == p.y].sum() / n
    chance = sum(p.w[p.x == v].sum() * p.w[p.y == v].sum() for v in set(p.x)) / n**2
    row = {"question": q, "weighted same": same, "weighted kappa": (same - chance) / (1 - chance)}
    for g, t in p.groupby("g"):
        s, c = kappa(list(zip(t.x, t.y, strict=True)))
        row |= {f"{g} n": len(t), f"{g} same": s, f"{g} kappa": c}
    rows.append(row)
t = pd.DataFrame(rows)
t.to_csv(OUT / "agreement_groups.csv", index=False, lineterminator="\n", float_format="%.3f")
print(t.round(2).T.to_string())
both = a.breaks & b.breaks
print("judgement where both say it breaks away:", int(both.sum()), kappa(list(zip(a.judge_breaking_away[both], b.judge_breaking_away[both], strict=True))))
e, s = read("events", "c1"), read("standing", "c1")
print("all beings", len(e), "applies no", Counter(e.applies), Counter(s.applies))
f = make("c1", read_settled())
f = f[f.breaks]
print("never recognised by a sign / unknown R1", Counter(f.R1), "; breaks_from", Counter(f.breaks_from))
