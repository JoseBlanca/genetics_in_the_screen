"""Draws the 24 works of the proposed pilot and estimates its cost. Launches nothing; no verdict is read. Writes sample.csv.
Run: uv run python runs/explore/comparable_care/pilot/draw.py"""
import csv
import random
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import json  # noqa: E402

from common import FIELDS, ROOT, outcome, rows, works  # noqa: E402

SEED = 20261252
PER_FIELD = {"helps": 2, "none_coded": 2, "harm": 2}
MAX_KB = 100  # Leaves out the longest series, which cost ten times as much: the pilot tests the sheets, it estimates no share.
PASSES = 4  # Two coders for the facts and two others for the view.
TOKENS_PER_PASS = 19.7  # Thousands, per work of about 25 kB: runs/imposed_care/pilot, 1,263,122 tokens for 16 works and 4 passes.
TOKENS_PER_KB = 0.46  # Thousands, for each kB above those 25: runs/payers/main, 2,379,935 tokens for 5,157 kB.


def size(field, i):
    home = ROOT / ("works/codings" if field == "genetics" else "runs/shared/codings") / i
    packet = ROOT / "runs/therapy/main/packets" / i
    if field == "genetics" and packet.exists():
        return sum(p.stat().st_size for p in packet.rglob("*") if p.is_file()) / 1000
    if field == "genetics":
        msg = f"{i} has no packet"
        raise FileNotFoundError(msg)
    run = json.loads((home / "meta.json").read_text(encoding="utf-8"))["run"]
    return (sum((ROOT / run / "dossiers" / f"{i}{e}").stat().st_size for e in (".md", ".enrichment.md")) + (home / "facts.json").stat().st_size * 0.55) / 1000


def main():
    form = set(re.findall(r"tt\d+", (ROOT / "runs/portrayals/private/human_key.json").read_text(encoding="utf-8")))
    # Every earlier pilot, whatever its file, and the works read for the audit.
    lists = [*ROOT.glob("runs/*/private/pilot_works.csv"), ROOT / "runs/explore/genetic_therapy/pilot_works.csv", ROOT / "runs/therapy/pilot/batches.json", ROOT / "runs/explore/comparable_care/audit_sample.csv"]
    seen = {x for p in lists for x in re.findall(r"tt\d+", p.read_text(encoding="utf-8"))}
    pool, skipped = {}, Counter()
    for (f, i), w in sorted(works().items()):
        if not w["acts"] or i in form | seen:
            continue
        kb = size(f, i)
        if kb > MAX_KB:
            skipped[f] += 1
            continue
        o = outcome(w["acts"])
        pool.setdefault((f, o if o in PER_FIELD else "harm"), []).append((f, i, w["title"], round(kb)))
    rng, got = random.Random(SEED), []
    for f in FIELDS:
        for o, n in PER_FIELD.items():
            print(f, o, "to draw from:", len(pool[f, o]))
            got += [(*r, o) for r in rng.sample(pool[f, o], n)]
    assert len({r[1] for r in got}) == len(got)
    cost = sum(PASSES * (TOKENS_PER_PASS + TOKENS_PER_KB * max(0, r[3] - 25)) for r in got)
    print(len(got), "works;", dict(skipped), "left out for length; about", round(cost / 1000, 1), "million tokens")
    with (HERE / "sample.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(("field", "imdb_id", "title", "kB", "derived_outcome"))
        w.writerows(got)


if __name__ == "__main__":
    main()
