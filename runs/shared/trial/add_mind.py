"""Add six works on the mind to the trial (the curator, 2026-12-24): three psychiatric and three psychological pilot
titles of runs/medical/selection, as labelled by the pilot's reviewer, at random, and not already in the trial.

    uv run runs/shared/trial/add_mind.py      # adds `mind` to works.json and the ids to runs/medical/trial_works.json
"""
import csv
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SEED = 20261226
P = ROOT / "runs/medical/selection/pilot"


def rows(name):
    with (P / name).open(encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h, delimiter="\t"))


def main():
    wp, tp = ROOT / "runs/shared/trial/works.json", ROOT / "runs/medical/trial_works.json"
    works, trial = json.loads(wp.read_text(encoding="utf-8")), json.loads(tp.read_text(encoding="utf-8"))
    assert "mind" not in works, "already added"
    sample = {r["imdb"]: r for r in rows("sample_acts.tsv")}
    labels = {r["imdb"]: set(r["labels"].split("|")) for r in rows("reviewed.tsv") if r["task"] == "acts" and r["imdb"] in sample}
    used, rng, out = set(trial["ids"]), random.Random(SEED), []
    for kind, other in (("psychiatric", "psychological"), ("psychological", "psychiatric")):
        pool = sorted(i for i, k in labels.items() if kind in k and other not in k and i not in used)
        print(kind, "pool", len(pool))
        for i in rng.sample(pool, 3):
            r = sample[i]
            out.append({"imdb_id": i, "title": r["title"], "series": r["series_title"] or "not_applicable", "year": int(r["year"]), "type": r["type"], "label": kind})
            used.add(i)
    works["mind"] = out
    trial["ids"] = sorted(used)
    trial["note"] = trial["note"].replace("30 new trial works (18 medical, 12 assisted reproduction)", "36 new trial works (18 medical, 12 assisted reproduction, 6 on the mind)")
    wp.write_text(json.dumps(works, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tp.write_text(json.dumps(trial, indent=1) + "\n", encoding="utf-8")
    for w in out:
        print(w)
    print(len(trial["ids"]), trial["note"][:80])


if __name__ == "__main__":
    main()
