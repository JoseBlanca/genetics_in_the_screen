"""Exploration: the portrayal and the outcome of the intervention, pilot against batch 2, plain counts.
Reads the snapshot results/why_they_fear_us/v1/inputs/codings/works.csv; series take their whole-entry
value (works.csv), as in the pies. Run: uv run runs/explore/portrayal/by_batch.py"""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[3]
works = pd.read_csv(ROOT/"results/why_they_fear_us/v1/inputs/codings/works.csv", dtype=str, keep_default_na=False)
works["batch"] = works["run"].map(lambda r: "pilot" if "trial100" in r else "batch 2")
rated = works[works["track"] == "full"]
print("not rated (tags only):", works[works["track"] != "full"].groupby("batch").size().to_dict())
for col, order in (("overall_portrayal", ["positive", "neutral", "mixed", "negative"]),
                   ("intervention_outcome", ["positive", "neutral", "mixed", "negative", "not_applicable"])):
    t = pd.crosstab(rated[col], rated["batch"]).reindex(order).fillna(0).astype(int)[["pilot", "batch 2"]]
    share = (t / t.loc[[v for v in order if v != "not_applicable"]].sum() * 100).round(0).astype(int)
    out = t.astype(str) + " (" + share.astype(str) + "%)"
    print(f"\n{col}\n{out.to_string()}")
    t.to_csv(Path(__file__).parent/f"{col}_by_batch.csv")
