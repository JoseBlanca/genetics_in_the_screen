"""Points 11 and 13 of after_the_results.md. Run: uv run runs/beings/private/after_results2.py"""
import pandas as pd
from check_v2 import HAPPENED
from main_data import endorse, gap, make, read_settled

s = read_settled()
a = make("c1", s)
a["endorsed"] = a.judge_breaking_away.map(endorse)
act = a[a.breaks]
print(pd.crosstab([act.R1, act.harm_after_break], act.judge_breaking_away))
for name, t in (("no later harm", act[act.harm_after_break == "no"]), ("later harm", act[act.harm_after_break.isin(HAPPENED)])):
    print(name, {k: round(v, 3) for k, v in gap(t, "R1", "endorsed").items()})
nw = lambda t: t.index.get_level_values(0).nunique()  # noqa: E731
def dist(name, t, k):
    t = t[~t[k].isin(["not_applicable"])]
    j = t[t[k] != "not_shown"]
    print(f"{name}: {len(t)} beings, {nw(t)} works; judged {len(j)} in {nw(j)};", {v: f"{n} ({n / len(j):.0%})" for v, n in j[k].value_counts().items()})
esc = a[a.escapes == "yes"]
dist("own escape, all", esc, "judge_breaking_away")
dist("own escape, persons", esc[esc.person], "judge_breaking_away")
dist("breaks away, persons", act[act.person], "judge_breaking_away")
dist("harm to the controller, persons", a[a.harms_controller.isin(HAPPENED) & a.person], "judge_harm_controller")
dist("release, persons", a[(a.released == "yes") & a.person], "judge_release")
dist("use", a, "judge_use")
c = a[a.judge_use == "condemned"]
print("use condemned", len(c), nw(c))
for name, t in (("+ own escape endorsed", c[(c.escapes == "yes") & (c.endorsed == 1)]), ("+ any breaking away endorsed", c[c.breaks & (c.endorsed == 1)]), ("+ release endorsed", c[c.judge_release == "approved"]), ("+ either", c[(c.breaks & (c.endorsed == 1)) | (c.judge_release == "approved")]),
                ("escape endorsed, harm to innocent condemned", a[(a.escapes == "yes") & (a.endorsed == 1) & (a.judge_harm_innocents == "condemned")])):
    print(name, len(t), nw(t))
used = a[a.used == "yes"]
print("beings", len(a), "used", len(used), "danger", (a.danger == "yes").sum(), "both", ((a.used == "yes") & (a.danger == "yes")).sum())
