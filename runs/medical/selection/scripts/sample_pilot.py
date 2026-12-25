"""Draw the pilot titles: a seeded random set from every score group, films and episodes apart.

    uv run runs/medical/selection/scripts/sample_pilot.py            # counts per score group only
    uv run runs/medical/selection/scripts/sample_pilot.py --write    # and the pilot samples

Reads cache/medical/scores.tsv.gz. Writes pilot/groups.tsv (files per score group) and, with --write,
pilot/sample_acts.tsv (medicine, mind and animals together: all are read with one prompt) and
pilot/sample_dna.tsv. The cuts between score groups are quantiles of the score, or counts of lines for DNA.
"""

import argparse
import csv
import gzip
import random
from collections import Counter, defaultdict

from frame import COLUMNS, OUT, ROOT

SEED = 20261226
# Score groups, highest first: a title is in the first group whose cut its score reaches.
CUTS = {
    "medicine": (25.0, 15.0, 9.0, 5.0, 2.0, 0.0),
    "mind": (8.0, 5.0, 2.5, 1.0, 0.0),
    "animals": (4.5, 2.5, 1.0, 0.0),
    "dna": (8.0, 4.0, 2.0, 1.0, 0.0),
}
# Titles read per score group, half films and half episodes.
N_PILOT = {"medicine": (18, 18, 18, 18, 18, 18), "mind": (18, 18, 16, 14, 14), "animals": (20, 16, 14, 10),
           "dna": (16, 16, 14, 14, 6)}
SCORE_COLUMN = {"medicine": "medicine_score", "mind": "mind_score", "animals": "animals_score", "dna": "dna_score"}


def read_scores() -> list[dict[str, str]]:
    with gzip.open(ROOT / "cache" / "medical" / "scores.tsv.gz", "rt", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def get_group(row: dict[str, str], net: str) -> int:
    """1 is the highest score group."""
    score = float(row[SCORE_COLUMN[net]])
    return next(g for g, cut in enumerate(CUTS[net], 1) if score >= cut)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = read_scores()
    lines = ["net\tgroup\tcut\tkind\tfiles\tunits"]
    samples = {"acts": [], "dna": []}
    for net, cuts in CUTS.items():
        cells = defaultdict(list)
        for row in rows:
            cells[get_group(row, net), row["kind"]].append(row)
        for g, cut in enumerate(cuts, 1):
            for kind in ("film", "series"):
                cell = sorted(cells[g, kind], key=lambda r: r["imdb"])
                lines.append(f"{net}\t{g}\t{cut:g}\t{kind}\t{len(cell)}\t{len({r['unit'] for r in cell})}")
                rng = random.Random(f"{SEED}-{net}-{g}-{kind}")
                for row in rng.sample(cell, min(len(cell), N_PILOT[net][g - 1] // 2)):
                    samples["dna" if net == "dna" else "acts"].append(
                        {"net": net, "group": g} | {c: row[c] for c in COLUMNS})
    text = "\n".join(lines) + "\n"
    (OUT / "pilot" / "groups.tsv").write_text(text, encoding="utf-8")
    print(text)
    if args.write:
        for name, sample in samples.items():
            with open(OUT / "pilot" / f"sample_{name}.tsv", "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=("net", "group", *COLUMNS), delimiter="\t", lineterminator="\n")
                w.writeheader()
                w.writerows(sample)
            print(name, len(sample), Counter(r["net"] for r in sample))


if __name__ == "__main__":
    main()
