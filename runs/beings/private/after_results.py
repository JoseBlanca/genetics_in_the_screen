"""The exploratory checks of after_the_results.md. Run: uv run runs/beings/private/after_results.py -> results/main/exploratory.csv and what it prints"""
import json
from collections import Counter

import pandas as pd
from check_v2 import HAPPENED, NS
from main_data import AGENTS, HERE, OUT, endorse, gap, make, read_settled

settled = read_settled()
works = json.loads((HERE / "main_works.json").read_text(encoding="utf-8"))
a, b = make("c1", settled), make("c2", settled)
for t in (a, b):
    t["endorsed"] = t.judge_breaking_away.map(endorse)
    t["side"] = t.judge_breaking_away.map({"approved": 1.0, "condemned": 1.0, "divided": 1.0, "no_side": 0.0})
act = a[a.breaks].copy()
rows = []


def add(name, t, group="R1", outcome="endorsed"):
    rows.append({"check": name} | gap(t, group, outcome))


add("main (P1)", act)
add("1 takes any side", act, outcome="side")
two = b.reindex(act.index)
same = (two.R1 == act.R1) & (two.judge_breaking_away == act.judge_breaking_away)
add("2 both coders agree on both", act[same])
add("2 recognition of the second, judgement of the first", act.assign(R1=two.R1.fillna("unknown")))
add("2 recognition of the first, judgement of the second", act.assign(endorsed=two.endorsed))
add("3 without those recognised from the start", act[act.first_sign != "from_the_start"])
words = {}
for i in works:
    folder = next(f for f in sorted(AGENTS.glob("events-b*-c1")) if (f / f"files/{i}.md").exists())
    words[i] = sum(len((folder / f"files/{i}{x}.md").read_text(encoding="utf-8").split()) for x in ("", ".enrichment") if (folder / f"files/{i}{x}.md").exists())
act["words"] = [words[i] for i in act.index.get_level_values(0)]
print("4 words of the files, median:", act.groupby("R1").words.median().to_dict(), "; by judgement", act.groupby("judge_breaking_away").words.median().to_dict())
half = act.words.median()
add("4 longer files", act[act.words >= half])
add("4 shorter files", act[act.words < half])
g = act[act.R1.isin(["yes", "no"])].groupby(level=0).R1.nunique()
mixed = act[act.index.get_level_values(0).isin(g[g == 2].index)]
add("5 works with both", mixed)
for i, x in mixed.iterrows():
    print("  5", *i, works[i[0]]["title"], "|", settled.loc[i, "name"], "|", x.R1, x.judge_breaking_away)
for k in ("film", "series", "episode"):
    add(f"9 {k}", act[[works[i]["type"] == k for i in act.index.get_level_values(0)]])
print("9 types", Counter(w["type"] for w in works.values()))
add("10 breaks away, all beings", a.assign(broke=a.breaks.astype(float)), outcome="broke")
t = pd.DataFrame(rows)
t.to_csv(OUT / "exploratory.csv", index=False, lineterminator="\n", float_format="%.3f")
print(t.round(3).to_string(index=False))
print("\n6 telling apart: second coder's recognition and judgement")
for name, x in (("recognised, not a person", act[(act.R1 == "yes") & ~act.person]), ("person, not recognised", act[(act.R1 == "no") & act.person])):
    print(name, Counter(two.R1.reindex(x.index)), "| judgement kept", int((two.judge_breaking_away.reindex(x.index) == x.judge_breaking_away).sum()), "of", len(x))
    keep = x[two.R1.reindex(x.index) == x.R1]
    print("  both coders place it here:", len(keep), "beings in", keep.index.get_level_values(0).nunique(), "works", Counter(keep.judge_breaking_away))
    for i, y in x.iterrows():
        print("   ", *i, works[i[0]]["title"], "|", settled.loc[i, "name"], "|", y.judge_breaking_away, "| second:", two.R1.get(i), two.judge_breaking_away.get(i))
rec = act[act.R1 == "yes"]
print("\n7 recognised, by later harm to the innocent\n", pd.crosstab(rec.harm_after_break, rec.judge_breaking_away))
print("\n8 escapes: settled x first x second")
both = a.join(b[["escapes"]], rsuffix="_2")
print(pd.crosstab([both.settled_free, both.escapes], both.escapes_2.fillna("not coded twice")))
for i, x in both[both.settled_free & ~both.escapes.isin(HAPPENED)].iterrows():
    print("  ", *i, works[i[0]]["title"], settled.loc[i, "name"], x.escapes, x.escapes_2)
print("\nP3: danger and endorsed")
d = act[(act.break_dangerous == "yes") & (act.endorsed == 1)]
for i, x in d.iterrows():
    print("  ", *i, works[i[0]]["title"], works[i[0]]["year"], "|", settled.loc[i, "name"], "| harm", x.harm_after_break, x.judge_harm_innocents, "| blamed", x.blamed, "|", x.first_break, "| second:", two.break_dangerous.get(i), two.judge_breaking_away.get(i), two.judge_harm_innocents.get(i), two.blamed.get(i))
assert NS
