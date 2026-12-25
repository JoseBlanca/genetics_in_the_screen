"""Print a condensed dialogue for a human or agent reader: the opening, the end, and the lines around the hits.

    uv run runs/medical/selection/scripts/show.py ID [ID ...] [--net medicine] [--words 900]
"""

import argparse
import csv
import gzip
import sys
import zipfile

from frame import OUT, ROOT
from nets import ANIMALS, ANY, MEDICINE_CLINICAL, MIND

sys.path.insert(0, str(ROOT / "code"))
from subtitle_corpus import ZIP, lines_of  # noqa: E402

PATTERNS = {"medicine": tuple(MEDICINE_CLINICAL.values()), "mind": tuple(MIND.values()),
            "animals": tuple(ANIMALS.values()), "dna": (ANY["dna"],)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="+")
    parser.add_argument("--net", choices=sorted(PATTERNS), default="medicine")
    parser.add_argument("--words", type=int, default=900)
    args = parser.parse_args()
    with gzip.open(OUT / "frame.tsv.gz", "rt", encoding="utf-8", newline="") as f:
        rows = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t") if r["imdb"] in args.ids}
    with zipfile.ZipFile(ZIP) as zf:
        for imdb in args.ids:
            row = rows[imdb]
            lines = lines_of(zf.read(row["member"]), row["member"])
            hits = [i for i, t in enumerate(lines) if any(p.search(t) for p in PATTERNS[args.net])]
            # an even spread over the whole story, denser near the hits, up to the word budget
            wanted = set(range(8)) | set(range(len(lines) - 10, len(lines)))
            step = max(1, len(lines) // 40)
            wanted |= {j for i in range(0, len(lines), step) for j in (i, i + 1)}
            for i in hits[:: max(1, len(hits) // 40)]:
                wanted |= {i - 1, i, i + 1}
            print(f"\n=== {imdb} {row['series_title']} {row['season']}x{row['episode']} | {row['title']} ({row['year']}) "
                  f"{row['type']} {row['genres']} | {len(lines)} lines, {len(hits)} hits")
            out, n_words = [], 0
            total = sum(len(lines[j].split()) for j in wanted if 0 <= j < len(lines))
            keep = min(1.0, args.words / max(1, total))
            for rank, j in enumerate(sorted(j for j in wanted if 0 <= j < len(lines))):
                if int((rank + 1) * keep) > int(rank * keep):
                    out.append(("* " if j in set(hits) else "") + lines[j])
                    n_words += len(lines[j].split())
            print(" / ".join(out))


if __name__ == "__main__":
    main()
