"""Exploration: the whole database over time, and its thematic tags over time.

Population: the entries in scope as in the draws (not documentaries; genetics as plot theme, or the
eugenics or nature-nurture group), whether or not coded. Unit: the work, a series' episodes grouped
with it (one work per series, as in the draws), dated by its earliest year, with the union of the
tags of its entries. Tags: entries' `themes.values` (AI-assigned, about a third double-coded and
agreed or adjudicated, none reviewed by the curator). Run: uv run runs/explore/tags_time/population.py"""
import json
from collections import Counter, defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).parent


def in_scope(e: dict) -> bool:
    s = e.get("scope") if isinstance(e.get("scope"), dict) else {}
    g = set(s.get("groups") or [])
    return e.get("documentary") == "no" and (("genetics" in g and s.get("prominence") == "plot_theme")
                                             or "eugenics" in g or "nature_nurture" in g)


entries = [json.loads(p.read_text()) for p in sorted((ROOT / "works/entries").glob("*.json"))]
rows = []
for e in entries:
    if not in_scope(e) or not isinstance(e.get("year"), int):
        continue
    ep = e.get("episode") if isinstance(e.get("episode"), dict) else {}
    series = ep.get("series_imdb_id") if e["type"] == "episode" else None
    th = e.get("themes") if isinstance(e.get("themes"), dict) else {}
    rows.append({"imdb_id": e["imdb_id"], "type": e["type"], "year": e["year"], "work": series or e["imdb_id"],
                 "tags": tuple(th.get("values", []))})
ent = pd.DataFrame(rows)
works = ent.groupby("work").agg(year=("year", "min"), kind=("type", lambda t: "film" if set(t) == {"film"} else "TV"),
                                tags=("tags", lambda ts: tuple(sorted({x for t in ts for x in t}))),
                                n_entries=("imdb_id", "size")).reset_index()
print(f"entries in scope: {len(ent)} ({Counter(ent.type)}); works (series grouped): {len(works)}")

# counts over time, by decade, from before 1950
def decade(y: int) -> str:
    return "before 1950" if y < 1950 else f"{y // 10 * 10}s"
order = ["before 1950", "1950s", "1960s", "1970s", "1980s", "1990s", "2000s", "2010s", "2020s"]
works["decade"] = works.year.map(decade)
ent["decade"] = ent.year.map(decade)
counts = pd.DataFrame({
    "works_film": works[works.kind == "film"].groupby("decade").size(),
    "works_tv": works[works.kind == "TV"].groupby("decade").size(),
    "entries_all": ent.groupby("decade").size(),
}).reindex(order).fillna(0).astype(int)
counts["works_all"] = counts.works_film + counts.works_tv
counts.to_csv(OUT / "works_by_decade.csv")
print(counts.to_string())

# tags over time: share of the period's works; early decades merged where too small
PERIODS = [("before 1960", 0, 1960), ("1960s", 1960, 1970), ("1970s", 1970, 1980), ("1980s", 1980, 1990),
           ("1990s", 1990, 2000), ("2000s", 2000, 2010), ("2010s", 2010, 2020), ("2020s", 2020, 3000)]
def period(y: int) -> str:
    return next(p for p, a, b in PERIODS if a <= y < b)
works["period"] = works.year.map(period)
n = works.groupby("period").size().reindex([p for p, _, _ in PERIODS])
# combined theme (the curator, 2026-12-22): eugenics or nature versus nurture
COMBINED = "eugenics_or_nature_nurture"
works["tags"] = works.tags.map(lambda t: t + ((COMBINED,) if {"eugenics", "nature_nurture"} & set(t) else ()))
long = works.explode("tags").dropna(subset=["tags"])
k = long.groupby(["tags", "period"]).size().unstack(fill_value=0).reindex(columns=n.index, fill_value=0)
share = k / n
tab = k.assign(total=k.sum(axis=1)).sort_values("total", ascending=False)
pd.concat({"n": k, "share": share.round(3)}, axis=1).to_csv(OUT / "tags_by_period.csv")
print("\nworks per period:", n.to_dict())
print(((share.loc[tab.index] * 100).round(0).astype(int)).assign(total=tab.total).to_string())
