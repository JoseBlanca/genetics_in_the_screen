"""Exploration: genetic acts by the valence of their own outcomes (facts sheet §5.7: per patient,
valence harm, benefit or none, from the patient's side; an outcome is what this act changed).

Each genetic act (`genetic == yes` in actions.csv) falls in one class: harm only; harm and benefit;
benefit only; no harm or benefit (outcomes of valence none, or no outcome). Reads the coding store
works/codings/*/facts.json (the targeted revision does not touch outcomes) and the snapshot's
actions.csv for the genetic flag. Plain counts, by act and by storyline.

Run: uv run runs/explore/portrayal/acts_outcomes.py
"""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
C = ROOT / "results/why_they_fear_us/v1/inputs/codings"
OUT = Path(__file__).parent
CLASSES = ["harm only", "harm and benefit", "benefit only", "no harm or benefit"]

acts = pd.read_csv(C / "actions.csv", dtype=str, keep_default_na=False)
works = pd.read_csv(C / "works.csv", dtype=str, keep_default_na=False)
works["batch"] = works["run"].map(lambda r: "pilot" if "trial100" in r else "batch 2")
gen = acts[acts.genetic == "yes"].merge(works[["imdb_id", "title", "batch"]], on="imdb_id", validate="many_to_one")

valences = {}
for i in gen.imdb_id.unique():
    for a in json.loads((ROOT / "works/codings" / i / "facts.json").read_text())["actions"]:
        vs = {o["valence"] for p in a.get("patients", []) for o in p.get("outcomes", [])}
        valences[(i, str(a["order"]))] = vs


def classify(vs: set[str]) -> str:
    if "harm" in vs:
        return "harm and benefit" if "benefit" in vs else "harm only"
    return "benefit only" if "benefit" in vs else "no harm or benefit"


gen["class"] = [classify(valences[(i, o)]) for i, o in zip(gen.imdb_id, gen.order, strict=True)]


def table(df: pd.DataFrame, by: str) -> pd.DataFrame:
    t = pd.crosstab(df[by], df["class"]).reindex(columns=CLASSES, fill_value=0)
    t["n"] = t.sum(axis=1)
    t["% some harm"] = ((t["harm only"] + t["harm and benefit"]) / t.n * 100).round(0).astype(int)
    t["% benefit only"] = (t["benefit only"] / t.n * 100).round(0).astype(int)
    return t.sort_values("n", ascending=False)


n = len(gen)
counts = gen["class"].value_counts().reindex(CLASSES)
print(f"genetic acts: {n} in {gen.imdb_id.nunique()} works")
for c, k in counts.items():
    print(f"  {c:20s} {k:5d} ({k / n:.0%})")
print(f"  at least one harm    {counts['harm only'] + counts['harm and benefit']:5d} "
      f"({(counts['harm only'] + counts['harm and benefit']) / n:.0%})")

gen["all"] = "all"
print("\nBy batch\n" + table(gen, "batch").to_string())
print("\nBy kind of act\n" + table(gen, "act").to_string())

some_harm = gen["class"].isin(CLASSES[:2])
per_story = gen.assign(h=some_harm, b=gen["class"] == "benefit only").groupby(["imdb_id", "unit"])[["h", "b"]].mean()
print(f"\nPer storyline ({len(per_story)}): mean share with some harm {per_story.h.mean():.0%}, "
      f"benefit only {per_story.b.mean():.0%}; storylines with no genetic act that harms: {(per_story.h == 0).sum()}; "
      f"with at least one benefit-only act: {(per_story.b > 0).sum()}")

gen.drop(columns="all").to_csv(OUT / "genetic_acts_outcomes.csv", index=False)
table(gen, "act").to_csv(OUT / "acts_outcomes_by_kind.csv")
