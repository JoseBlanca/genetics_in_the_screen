"""Draws the 12 works of the trial (plan.md). Launches nothing; reads no portrayal. Writes works.csv. Run: uv run runs/treatments/trial2/private/draw.py"""
import csv
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path += [str(ROOT / "runs/explore/comparable_care"), str(ROOT / "runs/treatments/round")]
from build import find_dossiers  # noqa: E402
from common import outcome, works  # noqa: E402

SEED, MOST_KB = 20261255, 100
WANTED = (("psychiatry", ("helps",), 3), ("psychiatry", ("none_coded",), 3), ("psychiatry", ("harms", "both"), 3), ("medicine", ("helps",), 1), ("psychology", ("helps",), 1), ("genetics", ("helps",), 1))
# Works of every earlier pilot, of my own reading, and of R002 (all its sample, the human form included).
SEEN = ("runs/psychology_split/private/pilot_works.csv", "runs/imposed_care/private/pilot_works.csv", "runs/psychiatry_split/private/pilot_works.csv", "runs/explore/genetic_therapy/pilot_works.csv",
        "runs/therapy/pilot/batches.json", "runs/explore/comparable_care/audit_sample.csv", "runs/explore/comparable_care/pilot/sample.csv", "runs/portrayals/private/sample.csv", "runs/portrayals/private/human_key.json")


def main():
    seen = {x for p in SEEN for x in re.findall(r"tt\d+", (ROOT / p).read_text(encoding="utf-8"))}
    found, got = works(), []
    fields = {}
    for f, i in found:
        fields.setdefault(i, []).append(f)
    rng = random.Random(SEED)
    for field, kinds, n in WANTED:
        pool = []
        for (f, i), w in sorted(found.items()):
            if f != field or i in seen or len(fields[i]) > 1 or not w["acts"] or outcome(w["acts"]) not in kinds:
                continue
            a, b, more = find_dossiers(f, i)
            if sum(p.stat().st_size for p in (a, b, *more)) / 1000 <= MOST_KB:
                pool.append((f, i, w["title"]))
        print(field, "/".join(kinds), "drawn", n, "of", len(pool))
        got += rng.sample(pool, n)
    with (HERE / "works.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(("field", "imdb_id", "title"))
        w.writerows(got)


if __name__ == "__main__":
    main()
