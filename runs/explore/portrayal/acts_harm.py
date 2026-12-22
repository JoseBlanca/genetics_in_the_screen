"""Exploration: act by act, what share of the genetic acts lead to a harm.

An act leads to a harm when its `order` is in the `acts` of at least one warning entry of its work
(the chain: the making, the release, the harm; warnings sheet, field `acts`). Rescue harms are not
entries (W6b). Genetic act: `genetic == yes` in the fact coding. Reads the snapshot
results/why_they_fear_us/v1/inputs/codings/ (before the targeted revision; it removes 4 warning
entries). Plain counts; long works weigh more by act, so the share is also given per storyline
(each storyline's share, averaged).

Run: uv run runs/explore/portrayal/acts_harm.py
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
C = ROOT / "results/why_they_fear_us/v1/inputs/codings"
OUT = Path(__file__).parent

works = pd.read_csv(C / "works.csv", dtype=str, keep_default_na=False)
acts = pd.read_csv(C / "actions.csv", dtype=str, keep_default_na=False)
warn = pd.read_csv(C / "warnings.csv", dtype=str, keep_default_na=False)
works["batch"] = works["run"].map(lambda r: "pilot" if "trial100" in r else "batch 2")

in_chain = {(w.imdb_id, a) for w in warn.itertuples() for a in w.acts.split("|") if a}
acts["harm"] = [(i, o) in in_chain for i, o in zip(acts.imdb_id, acts.order, strict=True)]
acts = acts.merge(works[["imdb_id", "title", "batch", "track"]], on="imdb_id", validate="many_to_one")
gen = acts[acts.genetic == "yes"].copy()

print(f"actions coded: {len(acts)}; genetic: {len(gen)} in {gen.imdb_id.nunique()} works")
print(f"warning entries: {len(warn)}; entries with no act: {(warn.acts == '').sum()}")
print(f"\nGenetic acts in a harm chain: {gen.harm.sum()} of {len(gen)} ({gen.harm.mean():.0%})")
print(f"All coded acts in a harm chain: {acts.harm.sum()} of {len(acts)} ({acts.harm.mean():.0%})")
for b, sub in gen.groupby("batch"):
    print(f"  {b}: {sub.harm.sum()} of {len(sub)} ({sub.harm.mean():.0%})")

per_story = gen.groupby(["imdb_id", "unit"]).harm.mean()
print(f"\nPer storyline ({len(per_story)} storylines with a genetic act): mean share {per_story.mean():.0%}, "
      f"median {per_story.median():.0%}; storylines where every genetic act leads to a harm: "
      f"{(per_story == 1).sum()}; where none does: {(per_story == 0).sum()}")

by_act = gen.groupby("act").harm.agg(n="size", harm="sum")
by_act["%"] = (by_act.harm / by_act.n * 100).round(0).astype(int)
print("\nBy kind of act\n" + by_act.sort_values("n", ascending=False).to_string())

by_tech = gen.groupby("technique").harm.agg(n="size", harm="sum")
by_tech["%"] = (by_tech.harm / by_tech.n * 100).round(0).astype(int)
print("\nBy technique\n" + by_tech.sort_values("n", ascending=False).to_string())

by_succ = gen.groupby("success").harm.agg(n="size", harm="sum")
by_succ["%"] = (by_succ.harm / by_succ.n * 100).round(0).astype(int)
print("\nBy success\n" + by_succ.sort_values("n", ascending=False).to_string())

gen.to_csv(OUT / "genetic_acts_harm.csv", index=False)
by_act.to_csv(OUT / "acts_harm_by_kind.csv")
