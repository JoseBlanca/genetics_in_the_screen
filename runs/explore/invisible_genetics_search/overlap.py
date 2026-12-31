"""How much the comparison rate rests on words that also define the opportunity (development half).

    uv run --locked python -I runs/explore/invisible_genetics_search/overlap.py

The opportunity lists share words with some comparison queries (ultrasound, dialysis, malt, fingerprints). Taking those
words out can only shrink the opportunity, so only titles that had one are read again. Writes
tables/comparison_overlap_development.csv.
"""

import dataclasses
import logging
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import retrieval as r
import run

SHARED = {  # the terms of each opportunity that its comparison also counts
    "breeding": ("manure", "irrigat", "plough"),
    "brewing": ("hops", "malt", "barrels"),
    "tumour": ("biops", "scans"),
    "prenatal": ("ultrasound",),
    "transplant": ("dialysis", "waiting"),
    "forensic": ("fingerprints",),
}


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    places = {row["imdb"]: run.get_place(row) for row in run.read_csv(HERE / "sample_manifest.csv")}
    domains = {
        d.id: dataclasses.replace(
            d, other=tuple(p for p in d.other if not any(w in p.pattern for w in SHARED[d.id]))
        )
        for d in run.read_queries().domains
        if d.id in SHARED
    }
    counts: Counter[tuple[str, str]] = Counter()
    with run.ARCHIVE.open("rb") as archive:
        for _, found in run.read_eligible("development"):
            had = {d: hits for d, hits in found["hits"].items() if d in domains and "opportunity" in hits}
            if not had:
                continue
            dialogue = r.make_search_dialogue(r.parse_lines(r.read_member(archive, places[found["imdb"]])))
            for domain, hits in had.items():
                still = bool(r.find_opportunities(domains[domain], dialogue))
                for what in ("title", "comparison", "application"):
                    present = what == "title" or bool(r.get_lines_of_role(hits, what))
                    counts[domain, f"{what}, all"] += present
                    counts[domain, f"{what}, words apart"] += present and still
    columns = [
        f"{what}, {which}"
        for which in ("all", "words apart")
        for what in ("title", "comparison", "application")
    ]
    run.write_csv(
        HERE / "tables" / "comparison_overlap_development.csv",
        [{"domain": d} | {c: counts[d, c] for c in columns} for d in sorted(domains)],
    )


if __name__ == "__main__":
    main()
