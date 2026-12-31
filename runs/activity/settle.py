"""The settled answers and the counts. Writes main/settled.csv, main/cross.csv. Run: uv run runs/activity/settle.py
The 320 are the works that v1 finds to show both activities; tt0964586 was coded in the pilot but is not one of them."""
import csv, json
from collections import Counter
from pathlib import Path
RUN = Path(__file__).resolve().parent/"main"; ROOT = RUN.parents[2]; OUTSIDE = {"tt0964586"}
KEYS = ("research", "application"); V = ("negative", "mixed", "neutral", "positive", "not_shown", "cannot_tell")
RANK = {"negative": 0, "mixed": 1, "neutral": 1, "positive": 2}  # mixed and neutral are not ordered between them
FULL = {"same_acts", "all_research_in_both"}
def load(p): return json.loads(p.read_text(encoding="utf-8"))
def table(p):
    with p.open(encoding="utf-8") as h: return list(csv.DictReader(h))
def overlap(x):
    r, a = set(x["research"]["acts"]), set(x["application"]["acts"])
    return "same_acts" if r and r == a else "all_research_in_both" if r and r <= a else "some" if r & a else "none"
works = {r["imdb_id"]: r for r in table(ROOT/"results/why_they_fear_us/v1/inputs/codings/works.csv")}
adj = {p.stem: p for p in RUN.glob("coders/activity-adj*/tt*.json") if ".coder" not in p.name}
rows, waiting = [], []
for r in table(RUN/"compare.csv"):
    i = r["imdb_id"]; same = r["same"] == "yes"
    if not same and i not in adj: waiting.append(i); continue
    c = [load(RUN/f"coders/activity-{r['batch']}-c{n}/{i}.json") for n in "12"]
    x = c[0] if same else load(adj[i]); v = [x[k]["value"] for k in KEYS]
    assert set(v) <= set(V), i
    third = ";".join(k for n, k in enumerate(KEYS) if v[n] not in (r[f"{k}_1"], r[f"{k}_2"]))
    rows.append({"imdb_id": i, "title": works[i]["title"], "year": works[i]["year"], "in_320": "no" if i in OUTSIDE else "yes",
        "research": v[0], "application": v[1], "genetics_as_a_whole": works[i]["overall_portrayal"], "how": "agreed" if same else "adjudicated",
        "value_of_neither_coder": third or "none", "overlap": overlap(x), "overlap_coder1": overlap(c[0]), "overlap_coder2": overlap(c[1])})
with (RUN/"settled.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.DictWriter(h, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
print("settled", len(rows), "waiting", waiting, "| value of neither coder", [r["title"] for r in rows if r["value_of_neither_coder"] != "none"])
def report(name, rs):
    cross = Counter((r["research"], r["application"]) for r in rs); print(f"\n== {name}: {len(rs)} works")
    for k in KEYS: print("  ", k, {v: sum(r[k] == v for r in rs) for v in V})
    both = [r for r in rs if r["research"] in RANK and r["application"] in RANK]; d = [r for r in both if r["research"] != r["application"]]
    diff = [RANK[r["research"]]-RANK[r["application"]] for r in d]
    print("   both judged", len(both), "| differ", len(d), "| research better", sum(x > 0 for x in diff), "application better", sum(x < 0 for x in diff), "mixed against neutral", sum(x == 0 for x in diff), "opposite", sum(abs(x) == 2 for x in diff))
    for k in KEYS: print("   of those,", k, {v: sum(r[k] == v for r in both) for v in RANK})
    print("   research \\ application", *V, sep="\t")
    for a in V: print("  ", a.ljust(20), *(cross[a, b] for b in V), sep="\t")
    return cross
main = [r for r in rows if r["in_320"] == "yes"]; assert waiting or len(main) == 320
cross = report("all of the 320", main)
with (RUN/"cross.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(("research","application","works")); w.writerows((a, b, cross[a, b]) for a in V for b in V)
report("without the works where every research act is also application", [r for r in main if r["overlap"] not in FULL])
report("without them, by any reader's list", [r for r in main if not {r["overlap"], r["overlap_coder1"], r["overlap_coder2"]} & FULL])
print("\noverlap", Counter(r["overlap"] for r in main))
whole = [r for r in main if r["research"] in RANK and r["application"] in RANK]
print("whole-work value equals", {k: sum(r[k] == r["genetics_as_a_whole"] for r in whole) for k in KEYS}, "neither", sum(r["genetics_as_a_whole"] not in (r["research"], r["application"]) for r in whole), "of", len(whole))
old = {r["imdb_id"]: r for r in table(ROOT/"runs/activity_pilot/settled.csv")}; new = {r["imdb_id"]: r for r in rows}
again = [i for i in old if i in new]; moved = [i for i in again if any(old[i][k] != new[i][k] for k in KEYS)]
print(f"\npilot again: {len(again)} works, {len(again)-len(moved)} the same pair")
for i in moved: print("  ", new[i]["title"], old[i]["why"], [old[i][k] for k in KEYS], "->", [new[i][k] for k in KEYS], new[i]["how"])
