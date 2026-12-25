"""Scratch: checks found.json (no nulls, no empty fields, ids and years in the IMDb table) and prints the counts."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
found = json.loads((HERE.parent / "found.json").read_text(encoding="utf-8"))
years = dict()
with open(HERE / "pre1990.tsv", encoding="utf-8") as f:
    for line in f:
        c = line.split("\t")
        years[c[0]] = c[5]
for r in found:
    for k, v in r.items():
        assert v is not None and v != "", (r["imdb_id"], k)
    assert str(r["year"]) == years[r["imdb_id"]] and r["year"] < 1990, r["imdb_id"]
print("records", len(found), "ids", len(set(r["imdb_id"] for r in found)))


def period(y):
    return "to 1929" if y < 1930 else "1930-1949" if y < 1950 else str(y // 10 * 10) + "s"


for name, values in (
    ("period", [period(r["year"]) for r in found]),
    ("country", [c for r in found for c in r["country"].split("; ")]),
    ("type", [r["type"] for r in found]),
    ("role", [r["role_in_story"] for r in found]),
    ("certainty", [r["certainty"] for r in found]),
    ("borderline", [str(r["note"].startswith("Borderline")) for r in found]),
    ("title only", [str(r["note"].startswith("Known only")) for r in found]),
    ("no source read", [str(not r["sources_read"]) for r in found]),
):
    print("--", name)
    for k, n in sorted(Counter(values).items(), key=lambda x: (0, x[0]) if name == "period" else (-x[1], x[0])):
        print("  ", k, n)
print([(r["imdb_id"], r["title"]) for r in found if not r["sources_read"]])
print([(r["imdb_id"], r["title"]) for r in found if "orderline" in r["note"]])
