"""Compares the direct reading (audit_reading.csv, saved before the key was opened) with the outcome derived from the facts."""
import csv
from collections import Counter

from common import HERE, load


def read(name):
    with (HERE / name).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


key = {r["imdb_id"]: r for r in read("audit_key.csv")}
got = {r["imdb_id"]: r for r in read("audit_reading.csv")}
assert set(key) == set(got)
for f in ("medicine", "psychology", "psychiatry"):
    for i, k in key.items():
        if k["field"] == f:
            r = got[i]
            print(f, i, load(f, i)[0]["title"], "| derived", k["derived"], "of", k["works_in_group"], "| read", r["read"], "| sure", r["sure"])
print(Counter((k["derived"], got[i]["read"], got[i]["sure"]) for i, k in key.items()))
