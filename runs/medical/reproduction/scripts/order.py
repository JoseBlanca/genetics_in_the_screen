"""Put the works driven by assisted reproduction in order for coding (the curator, 2026-12-24): all from before
1990, and those from 1990 on in a seeded random order, of which the first 150 that qualify are coded.

Reads ../merged.json and cache/imdb/title.episode.tsv.gz; writes ../order.json. A series counts once, dated by the
earliest of its listed titles. Run: uv run runs/medical/reproduction/scripts/order.py
"""
import collections
import gzip
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[2]
SEED = 20261224
SPLIT = 1990


def main():
    titles = {r["imdb_id"]: r for r in json.loads((HERE / "merged.json").read_text(encoding="utf-8")) if r["role"] == "drives the story"}
    parent = {}
    with gzip.open(ROOT / "cache/imdb/title.episode.tsv.gz", "rt", encoding="utf-8") as h:
        for line in h:
            a = line.split("\t", 2)
            if a[0] in titles:
                parent[a[0]] = a[1]
    works = collections.defaultdict(list)
    for i in sorted(titles):
        works[parent.get(i, i)].append(i)
    rows = []
    for w, ids in sorted(works.items()):
        years = [int(titles[i]["year"]) for i in ids]
        rows.append({"work": w, "titles": ids, "names": [titles[i]["title"] for i in ids], "year": min(years),
                     "borderline": sorted({titles[i]["borderline_kind"] for i in ids})})
    early = sorted((r for r in rows if r["year"] < SPLIT), key=lambda r: (r["year"], r["work"]))
    late = [r for r in rows if r["year"] >= SPLIT]
    random.Random(SEED).shuffle(late)
    assert len(early) + len(late) == len(works)
    out = {"seed": SEED, "before_1990": early, "from_1990_in_random_order": late}
    (HERE / "order.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(early), len(late))
    for part in (early, late[:150]):
        print(collections.Counter(b for r in part for b in r["borderline"]))


if __name__ == "__main__":
    main()
