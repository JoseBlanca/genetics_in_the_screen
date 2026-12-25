"""Counts for the report: by period, type, technique and role, and the overlap between the sources.

Reads candidates.json. Run: uv run scripts/analyse.py
"""
import json
from collections import Counter
from pathlib import Path
O = Path(__file__).resolve().parents[1]
d = json.loads((O / "candidates.json").read_text(encoding="utf-8"))["candidates"]
PER = ["before 1950", "1950-1977", "1978-1989", "1990-1999", "2000-2009", "2010-2019", "2020 on", "series of many years", "no year"]
def period(x):
    if x["year_note"] != "none": return PER[7]
    y = x["year"]
    if y == "unknown": return PER[8]
    return PER[0] if y < 1950 else PER[1] if y < 1978 else PER[2] if y < 1990 else PER[3] if y < 2000 else PER[4] if y < 2010 else PER[5] if y < 2020 else PER[6]
def work(x): return x["series_id"] if x["series_id"] != "not_applicable" else x["imdb_id"]
story = [x for x in d if x["role"] in ("drives the story", "secondary strand")]
def table(name, xs, f, multi=False):
    cols = Counter(); cell = Counter()
    for x in xs:
        for v in (f(x) if multi else [f(x)]): cell[period(x), v] += 1; cols[v] += 1
    print(f"\n{name}\n| Period | " + " | ".join(c for c, _ in cols.most_common()) + " | titles |\n|" + "---|" * (len(cols) + 2))
    for p in PER: print(f"| {p} | " + " | ".join(str(cell[p, c]) for c, _ in cols.most_common()) + f" | {sum(period(x) == p for x in xs)} |")
    print("| all | " + " | ".join(str(n) for _, n in cols.most_common()) + f" | {len(xs)} |")
KINDS = {"movie": "film", "video": "film", "tvMovie": "TV film", "tvSpecial": "TV film", "short": "short", "tvShort": "short", "tvSeries": "series", "tvMiniSeries": "series", "tvEpisode": "episode"}
print(len(d), "titles;", len({work(x) for x in d}), "works when the episodes of a series count once;", len(story), "in the story;", len({work(x) for x in story}), "works;", sum(x["already_ours"] for x in d), "ours;", sum(x["already_ours"] for x in story), "ours in the story;", sum(not x["already_ours"] and x["series_already_ours"] for x in d), "episodes of series of ours")
table("role", d, lambda x: x["role"]); table("type (story)", story, lambda x: KINDS[x["type"]]); table("type (drives)", [x for x in story if x["role"].startswith("drives")], lambda x: KINDS[x["type"]])
table("technique (story)", story, lambda x: x["techniques"], True); table("kind (story)", story, lambda x: x["borderline_kind"]); table("ours (story)", story, lambda x: "ours" if x["already_ours"] else "new")
table("certainty (story)", story, lambda x: x["certainty"])
print("\nfilms (feature, TV film) in which it drives the story, new, high or medium certainty, no borderline flag:", sum(1 for x in story if x["role"].startswith("drives") and KINDS[x["type"]] in ("film", "TV film") and not x["already_ours"] and x["borderline_kind"] == "none"))
W, S = {"Wikipedia pages", "Wikipedia episode lists", "single pages"}, "subtitles"
print("\noverlap (story)\n| Period | titles | wiki/web only | subtitles only | both | ours, in neither |\n|---|---|---|---|---|---|")
for p in PER:
    c = Counter()
    for x in story:
        if period(x) == p: w, s = bool(W & set(x["found_by"])), S in x["found_by"]; c["both" if w and s else "wiki" if w else "subs" if s else "none"] += 1
    print(f"| {p} | {sum(c.values())} | {c['wiki']} | {c['subs']} | {c['both']} | {c['none']} |")
print("\nours as a test: story titles of ours that the outside sources also found")
for p in PER:
    o = [x for x in story if x["already_ours"] and period(x) == p]
    if o: print(p, len(o), "wiki", sum(bool(W & set(x["found_by"])) for x in o), "subs", sum(S in x["found_by"] for x in o), "either", sum(bool((W | {S}) & set(x["found_by"])) for x in o))
print("\ncountries (works in the story)"); c = {}
for x in story: c[work(x)] = x["country"]
print(Counter(v for k in c.values() for v in k).most_common(30))
print("feature films, story:", {p: sum(period(x) == p and KINDS[x["type"]] == "film" for x in story) for p in PER})
print("genres (films and TV films, story)")
for p in PER:
    xs = [x for x in story if period(x) == p and KINDS[x["type"]] in ("film", "TV film")]
    print(p, len(xs), Counter(g for x in xs for g in x["genres"]).most_common(8))
