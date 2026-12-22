"""Exploration: the portrayal of genetics by storyline, and the outcome of the intervention by work,
after the portrayal corrections of the targeted revision of 2026-12-22, plain and weighted.

Storyline (curator, 2026-12-21): a film, an episode or an unsplit series is one storyline; a series
coded in units has one per unit. The outcome is coded once per work, so it stays per work.

Revision: the portrayal values of the works the revisers changed are read from
runs/codification/revision_1222/merged/<id>/judgements.json (not settled yet).

Weights: each storyline takes 1/inclusion_probability of its work in its own draw, normalised so each
draw's weights sum to its number of storylines counted; the pooled share is then the average of the
two draws' weighted shares, each counted by its size. How to combine the draws is not decided: this is
one candidate reading, shown next to the plain counts.

Run: uv run runs/explore/portrayal/storylines.py
"""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
SNAP = ROOT / "results/why_they_fear_us/v1/inputs"
MERGED = ROOT / "runs/codification/revision_1222/merged"
OUT = Path(__file__).parent
ORDER = ["positive", "neutral", "mixed", "negative"]
NA = "not_applicable"

works = pd.read_csv(SNAP / "codings/works.csv", dtype=str, keep_default_na=False)
units = pd.read_csv(SNAP / "codings/units.csv", dtype=str, keep_default_na=False)
works["batch"] = works["run"].map(lambda r: "pilot" if "trial100" in r else "batch 2")

prob = {}
for name, batch in (("trial", "pilot"), ("batch2", "batch 2")):
    for w in json.loads((SNAP / f"draws/{name}.json").read_text())["works"]:
        prob[(batch, w["imdb_id"])] = w["inclusion_probability"]
works["p"] = [prob[(b, i)] for b, i in zip(works["batch"], works["imdb_id"], strict=True)]

# The revisers' portrayal changes, by (work, unit); the whole entry has unit not_applicable.
revised = {}
for d in sorted(MERGED.iterdir()):
    jf = d / "judgements.json"
    if jf.exists():
        for item in json.loads(jf.read_text()).get("portrayal", []):
            revised[(d.name, item.get("unit", NA))] = item["value"]

rated = works[works["track"] == "full"]
rows, moved = [], []
for w in rated.itertuples():
    wu = units[units["imdb_id"] == w.imdb_id]
    if len(wu):
        for u in wu.itertuples():
            rows.append((w.imdb_id, w.title, u.unit, w.batch, w.p, u.overall_portrayal))
    else:
        rows.append((w.imdb_id, w.title, NA, w.batch, w.p, w.overall_portrayal))
story = pd.DataFrame(rows, columns=["imdb_id", "title", "unit", "batch", "p", "before"])
story["portrayal"] = [revised.get((i, u), b) for i, u, b in zip(story.imdb_id, story.unit, story.before, strict=True)]
for r in story[story.portrayal != story.before].itertuples():
    moved.append(f"  {r.title} [{r.unit}]: {r.before} -> {r.portrayal}")
# Whole-work changes in series coded in units do not move a storyline; list them apart.
for w in rated.itertuples():
    new = revised.get((w.imdb_id, NA))
    if new and new != w.overall_portrayal and (units["imdb_id"] == w.imdb_id).any():
        moved.append(f"  {w.title} [whole series, not a storyline]: {w.overall_portrayal} -> {new}")


def shares(df: pd.DataFrame, col: str, order: list[str]) -> pd.DataFrame:
    df = df[df[col].isin(order)].copy()
    df["w"] = 1 / df["p"]
    df["w"] = df["w"] / df.groupby("batch")["w"].transform("sum") * df.groupby("batch")["w"].transform("size")
    out = {}
    for label, sub in (("pilot", df[df.batch == "pilot"]), ("batch 2", df[df.batch == "batch 2"]), ("all", df)):
        n = sub.groupby(col).size().reindex(order, fill_value=0)
        wsum = sub.groupby(col)["w"].sum().reindex(order, fill_value=0)
        out[(label, "n")] = n
        out[(label, "%")] = (n / n.sum() * 100).round(0).astype(int)
        out[(label, "% weighted")] = (wsum / wsum.sum() * 100).round(0).astype(int)
    t = pd.DataFrame(out)
    t.loc["total"] = [t[c].sum() if c[1] == "n" else "" for c in t.columns]
    return t


por = shares(story, "portrayal", ORDER)
outc = shares(rated.assign(intervention_outcome=rated["intervention_outcome"]), "intervention_outcome", ORDER)
story.to_csv(OUT / "storylines_portrayal.csv", index=False)
por.to_csv(OUT / "portrayal_by_storyline.csv")
outc.to_csv(OUT / "outcome_by_work.csv")

print(f"storylines rated: {len(story)} from {len(rated)} works; not rated (tags only): {len(works) - len(rated)} works")
print("moved by the revision:\n" + ("\n".join(moved) or "  none"))
print("\nPortrayal, by storyline\n" + por.to_string())
na = (rated["intervention_outcome"] == NA).sum()
print(f"\nOutcome of the intervention, by work (no intervention: {na})\n" + outc.to_string())
