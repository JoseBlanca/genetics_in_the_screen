"""People who do the work, by whether helping others is among their coded aims; one vote per storyline.
Also recounts the headline portrayals without compare.py's grouping. Run: uv run <this file>"""
import csv, json, re
from collections import Counter, defaultdict
from compare import FIELD, FRAMINGS, MED, NAME, ROOT, table, trained

lists = json.loads((ROOT / "runs/medical/research/lists.json").read_text(encoding="utf-8"))
fix = {"tt0884193": "tt0479697", "tt0508899": "tt0096783"}
cells = defaultdict(list)
aims = Counter()
who = {(p["imdb_id"], p["id"]): p for p in table("participants")}
rated = {w["imdb_id"] for w in table("works") if w["overall_portrayal"] != "not_rated"}
def add(g, key, p, purposes, exp, coll):
    if trained(exp) and coll == "single" and p["role"] != "sponsor" and p["framing"] in FRAMINGS:
        aims.update((g, a) for a in purposes)
        cells[g, "helping" if "benevolent" in purposes else "no helping aim"].append((key, p["framing"]))
for p in table("practitioners"):
    if p["imdb_id"] in rated:
        w = who[p["imdb_id"], p["participant"]]
        add("genetics", (p["imdb_id"], p["unit"]), p, p["research_purpose"].split("|"), re.split(r"\s*[|,]\s*", w["expertise"]), w["collectivity"])
for k, field in FIELD.items():
    c = Counter()
    for i in {fix.get(w["imdb_id"], w["imdb_id"]) for w in lists[k]}:
        if not (MED / i).exists():
            continue
        d = json.loads((MED / i / "derived.json").read_text(encoding="utf-8"))
        f = {p["id"]: p for p in json.loads((MED / i / "facts.json").read_text(encoding="utf-8"))["participants"]}
        c.update(b["portrayal"] for b in d["by_field"] if b["field"] == field)
        for p in d["practitioners"]:
            if p["field"] == field:
                add(NAME[k], i, p, p["research_purpose"], f[p["participant"]]["expertise"], f[p["participant"]]["collectivity"])
    print("recount", NAME[k], sum(c.values()), dict(c))
with (ROOT / "results/why_they_fear_us/v1/portrayal/storylines.csv").open(encoding="utf-8") as f:
    print("v1 genetics", Counter(r["portrayal"] for r in csv.DictReader(f)))
for cell, people in sorted(cells.items()):
    by = defaultdict(list)
    for key, x in people:
        by[key].append(x)
    print(cell, "storylines", len(by), "people", len(people), {v: f"{100 * sum(xs.count(v) / len(xs) for xs in by.values()) / len(by):.0f}%" for v in FRAMINGS})
print(sorted(aims.items()))
