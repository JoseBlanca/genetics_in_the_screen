"""Exploration: the fears over time. Same rules as the kept wheel (code/analysis/fear_wheel.py):
rated storylines, warnings the story rejects left out, the cover-up not a fear. A storyline's year
is its work's year (a series' storylines take the series' first year). Periods chosen so each has
at least about 30 storylines. Share = storylines of the period with the fear / rated storylines of
the period. Plain counts. Run: uv run runs/explore/fears_time/by_period.py"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code/analysis"))
import fear_wheel as F  # noqa: E402

V1 = ROOT / "results/why_they_fear_us/v1"
OUT = Path(__file__).parent
BINS = [0, 1980, 2000, 2010, 2020, 3000]
LABELS = ["before 1980", "1980-99", "2000-09", "2010-19", "2020 on"]

s = pd.read_csv(V1 / "portrayal/storylines.csv", dtype=str, keep_default_na=False)
works = pd.read_csv(V1 / "inputs/codings/works.csv", dtype=str, keep_default_na=False)[["imdb_id", "year"]]
s = s.merge(works, on="imdb_id", validate="many_to_one")
s["period"] = pd.cut(s.year.astype(int), BINS, labels=LABELS, right=False)
rated = s[s.portrayal != "not_rated"]
w, _ = F.select_rated(F.read_warnings(V1 / "inputs/codings/warnings.csv"), s[["imdb_id", "unit", "portrayal"]])
w, _ = F.select_held(w)
w = w[w.warning != F.COVER_UP].assign(fear=lambda t: t.warning.map(F.FEAR_OF))
w = w.merge(rated[["imdb_id", "unit", "period"]], on=["imdb_id", "unit"], validate="many_to_one")
n = rated.groupby("period", observed=False).size()
k = w.drop_duplicates(["imdb_id", "unit", "fear"]).groupby(["fear", "period"], observed=False).size().unstack(fill_value=0)
k = k.reindex([f.key for f in F.FEARS])
share = k / n
rows = []
for fear in F.FEARS:
    for p in LABELS:
        rows.append({"fear": fear.key, "period": p, "n_storylines": int(k.loc[fear.key, p]), "n_period": int(n[p]),
                     "share": round(float(share.loc[fear.key, p]), 3)})
pd.DataFrame(rows).to_csv(OUT / "fears_by_period.csv", index=False)
print("rated storylines per period:", n.to_dict())
tab = (share * 100).round(0).astype(int).astype(str) + "% (" + k.astype(str) + ")"
tab.index = [f.name for f in F.FEARS]
print(tab.to_string())

# per warning too, for the reading
wk = w.drop_duplicates(["imdb_id", "unit", "warning"]).groupby(["warning", "period"], observed=False).size().unstack(fill_value=0)
wk = wk[wk.sum(axis=1) >= 15]
print("\nwarnings with 15+ storylines, % of the period's storylines")
print(((wk / n) * 100).round(0).astype(int).rename(index=F.SHORT).to_string())

# Check: the same with the work as the unit (a work has a fear if any of its storylines has it), so
# that a long series split into many storylines does not weigh like many films.
nw = rated.drop_duplicates("imdb_id").groupby("period", observed=False).size()
kw = w.drop_duplicates(["imdb_id", "fear"]).groupby(["fear", "period"], observed=False).size().unstack(fill_value=0)
kw = kw.reindex([f.key for f in F.FEARS])
tw = ((kw / nw) * 100).round(0).astype(int).astype(str) + "% (" + kw.astype(str) + ")"
tw.index = [f.name for f in F.FEARS]
print("\nCHECK, by work: rated works per period:", nw.to_dict())
print(tw.to_string())
