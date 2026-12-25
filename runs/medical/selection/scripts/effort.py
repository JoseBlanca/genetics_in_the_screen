"""Expected reading to complete each sample, and how films, series and periods would share it. Expectations only: no draw.

    uv run runs/medical/selection/scripts/effort.py [--clear]

Uses the shares found in the pilot (pilot/estimates.tsv: x of n per score group) and the rates below. A share of
zero in the pilot counts as zero, so works in the lowest groups are a bonus. Writes pilot/effort.tsv
(with --clear, borderline titles count as not qualifying: pilot/effort_clear.tsv).
"""

import csv
import sys
from collections import Counter, defaultdict

from frame import OUT
from order import calc_effort
from sample_pilot import get_group, read_scores

# How often titles of each score group are looked at, relative to the highest (about the square root of the
# share that qualifies, which gives the most precise results for the reading spent; with the lowest groups kept above zero).
RATES = {
    "medicine": {1: 1.0, 2: 0.8, 3: 0.5, 4: 0.3, 5: 0.1, 6: 0.02},
    "mind": {1: 1.0, 2: 0.4, 3: 0.15, 4: 0.05, 5: 0.01},
    "animals": {1: 1.0, 2: 1.0, 3: 0.1, 4: 0.005},
    "dna": {1: 1.0, 2: 0.9, 3: 0.7, 4: 0.4},
}
SIZES = (("medicine", "medicine", 200), ("psychiatry", "mind", 150), ("psychology", "mind", 150), ("vets", "animals", 150),
         ("DNA, other genetics at most a remark", "dna", 100), ("DNA, no other genetics", "dna", 100))


def read_shares(name: str = "estimates.tsv") -> dict[str, dict[tuple[int, str], float]]:
    shares = defaultdict(dict)
    with open(OUT / "pilot" / name, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            for g in range(1, 7):
                if row[f"group {g}"]:
                    x, n = map(int, row[f"group {g}"].split("/"))
                    shares[row["works"]][g, row["kind"]] = x / n if n else 0.0
    return shares


def main() -> None:
    clear = "--clear" in sys.argv
    shares, rows = read_shares("estimates_clear.tsv" if clear else "estimates.tsv"), read_scores()
    lines = ["sample\tsize\ttitles to read\tfilms read\tepisodes read\tfilms kept\tseries kept\tread per score group\tkept per score group"]
    for target, net, size in SIZES:
        # a title without any hit of the DNA net is outside that frame
        frame = [r for r in rows if get_group(r, net) in RATES[net]]
        result = calc_effort(net, shares[target], RATES[net], size, frame)
        if "reached" in result:
            lines.append(f"{target}\t{size}\tnot reached: {result['reached']:.0f} expected in the whole frame")
            continue
        read, kept = result["read"], result["kept"]

        def total(counts: Counter, kind: str = "") -> float:
            return sum(v for (_, k), v in counts.items() if kind in ("", k))

        def by_group(counts: Counter) -> str:
            return " ".join(f"{sum(v for (h, _), v in counts.items() if h == g):.0f}" for g in RATES[net])
        lines.append(f"{target}\t{size}\t{total(read):.0f}\t{total(read, 'film'):.0f}\t{total(read, 'series'):.0f}\t"
                     f"{total(kept, 'film'):.0f}\t{total(kept, 'series'):.0f}\t{by_group(read)}\t{by_group(kept)}")
    text = "\n".join(lines) + "\n"
    (OUT / "pilot" / ("effort_clear.tsv" if clear else "effort.tsv")).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
