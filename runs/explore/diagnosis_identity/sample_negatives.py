"""Draws the works to read in full among those set aside after the two word screens (R008).
LEADS are the works with a matched passage that I opened in the dialogue; every other work is set aside. Overlaps would be drawn once, under psychiatry.
Writes negative_sample.csv. Run after screen_dialogue.py: uv run runs/explore/diagnosis_identity/sample_negatives.py"""

import csv
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEED = 20261230
PER_FIELD = 8
LEADS = frozenset(
    "tt4459156 tt0114746 tt9108686 tt0335163 tt0407236 tt5989336 tt3089978 tt2229377 tt7583968 tt14471774 tt2243399 tt0106655 tt0276863 tt0608121 tt1256104 tt0855822 tt0118041 "
    "tt0349995 tt0075923 tt0167404 tt6060156 tt7579446 tt9249086 tt15825188 tt5169112 tt1327763 tt0163799 tt0144900 tt0119217 tt0112883 tt0091444 tt3832126 tt0113965 tt0425395 "
    "tt1052344 tt1186818 tt0051732 tt0289765 tt0870984 tt0290230 tt0402249 tt9364264 tt0143826 tt0901504".split()
)


def main():
    with (HERE / "coverage.csv").open(encoding="utf-8") as handle:
        works = {row["imdb_id"]: row for row in csv.DictReader(handle)}
    if missing := LEADS - works.keys():
        message = f"leads not in coverage.csv: {sorted(missing)}"
        raise ValueError(message)
    rng, rows = random.Random(SEED), []
    for field in ("psychiatry", "psychology"):
        pool = sorted(i for i, w in works.items() if i not in LEADS and w["fields"].split("|")[0] == field)
        drawn = rng.sample(pool, PER_FIELD)
        print(field, len(pool), "set aside,", len(drawn), "drawn")
        rows += [{"imdb_id": i, "title": works[i]["title"], "year": works[i]["year"], "drawn_for": field, "pool": len(pool), "packet": works[i]["packet"]} for i in sorted(drawn)]
    with (HERE / "negative_sample.csv").open("w", encoding="utf-8", newline="") as handle:
        out = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    print(len(LEADS), "leads;", *(f"{r['imdb_id']} {r['title']}" for r in rows), sep="\n")


if __name__ == "__main__":
    main()
