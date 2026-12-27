"""Prints the coders' reasons for the negative genetics storylines (research) with nobody violated and nobody hurt, and
recounts them when harm to the beings that were made counts too. Run after genetics.py."""
import csv, json
from collections import Counter, defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
S = ROOT / "results/why_they_fear_us/v1/inputs/codings"
BODILY = {"body", "life", "mind", "genome"}
read = lambda n: list(csv.DictReader((S / f"{n}.csv").open(encoding="utf-8")))
rows = [r for r in csv.DictReader((Path(__file__).parent / "genetics_storylines.csv").open(encoding="utf-8")) if r["research"] == "yes"]
unit_of = {(a["imdb_id"], a["order"]): a["unit"].split("|") for a in read("actions")}
made, hurt = defaultdict(set), defaultdict(set)
for p in read("patients"):
    for u in unit_of[p["imdb_id"], p["order"]]:
        k = p["imdb_id"], u
        if p["role"] == "product": made[k].add(p["patient"])
        if any(d in BODILY and v == "harm" for d, v in (x.split(":") for x in p["outcomes"].split("|") if ":" in x)): hurt[k].add(p["patient"])
clean = [r for r in rows if r["wrong"] == "not violated" and r["harm"] == "no harm"]
for v in (True, False):
    c = [r for r in clean if bool(made[r["imdb_id"], r["unit"]] & hurt[r["imdb_id"], r["unit"]]) == v]
    print("a made being hurt:" if v else "nobody hurt at all:", len(c), Counter(r["portrayal"] for r in c), "| helping aim:", Counter(r["portrayal"] for r in c if r["good_aim"] == "helping"))
for r in clean:
    if r["portrayal"] != "negative": continue
    j = json.loads((ROOT / "works/codings" / r["imdb_id"] / "judgements.json").read_text(encoding="utf-8"))
    p = j.get("portrayal", [])
    p = p if isinstance(p, list) else [p]
    why = next((x.get("reason", "") for x in p if x.get("unit") == r["unit"]), "no reason recorded")
    k = r["imdb_id"], r["unit"]
    print("-", "MADE" if made[k] & hurt[k] else "    ", r["good_aim"][:4], r["title"], "/", r["unit"][:30], "|", why[:330])
