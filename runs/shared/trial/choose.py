"""Choose the trial works of the shared sheets: 18 medical, 12 assisted reproduction, 20 genetics works again.

    uv run runs/shared/trial/choose.py

Medical: pilot titles of runs/medical/selection where a medical act drives the story (the reviewer's label, else the
local model's), all from before 1990 and the rest at random. Reproduction: the random list after the 260 works
already checked, without surrogacy. Genetics: batches 4 and 5 (never batch 3), coded in full, at most 60 actions
(longer series would take most of the trial): 12 at random, and 4 with assisted reproduction and 4 with a clinician and
three or more acts of care. Writes runs/shared/trial/works.json and runs/medical/trial_works.json.
"""
import csv
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SEED = 20261225
MAX_ACTIONS = 60
P = ROOT / "runs/medical/selection/pilot"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def rows(name):
    with (P / name).open(encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h, delimiter="\t"))


def main():
    rng = random.Random(SEED)
    labels = {}
    for line in (P / "qwen_acts.jsonl").read_text(encoding="utf-8").splitlines():
        a = json.loads(line)
        if a["is_fiction"] and a["readable"] == "yes" and a["file_matches_title"] == "yes":
            labels[a["imdb"]] = set(a["driving_kinds"])
    for r in rows("reviewed.tsv"):
        if r["task"] == "acts" and r["imdb"] in labels:
            labels[r["imdb"]] = set(r["labels"].split("|"))
    med = sorted((r for r in rows("sample_acts.tsv") if "medical" in labels.get(r["imdb"], ())), key=lambda r: r["imdb"])
    old = [r for r in med if int(r["year"]) < 1990]
    new = [r for r in med if int(r["year"]) >= 1990]
    medical = old + rng.sample(new, 18 - len(old))
    print("medical pool", len(med), "before 1990", len(old))

    first = {r["imdb_id"]: r for r in load(ROOT / "runs/medical/reproduction/candidates.json")["candidates"]}
    read = {r["imdb_id"]: r for r in load(ROOT / "runs/medical/reproduction_reading/read.json")}
    late = load(ROOT / "runs/medical/reproduction/order.json")["from_1990_in_random_order"][260:]
    repro = []
    for w in late:
        tech = [t.lower() for i in w["titles"] for t in (first.get(i) or read[i])["techniques"]]
        if not any("surrog" in t for t in tech) and set(w["borderline"]) <= {"none", "not_checked"}:
            repro.append(w)
        if len(repro) == 12:
            break

    pool = []
    for d in sorted((ROOT / "works/codings").iterdir()):
        m = load(d / "meta.json")
        if m["run"] not in ("runs/codification/batch4/main", "runs/codification/batch5/main") or m["track"] != "full":
            continue
        f, e = load(d / "facts.json"), load(ROOT / f"works/entries/{d.name}.json")
        if len(f["actions"]) <= MAX_ACTIONS:
            pool.append({"imdb_id": d.name, "title": e["title"]["en"], "year": e["year"], "type": e["type"],
                         "repro": any("assisted_reproduction" in a["technique"] for a in f["actions"]),
                         "care": any("clinician" in p.get("expertise", []) for p in f["participants"])
                         and sum(a["act"] == "care" for a in f["actions"]) >= 3})
    rand = rng.sample(pool, 12)
    left = [w for w in pool if w not in rand]
    c1 = rng.sample([w for w in left if w["repro"]], 4)
    c2 = rng.sample([w for w in left if w["care"] and w not in c1], 4)
    keep = ("imdb_id", "title", "year", "type")
    out = {"seed": SEED,
           "medical": [{"imdb_id": r["imdb"], "title": r["title"], "series": r["series_title"] or "not_applicable", "year": int(r["year"]), "type": r["type"]} for r in medical],
           "reproduction": [{"imdb_id": w["work"], "titles": w["titles"], "title": w["names"][0], "year": w["year"]} for w in repro],
           "genetics_random": [{k: w[k] for k in keep} for w in rand], "genetics_chosen": [{k: w[k] for k in keep} for w in c1 + c2]}
    (ROOT / "runs/shared/trial/works.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    ids = [w["imdb_id"] for w in out["medical"]] + [i for w in out["reproduction"] for i in {w["imdb_id"], *w["titles"]}]
    assert len(ids) == len(set(ids))
    (ROOT / "runs/medical/trial_works.json").write_text(json.dumps({"note": "The 30 new trial works (18 medical, 12 assisted reproduction; a series with its listed episodes). Leave them out of the draw.", "ids": sorted(ids), "series_of_medical_episodes": sorted({r["unit"] for r in medical if r["kind"] == "series"})}, indent=1) + "\n", encoding="utf-8")
    for k, v in out.items():
        if k != "seed":
            print(k, len(v))
            for w in v:
                print("  ", w["year"], w["title"], w.get("series", ""), w.get("type", ""), w.get("titles", ""))


if __name__ == "__main__":
    main()
