"""Score every title of the frame for medicine, the mind, animals and DNA identification.

    nice uv run runs/medical/selection/scripts/score.py [--workers 6]

Reads the scan's hit lines and frame.tsv.gz. Writes cache/medical/scores.tsv.gz: the frame columns, the number of
hit lines of each term class, the three scores, `dna_score` (lines with a DNA or paternity term) and
`other_genetics` (weight of the genetics terms other than DNA found by the project's first scan,
cache/opus/hits/, with the weights of code/subtitle_corpus.py).

The scores share one recipe. For each class of terms, lines with a term of that class per 1,000 lines of
dialogue, 200 lines being added to the length so that one hit in a short file does not count as many. No
class gives more than CAP, so a character called "Doc" cannot lift a title by himself; a class of common words
(doctor, hospital, sick...) is worth COMMON of a class of clinical words. The score is the sum: it
is high only when several kinds of professional talk are frequent. The weights are guessed, and tested by the pilot.
"""

import argparse
import csv
import gzip
import json
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from frame import CACHE, COLUMNS, OUT, ROOT
from nets import ANIMALS, MEDICINE_CLINICAL, MEDICINE_COMMON, MIND, find_classes

sys.path.insert(0, str(ROOT / "code"))
from subtitle_corpus import TERMS, classify, read_hits  # noqa: E402

CAP = 6.0
COMMON = 0.25
SHRINK_LINES = 200
NOT_MEDICINE = {"dead_body", "animal", "psychiatry", "mind"}  # ruled other groups, or out (shared_rules.md, draft 2)
# score -> (net, classes worth 1, classes worth COMMON)
SCORES = {
    "medicine": ("medicine", tuple(c for c in MEDICINE_CLINICAL if c not in NOT_MEDICINE),
                 tuple(c for c in MEDICINE_COMMON if c not in NOT_MEDICINE)),
    "mind": ("mind", tuple(c for c in MIND if c not in ("disorder", "mind_experiment", "profiler")),
             ("disorder", "mind_experiment", "profiler")),
    "animals": ("animals", ("vet", "animal_care"), ("animal_experiment",)),
}
CLASSES = {"medicine": (*MEDICINE_COMMON, *MEDICINE_CLINICAL), "mind": tuple(MIND), "animals": tuple(ANIMALS)}
DNA_CLASSES = ("dna", "paternity", "genetic_id")
OTHER_TERMS = ("genetics", "gene", "eugenics", "clone", "mutation", "heredity", "bioweapon")


def count_classes(job: tuple[str, Path]) -> dict[str, Counter]:
    """Hit lines per class and title in one file of hits."""
    net, path = job
    counts = defaultdict(Counter)
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            hit = json.loads(line)
            counts[hit["imdb"]].update(find_classes(net, hit["text"]).keys())
    return dict(counts)


def calc_score(counts: Counter, n_lines: int, full: tuple[str, ...], common: tuple[str, ...]) -> float:
    def rate(name: str) -> float:
        return min(CAP, 1000 * counts[name] / (n_lines + SHRINK_LINES))
    return sum(rate(c) for c in full) + COMMON * sum(rate(c) for c in common)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    counts = {net: {} for net in (*CLASSES, "dna")}
    jobs = [(net, p) for net in counts for p in sorted(CACHE.glob(f"{net}_*.jsonl.gz"))]
    with ProcessPoolExecutor(args.workers) as pool:
        for (net, _), found in zip(jobs, pool.map(count_classes, jobs), strict=True):
            counts[net].update(found)
    other = {}
    for rec in read_hits():
        if "error" in rec or not rec["hits"]:
            continue
        totals = Counter()
        for hit in rec["hits"]:
            totals.update(classify(hit))
        other[rec["imdb"]] = sum(TERMS[t][1] * totals[t] for t in OTHER_TERMS)
    with gzip.open(OUT / "frame.tsv.gz", "rt", encoding="utf-8", newline="") as f:
        frame = list(csv.DictReader(f, delimiter="\t"))
    columns = (*COLUMNS, *(f"{net}:{c}" for net in CLASSES for c in CLASSES[net]), *(f"{name}_score" for name in SCORES),
               *(f"n_{c}" for c in DNA_CLASSES), "dna_score", "other_genetics")
    none = Counter()
    with gzip.open(ROOT / "cache" / "medical" / "scores.tsv.gz", "wt", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for row in frame:
            found = {net: counts[net].get(row["imdb"], none) for net in counts}
            w.writerow(row | {f"{net}:{c}": found[net][c] for net in CLASSES for c in CLASSES[net]}
                       | {f"{name}_score": f"{calc_score(found[net], int(row['lines']), full, common):.3f}"
                          for name, (net, full, common) in SCORES.items()}
                       | {f"n_{c}": found["dna"][c] for c in DNA_CLASSES}
                       | {"dna_score": sum(found["dna"][c] for c in DNA_CLASSES),
                          "other_genetics": f"{other.get(row['imdb'], 0):g}"})
    print(f"{len(frame):,} titles scored; " + ", ".join(f"{len(c):,} with a hit of {net}" for net, c in counts.items()))


if __name__ == "__main__":
    main()
