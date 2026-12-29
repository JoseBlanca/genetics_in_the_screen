"""P4 of plan_main.md: does the first sign of recognition come before the first breaking away? Two coders ordered two unnamed events. Written on 29 December 2026, before any of their answers existed.
An order counts when both coders give it; the rest is `coders differ`. Beings recognised from the start and beings never recognised are given apart.
Run: uv run runs/beings/private/read_order.py -> results/main/order.csv and what it prints"""
import json
from collections import Counter

import pandas as pd
from agree import kappa
from check_v2 import HAPPENED, NS
from main_data import BREAKS, HERE, OUT, endorse, read, read_settled

pairs = json.loads((HERE / "main_order.json").read_text(encoding="utf-8"))


def read_orders(coder):
    out = {}
    for path in (HERE.parent / "main_order/agents").glob(f"order-b*-{coder}/answers/*.order.json"):
        w = json.loads(path.read_text(encoding="utf-8"))
        for b in w["beings"]:
            sign = pairs[w["imdb_id"]][b["id"]]["sign_is"]
            out[w["imdb_id"], b["id"]] = {"together": "together", NS: NS, f"{sign}_first": "sign first"}.get(b["order"], "breaking away first")
    return out


one, two = read_orders("c1"), read_orders("c2")
assert one.keys() == two.keys() == {(i, b) for i, x in pairs.items() for b in x}
print(len(one), "beings; same and kappa", kappa([(one[k], two[k]) for k in one]))
print(pd.crosstab(pd.Series(one, name="first"), pd.Series(two, name="second")))
s, e, settled = read("standing", "c1"), read("events", "c1"), read_settled()
rows = []
for k in s.index.intersection(e.index):
    if s.applies[k] == e.applies[k] == "yes" and any(e.loc[k, b] in HAPPENED for b in BREAKS):
        sign = s.first_sign[k]
        order = "from the start" if sign == "from_the_start" else "never recognised" if sign == "none" else one[k] if one[k] == two[k] else "coders differ"
        rows.append({"imdb_id": k[0], "being": k[1], "name": settled.loc[k, "name"], "order": order, "first": one.get(k, "not asked"), "second": two.get(k, "not asked"), "judged": e.judge_breaking_away[k],
                     "endorsed": endorse(e.judge_breaking_away[k]), "controller": "controller" in e.breaks_from[k].split("|"), "human": settled.loc[k, "subject"] == "human", "sign": sign, "break": e.first_break[k]})
t = pd.DataFrame(rows)
t.to_csv(OUT / "order.csv", index=False, lineterminator="\n")
for name, x in (("all", t), ("from a controller", t[t.controller]), ("not human", t[~t.human])):
    g = x.groupby("order")
    print(f"\n{name}:", len(x), "beings in", x.imdb_id.nunique(), "works")
    print(pd.DataFrame({"beings": g.size(), "works": g.imdb_id.nunique(), "judged": g.endorsed.count(), "endorsed": g.endorsed.sum()}).to_string())
    print(pd.crosstab(x.order, x.judged).to_string())
print("\nboth coders of the order, whatever the other says:", {c: dict(Counter(v.values())) for c, v in (("first", one), ("second", two))})
