"""Point 18 of after_the_results.md. Run: uv run runs/beings/private/two_sheets.py -> results/main/two_sheets.csv"""
import pandas as pd
from main_data import OUT, endorse, gap, make, read_settled
from read_v4 import read

a = make("c1", read_settled())
t = a[a.breaks].join(read("timing", "timing", "c1")[["which", "view_at_the_time", "view_by_the_end", "danger_before", "danger_at", "harm_innocents", "harm_responsible"]])
print("no act for the timing coder:", (t.which == "none").groupby(t.R1).sum().to_dict())
t = t[t.which != "none"]
print(pd.crosstab([t.R1, t.judge_breaking_away], t.view_by_the_end).to_string())
POSITIONS = {"approved", "condemned", "divided"}
rows = []
for name, k in (("main sheet", "judge_breaking_away"), ("timing sheet", "view_by_the_end")):
    t["found"] = t[k].isin(POSITIONS).astype(float)
    t["endorsed_all"] = (t[k] == "approved").astype(float)
    t["endorsed"] = t[k].map(endorse)
    t["for_it"] = [float(v == "approved") if v in POSITIONS else None for v in t[k]]
    rows += [{"sheet": name, "what": w} | gap(t, "R1", c) for w, c in (("position found, of all", "found"), ("endorsed, of all", "endorsed_all"), ("endorsed, of those with a position", "for_it"), ("endorsed, of those judged (P1)", "endorsed"))]
r = pd.DataFrame(rows)
r.to_csv(OUT / "two_sheets.csv", index=False, lineterminator="\n", float_format="%.3f")
print(r.round(2).to_string(index=False))
rec = t[t.R1 != "unknown"]
for f in ("danger_before", "danger_at", "harm_innocents", "harm_responsible"):
    print(f, pd.crosstab(rec.R1, rec[f]).to_dict("index"))
