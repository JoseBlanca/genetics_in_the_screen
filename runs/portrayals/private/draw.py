"""Draws the sample of R002. Launches nothing. Never reads a portrayal: field_works.csv and within_pairs.csv are cut to the columns in SAFE at reading.
Writes private/sample.csv. Run once: uv run runs/portrayals/private/draw.py"""
import csv, json, random, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; SEED = 20261230
FIELDS = {"nature_study": "nature_study", "medical": "medical", "medical_research": "medical_research", "psychiatric": "psychiatric", "genetics": "genetic"}
PER_FIELD, PAIRS, REPEATED, PILOT = 16, 20, 8, {"nature_study": 2, "medical": 2, "medical_research": 1, "psychiatric": 1, "genetics": 2}
SAFE = ("field","imdb_id","title","relevance","weight","medium","year","genres","drawn")
def table(p, keep):
    with (ROOT/p).open(encoding="utf-8") as h: return [{k: r[k] for k in keep} for r in csv.DictReader(h)]
works = [r for r in table("runs/explore/cross_field/field_works.csv", SAFE) if r["drawn"] == "yes" and r["field"] in FIELDS]
pairs = [r for r in table("runs/explore/cross_field/within_pairs.csv", ("pair","imdb_id","title","run","drawn_for","acts_first","acts_second","acts_shared")) if r["pair"] == "medical / genetic"]
trial = {}
for r in "abgjo":
    for w in json.loads((ROOT/f"runs/shared/run_{r}/works.json").read_text(encoding="utf-8"))["works"]: trial.setdefault(w["imdb_id"], []).append(f"shared run_{r}")
V1RUN = {r["imdb_id"]: r["run"] for r in table("results/why_they_fear_us/v1/inputs/codings/works.csv", ("imdb_id","run"))}
def coded(i, f): return V1RUN[i] if f == "genetics" else json.loads((ROOT/f"runs/shared/codings/{i}/meta.json").read_text(encoding="utf-8"))["run"]
def status(i, f):
    run = coded(i, f); t = trial.get(i, []) if f == "genetics" else [x for x in trial.get(i, []) if run.endswith(x.split()[-1])]
    return "coded_in_trial" if "trial" in run or run[-5:] in ("run_a","run_b","run_g","run_j","run_o") else "work_also_used_in_a_trial" if trial.get(i) else "no"
if (HERE/"sample.csv").exists(): sys.exit("already drawn")
rng = random.Random(SEED); used, out = set(), []
def add(r, part, f, extra):
    out.append({"unit": f"{r['imdb_id']}-{FIELDS.get(f, f)}", "imdb_id": r["imdb_id"], "field": f, "title": r["title"], "part": part, **extra})
def pick(pool, n):
    got = rng.sample(sorted(pool, key=lambda r: r["imdb_id"]), n); used.update(r["imdb_id"] for r in got); return got
for f in FIELDS:
    pool = [r for r in works if r["field"] == f and r["imdb_id"] not in used]; got = pick(pool, PER_FIELD)
    twice = {r["imdb_id"] for r in rng.sample(got, REPEATED)}
    for r in got: add(r, "field", f, {"repeat": "yes" if r["imdb_id"] in twice else "no", "relevance": r["relevance"], "weight": r["weight"], "medium": r["medium"], "year": r["year"], "genres": r["genres"],
        "source": f"draw of {f}", "coded_in": coded(r["imdb_id"], f), "trial": status(r["imdb_id"], f), "acts_shared": "not_applicable"})
info = {r["imdb_id"]: r for r in table("runs/explore/cross_field/field_works.csv", SAFE)}
for r in pick([p for p in pairs if p["imdb_id"] not in used and p["imdb_id"] not in trial], PAIRS):
    i = r["imdb_id"]; facts = json.loads((ROOT/f"runs/shared/codings/{i}/facts.json").read_text(encoding="utf-8"))
    rel = {}  # a series coded in units: the strongest of its units
    for x in sorted(facts["fields"], key=lambda x: ("mention", "relevant", "central").index(x["relevance"])): rel[x["field"]] = x["relevance"]
    for f in ("medical", "genetic"): add(r, "pair", f, {"repeat": "no", "relevance": rel[f], "weight": "not_applicable", "medium": info[i]["medium"], "year": info[i]["year"], "genres": info[i]["genres"],
        "source": "genetics batch 7" if r["run"].endswith("run_l") else r["drawn_for"], "coded_in": r["run"], "trial": "no", "acts_shared": r["acts_shared"]})
for f, n in PILOT.items():
    for r in pick([r for r in works if r["field"] == f and r["imdb_id"] not in used and r["imdb_id"] not in {p["imdb_id"] for p in pairs}], n):
        add(r, "pilot", f, {"repeat": "yes", "relevance": r["relevance"], "weight": r["weight"], "medium": r["medium"], "year": r["year"], "genres": r["genres"], "source": f"draw of {f}",
            "coded_in": coded(r["imdb_id"], f), "trial": status(r["imdb_id"], f), "acts_shared": "not_applicable"})
with (HERE/"sample.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.DictWriter(h, list(out[0]), lineterminator="\n"); w.writeheader(); w.writerows(out)
import collections
main = [r for r in out if r["part"] != "pilot"]
assert len({r["imdb_id"] for r in main}) == 100 and len({r["unit"] for r in out}) == len(out) == 128
print(len(main), "units,", len({r["imdb_id"] for r in main}), "works"); print(collections.Counter((r["part"], r["field"], r["relevance"]) for r in out)); print(collections.Counter((r["part"], r["trial"]) for r in out)); print(collections.Counter((r["source"]) for r in out if r["part"]=="pair"))
