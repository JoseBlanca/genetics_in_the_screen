"""Print the hit lines of the titles, compactly, for reading. Usage: show.py START END [MAXHITS]"""

import collections
import csv
import sys

csv.field_size_limit(10**9)


def read(path):
    with open(path, encoding="utf8") as handle:
        return list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))


titles = read("titles.tsv")
hits = collections.defaultdict(list)
for hit in read("../selection/reproduction_hits.tsv"):
    hits[hit["imdb"]].append(hit)

if len(sys.argv) < 2:
    counts = [len(hits[t["imdb"]]) for t in titles]
    print(len(titles), len({t["imdb"] for t in titles}), sum(counts))
    print(sorted(counts, reverse=True)[:40], counts.count(0))
    print(collections.Counter(t["type"] for t in titles))
    sys.exit()

start, end = int(sys.argv[1]), int(sys.argv[2])
max_hits = int(sys.argv[3]) if len(sys.argv) > 3 else 14
for i, t in enumerate(titles[start:end], start):
    own = hits[t["imdb"]]
    print(
        f"\n## {i} {t['imdb']} {t['title']} ({t['year']}) {t['type']} "
        f"{t['series_title']} s{t['season']}e{t['episode']} [{t['genres']}] hits={len(own)}"
    )
    shown = [h for h in own if h["classes"] != "weak"] or own
    if len(shown) > max_hits:
        step = len(shown) / max_hits
        shown = [shown[int(k * step)] for k in range(max_hits)]
    last = ""
    for h in shown:
        before = "" if h["before"] == last else h["before"] + " / "
        print(f"{h['line']}: {before}*{h['text']}* / {h['after']}")
        last = h["text"]
