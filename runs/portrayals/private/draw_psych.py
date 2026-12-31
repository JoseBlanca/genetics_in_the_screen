"""Draws the second round, psychiatry. Never reads a portrayal. Writes sample_psych.csv. Run once: uv run runs/portrayals/private/draw_psych.py"""
import csv, json, random, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; SEED, NEW, REPEATED = 20261235, 32, 16
def table(p, keep=None):
    with p.open(encoding="utf-8") as h: return [{k: r[k] for k in keep or r} for r in csv.DictReader(h)]
if (HERE/"sample_psych.csv").exists(): sys.exit("already drawn")
first = table(HERE/"sample.csv"); used = {r["imdb_id"] for r in first}; rng = random.Random(SEED)
pool = sorted((r for r in table(HERE/"baseline/field_works.csv", ("field","imdb_id","title","relevance","weight","medium","year","genres","drawn")) if r["drawn"] == "yes" and r["field"] == "psychiatric" and r["imdb_id"] not in used), key=lambda r: r["imdb_id"])
assert len(pool) == 76; got = rng.sample(pool, NEW); twice = {r["imdb_id"] for r in rng.sample(got, REPEATED)}
rows = [{"unit": f"{r['imdb_id']}-psychiatric", "imdb_id": r["imdb_id"], "field": "psychiatric", "title": r["title"], "part": "psych", "repeat": "yes" if r["imdb_id"] in twice else "no", "relevance": r["relevance"], "weight": r["weight"], "medium": r["medium"], "year": r["year"], "genres": r["genres"],
    "source": "draw of psychiatric", "coded_in": json.loads((ROOT/f"runs/shared/codings/{r['imdb_id']}/meta.json").read_text(encoding="utf-8"))["run"], "trial": "no", "acts_shared": "not_applicable"} for r in got]
assert list(rows[0]) == list(first[0])
with (HERE/"sample_psych.csv").open("w", encoding="utf-8", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), sorted({r["coded_in"] for r in rows}))
