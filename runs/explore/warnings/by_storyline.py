"""Exploration: what the storylines warn about. For each warning of the list (warnings sheet §4), the
storylines with at least one entry of it: any entry, and an entry that is central and endorsed by the
work (the warning is the story's and the work treats the danger as real). Storylines as in the kept
portrayal analysis (v1/portrayal/storylines.csv, rated ones). Before the targeted revision (it removes
4 of 697 entries). Plain counts. Run: uv run runs/explore/warnings/by_storyline.py"""
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
V1 = ROOT / "results/why_they_fear_us/v1"
OUT = Path(__file__).parent
w = pd.read_csv(V1 / "inputs/codings/warnings.csv", dtype=str, keep_default_na=False)
s = pd.read_csv(V1 / "portrayal/storylines.csv", dtype=str, keep_default_na=False)
s = s[s.portrayal != "not_rated"]
w = w.merge(s, on=["imdb_id", "unit"], how="inner", validate="many_to_one")
n = len(s)
names = {}
for line in (ROOT / "docs/agent_docs/sheets/warnings/warnings.md").read_text().splitlines():
    m = re.match(r"\| ([A-D]\d+) \| (.+?) \|$", line)
    if m:
        names[m[1]] = m[2]
names["other"] = "other (not on the list)"
w["key"] = list(zip(w.imdb_id, w.unit))
strong = w[(w.weight == "central") & (w.stance == "endorsed")]
rows = []
for code, name in names.items():
    rows.append({"code": code, "warning": name,
                 "storylines": w[w.warning == code].key.nunique(),
                 "central_endorsed": strong[strong.warning == code].key.nunique()})
t = pd.DataFrame(rows)
t["%"] = (t.storylines / n * 100).round(0).astype(int)
t["% central_endorsed"] = (t.central_endorsed / n * 100).round(0).astype(int)
t = t.sort_values("storylines", ascending=False)
t.to_csv(OUT / "warnings_by_storyline.csv", index=False)
w["family"] = w.warning.str[0].where(w.warning != "other", "other")
strong = strong.assign(family=strong.warning.str[0].where(strong.warning != "other", "other"))
fam = pd.DataFrame({"storylines": w.groupby("family").key.nunique(),
                    "central_endorsed": strong.groupby("family").key.nunique()})
fam["%"] = (fam.storylines / n * 100).round(0).astype(int)
fam["% ce"] = (fam.central_endorsed / n * 100).round(0).astype(int)
print(f"{n} rated storylines; with at least one warning: {w.key.nunique()}; with a central endorsed one: "
      f"{strong.key.nunique()}; entries: {len(w)}")
print("\nBy family (A what genetics makes harms us; B the powerful use it against people; "
      "C it changes how we see people; D people's reaction)\n" + fam.to_string())
pd.set_option("display.max_colwidth", 70)
pd.set_option("display.width", 200)
print("\n" + t.to_string(index=False))
per = w.groupby("key").warning.nunique()
print(f"\nwarnings per storyline with any: mean {per.mean():.1f}, median {per.median():.0f}, max {per.max()}")
