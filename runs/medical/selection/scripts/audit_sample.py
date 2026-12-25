"""Choose the pilot titles a second reader judges blind, before seeing the model's answers: some of every score group.

    uv run runs/medical/selection/scripts/audit_sample.py
"""

import csv
import random
from collections import defaultdict

from frame import OUT

SEED = 20261227
PER_GROUP = {"medicine": 3, "mind": 3, "animals": 2, "dna": 3}


def main() -> None:
    chosen = []
    for name in ("acts", "dna"):
        cells = defaultdict(list)
        with open(OUT / "pilot" / f"sample_{name}.tsv", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                cells[row["net"], int(row["group"])].append(row["imdb"])
        for (net, group), ids in sorted(cells.items()):
            rng = random.Random(f"{SEED}-{net}-{group}")
            chosen += [(net, group, i) for i in rng.sample(ids, PER_GROUP[net])]
    text = "net\tgroup\timdb\n" + "".join(f"{n}\t{g}\t{i}\n" for n, g, i in chosen)
    (OUT / "pilot" / "audit_ids.tsv").write_text(text, encoding="utf-8")
    print(len(chosen))


if __name__ == "__main__":
    main()
