"""Shared readers of this exploration. Reads v1's inputs, the settled codings and the activity recoding; changes none of them."""
import collections, csv, glob, json, os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; HERE = Path(__file__).resolve().parent
V1 = ROOT / "results/why_they_fear_us/v1/inputs"
SHARED = ROOT / "runs/shared/codings"
VALUES = ("negative", "mixed", "neutral", "positive")
UNIT = "not_applicable"

def rows(p):
    with (ROOT / p).open(encoding="utf-8") as h: return list(csv.DictReader(h))
def load(p): return json.loads((ROOT / p).read_text(encoding="utf-8"))
def write(name, header, data):
    with (HERE / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n"); w.writerow(header); w.writerows(data)

WORKS = {r["imdb_id"]: r for r in rows(V1 / "codings/works.csv")}
RATED = sorted(i for i, r in WORKS.items() if r["overall_portrayal"] != "not_rated")
SETTLED = {r["imdb_id"]: r for r in rows("runs/activity/main/settled.csv")}
GENETIC = collections.defaultdict(set)  # orders of the genetic acts of each work
for r in rows(V1 / "codings/actions.csv"):
    if r["genetic"] == "yes": GENETIC[r["imdb_id"]].add(int(r["order"]))
cells = collections.defaultdict(set)
for r in rows(V1 / "harm_cells.csv"):
    if r["counted"] == "yes" and r["cell"].startswith("genetic"): cells[r["imdb_id"]].add(r["cell"])
def v1_group(i):
    c = cells.get(i, set())
    return "both" if len(c) == 2 else "research_only" if "genetic_research" in c else "application_only" if c else "neither"
def facts(i): return load(f"works/codings/{i}/facts.json")

def activity_answers():
    """Per work of the recoding: the answers that count (the adjudicator's where there was one, else both coders')."""
    co, adj = collections.defaultdict(list), {}
    for p in sorted(glob.glob(str(ROOT / "runs/activity/main/coders/*/tt*.json"))):
        if os.path.basename(p).count(".") > 1: continue
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        if "-adj" in p.split("/")[-2]: adj[d["imdb_id"]] = d
        else: co[d["imdb_id"]].append(d)
    return {i: [adj[i]] if i in adj else co[i] for i in co}
def feature(a):
    """What in a coded act tells research from application."""
    kind = a["act"] if a["act"] in ("discover", "create", "modify", "use") else "other"
    return (a.get("experimental") == "yes", "know" in a["purpose"], "identify" in a["purpose"], kind)
