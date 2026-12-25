"""Print the dialogue around the hit lines of some titles, for reading.

Usage: context.py WIDTH MAX_LINES INDEX [INDEX ...]   (INDEX is the position in titles.tsv, from 0)
       context.py --range ID START END
       context.py --ids                               (all the ids, for subtitle_corpus.py get)
"""

import csv
import gzip
import re
import sys
from pathlib import Path

csv.field_size_limit(10**9)
TEXTS = Path("/Users/jose/analyses/film_and_genetics/cache/opus/texts")
TERMS = re.compile(
    r"inseminat|sperm|semen|surroga|in.?vitro|\bivf\b|test.?tube|fertili[sz]|infertil|fertility|"
    r"embryo|donor|egg donat|freez\w* (my|your|her|the)? ?eggs|frozen egg|artificial (womb|birth)|"
    r"turkey baster|hatchery|zygote",
    re.IGNORECASE,
)


def dialogue(imdb):
    with gzip.open(TEXTS / f"{imdb}.txt.gz", "rt", encoding="utf8") as handle:
        return [line.rstrip("\n") for line in handle]


with open("titles.tsv", encoding="utf8") as handle:
    titles = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))

if sys.argv[1] == "--ids":
    print(" ".join(t["imdb"] for t in titles))
elif sys.argv[1] == "--range":
    lines = dialogue(sys.argv[2])
    for n in range(int(sys.argv[3]), min(int(sys.argv[4]), len(lines))):
        print(n, lines[n])
else:
    width, max_lines = int(sys.argv[1]), int(sys.argv[2])
    for index in map(int, sys.argv[3:]):
        t = titles[index]
        lines = dialogue(t["imdb"])
        keep = set()
        for n, line in enumerate(lines):
            if TERMS.search(line):
                keep.update(range(max(0, n - width), min(len(lines), n + width + 1)))
        shown = sorted(keep)
        print(f"\n## {index} {t['imdb']} {t['title']} | {len(shown)} of {len(lines)} lines")
        last = None
        for n in shown[:max_lines]:
            gap = f"\n[{n}] " if last is None or n != last + 1 else " / "
            print(gap + lines[n], end="")
            last = n
        print()
