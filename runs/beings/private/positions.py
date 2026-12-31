"""Points 14 and 15 of after_the_results.md. Run: uv run runs/beings/private/positions.py -> results/main/positions.csv, harm_table.csv and what it prints"""
import json

import pandas as pd
from check_v2 import HAPPENED, SIGNS
from main_data import HERE, OUT, endorse, gap, make, read_settled

s = read_settled()
a = make("c1", s)
two = make("c2", s)
POSITION = {"approved": 1.0, "condemned": 1.0, "divided": 1.0, "no_side": 0.0}
for t in (a, two):
    t["ever"] = s.loc[t.index, "mind_ever_person"].astype(str) == "True"
    t["endorsed"] = t.judge_breaking_away.map(endorse)
    t["position"] = t.judge_breaking_away.map(POSITION)
    t["for_it"] = t.judge_breaking_away.map({"approved": 1.0, "condemned": 0.0, "divided": 0.0})
    t["against_it"] = t.judge_breaking_away.map({"approved": 0.0, "condemned": 1.0, "divided": 0.0})
act = a[a.breaks].copy()
rows = []


def add(name, t, outcome="position", group="R1"):
    rows.append({"what": name} | gap(t, group, outcome))


nw = lambda t: t.index.get_level_values(0).nunique()  # noqa: E731
print("complete distribution, beings (works)")
print(act.groupby(["R1", "judge_breaking_away"]).apply(lambda t: f"{len(t)} ({nw(t)})").unstack(fill_value="0").to_string())
add("A position against no side", act)
add("B endorsed, of those with a position", act, "for_it")
add("B condemned, of those with a position", act, "against_it")
add("C endorsed, of all judged (P1)", act, "endorsed")
add("A second coders", two[two.breaks])
unsure = act.cannot_tell.str.contains("judge_breaking_away")
print("\ncannot_tell among no_side / not_shown, by recognition:", pd.crosstab(act.R1, [act.judge_breaking_away.isin(["no_side"]), unsure]).to_dict())
harm = act.harm_after_break.isin(HAPPENED)
add("A without those marked cannot tell", act[~unsure])
add("A only beings ever persons", act[act.ever])
add("A only never persons", act[~act.ever])
add("A only if no harm to innocents after", act[act.harm_after_break == "no"])
add("A only if harm to innocents after", act[harm])
add("A persons that harm innocents after", act[act.ever & harm])
for v in ("much", "some"):
    add(f"A told: {v}", act[act.told == v])
print("told by recognition", pd.crosstab(act.R1, act.told).to_dict("index"))
for sign in SIGNS:
    add(f"A sign: {sign}", act, group=sign)
for k in ("judge_making", "judge_use", "judge_harm_innocents", "judge_confinement"):
    a[f"on_{k}"] = a[k].map(POSITION)
    act[f"on_{k}"] = act[k].map(POSITION)
    add(f"position on another matter, beings that break away: {k}", act, f"on_{k}")
    add(f"position on another matter, all beings: {k}", a, f"on_{k}")
t = pd.DataFrame(rows)
t.to_csv(OUT / "positions.csv", index=False, lineterminator="\n", float_format="%.3f")
with pd.option_context("display.width", 250, "display.max_colwidth", 80):
    print(t.drop(columns=["sum_yes", "sum_no"]).round(2).to_string(index=False))
    print(t[["what", "sum_yes", "sum_no"]].head(4).to_string())
order = ["approved", "condemned", "divided", "no_side", "not_shown"]
h = act.assign(harm=act.harm_after_break.map({"yes": "harm (done or attempted)", "attempted": "harm (done or attempted)", "no": "no harm"}).fillna("not shown"))
cells = h.groupby(["R1", "harm", "judge_breaking_away"]).apply(lambda t: pd.Series({"beings": len(t), "works": nw(t)})).reset_index()
cells.to_csv(OUT / "harm_table.csv", index=False, lineterminator="\n")
print(cells.assign(x=cells.beings.astype(str) + " (" + cells.works.astype(str) + ")").pivot(index=["R1", "harm"], columns="judge_breaking_away", values="x").reindex(columns=order).fillna("0").to_string())
print("\nharm to innocents after x harm to a controller, recognised, endorsed/judged")
for r in ("yes", "no"):
    for x, m in (("harm", harm), ("no harm", act.harm_after_break == "no")):
        for y, n in (("controller harmed", act.harms_controller.isin(HAPPENED)), ("controller not harmed", act.harms_controller == "no")):
            q = act[(act.R1 == r) & m & n]
            print(r, x, y, len(q), nw(q), "endorsed", int(q.endorsed.sum()), "of", int(q.endorsed.notna().sum()))
print("\nP2 with 'ever a person'")
for name, m in (("ever persons", act.ever), ("never persons", ~act.ever)):
    print(name, {k: round(float(v), 3) for k, v in gap(act[m], "R1", "endorsed").items()})
q = act[(act.R1 == "yes") & ~act.ever]
print("recognised, never person:", len(q), nw(q), q.judge_breaking_away.value_counts().to_dict())
json.dumps({})
assert HERE
