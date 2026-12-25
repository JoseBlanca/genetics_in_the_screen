"""Scratch: find IMDb rows before 1990 by title pattern, with series and episode number.
Usage: uv run ids.py 'regex on title or original title' ...  (case ignored; a pattern 'S:regex' lists
the episodes of the series whose title matches; 'S:regex|||regex2' filters their titles)"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
title_patterns = [re.compile(p, re.I) for p in sys.argv[1:] if not p.startswith("S:")]
series_patterns = []
for p in sys.argv[1:]:
    if p.startswith("S:"):
        a, _, b = p[2:].partition("|||")
        series_patterns.append((re.compile(a, re.I), re.compile(b or ".", re.I)))
hits = dict()
if title_patterns:
    with open(HERE / "pre1990.tsv", encoding="utf-8") as f:
        for line in f:
            c = line.rstrip("\n").split("\t")
            if any(p.search(c[2]) or p.search(c[3]) for p in title_patterns):
                hits[c[0]] = c
with open(HERE / "episodes_pre1990.tsv", encoding="utf-8") as f:
    for line in f:
        c = line.rstrip("\n").split("\t")
        if c[0] in hits:
            hits[c[0]].append("<< " + c[6] + " S" + c[2] + "E" + c[3])
        for a, b in series_patterns:
            if a.fullmatch(c[6]) and b.search(c[5]):
                print("EP", c[0], c[4], "S" + c[2] + "E" + c[3], c[5], "<<", c[6], c[1])
for c in hits.values():
    print(c[0], c[5], c[1], c[2], "/", c[3], "|", c[8], *c[9:])
