"""What agree_v2.py left open, asked after seeing its answers (said so in the report). Run: uv run runs/beings/private/read_val2.py"""
from collections import Counter

import pandas as pd
from agree_v2 import HERE, SIGNS, read, recognise

old = pd.read_csv(HERE.parents[1] / "explore/technology_subject_and_fear/beings.csv", keep_default_na=False).query("sample == 'v1'").set_index(["imdb_id", "being"])
st, ev = read("standing"), read("events")
C = ("c1", "c2")
keys = [k for k in st["c1"] if all(x[c][k]["applies"] == "yes" for x in (st, ev) for c in C)]
print(len(keys), "beings")
for s in SIGNS:
    p = [(st["c1"][k][s], st["c2"][k][s]) for k in keys]
    said = [x for q in p for x in q if x != "not_shown"]
    print(f"{s:14} answered {len(said) / len(p) / 2:.0%}; yes of those {said.count('yes') / len(said):.0%}; yes against no {sum(set(q) == {'yes', 'no'} for q in p)}, one says not shown {sum(('not_shown' in q) and len(set(q)) == 2 for q in p)}")
for name in ("R1 any sign", "R2 two signs", "R3 majority", "R4 without loss and welfare", "R5 inner life"):
    v = Counter(recognise(st[c][k])[name] for c in C for k in keys)
    print(name, dict(v), f"recognised of known {v['yes'] / (v['yes'] + v['no']):.0%}")
print("sort", old.sort.unique() if "sort" in old else list(old.columns))
rows = []
for k in keys:
    rows.append({"k": k, "name": old.loc[k].get("name"), "sort": old.loc[k].get("sort"), "regard": " / ".join(st[c][k]["by_the_work"] for c in C), "characters": " / ".join(st[c][k]["by_characters"] for c in C),
                 **{f: " / ".join(ev[c][k][f] for c in C) for f in ("escapes", "rebels", "released", "judge_breaking_away", "judge_harm_controller", "judge_use", "danger", "wronged", "out_of_control_as")}, "settled": f"{old.loc[k, 'breaks_free']}"})
t = pd.DataFrame(rows)
with pd.option_context("display.width", 330, "display.max_colwidth", 34, "display.max_rows", 100, "display.max_columns", 30):
    print(t.sort_values("regard").to_string(index=False))
for f in ("judge_breaking_away", "judge_release", "judge_harm_controller", "judge_harm_innocents", "judge_use", "judge_confinement", "wronged", "danger", "out_of_control_as"):
    x = Counter((recognise(st[a][k])["R1 any sign"], ev[b][k][f]) for a in C for b in C for k in keys)
    print(f, {r: {j: n / 4 for (q, j), n in sorted(x.items()) if q == r} for r in ("yes", "no", "unknown")})

print("\n--- kind of being, works missed, outcome as approved or not")
person = {k: old.loc[k, "mind"] for k in keys}
x = Counter((person[k], old.loc[k, "subject"], st[c][k]["by_the_work"]) for c in C for k in keys)
print(pd.Series(x).unstack(fill_value=0) / 2)
FREE, HARM = ("escapes", "rebels"), ("harms_controller",)
done = {"yes"}
rows = []
for w in sorted({k[0] for k in keys}):
    here = [k for k in keys if k[0] == w]
    rows.append({"work": w, "settled": any(old.loc[k, "breaks_free"] or old.loc[k, "harms_maker"] for k in here),
                 "escape, both coders": any(all(ev[c][k]["escapes"] in done for c in C) for k in here), "any, both coders": any(all(any(ev[c][k][f] in done for f in FREE + HARM) for c in C) for k in here)})
w = pd.DataFrame(rows)
print(w.to_string(index=False))
own = [k for k in keys if all(ev[c][k]["escapes"] == "yes" for c in C)]
print("escapes by both:", [(old.loc[k, "name"], bool(old.loc[k, "breaks_free"])) for k in own])
for name in ("R1 any sign", "R2 two signs", "R3 majority", "R4 without loss and welfare", "R5 inner life"):
    for only in ("all", "without the Oblivion mass"):
        x = Counter((recognise(st[a][k])[name], ev[b][k]["judge_breaking_away"] == "approved") for a in C for b in C for k in keys
                    if ev[b][k]["judge_breaking_away"] in {"approved", "condemned", "divided", "no_side"} and (only == "all" or k[1] != "JC"))
        print(name, only, {r: f"{x[r, True] / 4} of {(x[r, True] + x[r, False]) / 4}" for r in ("yes", "no", "unknown")})
