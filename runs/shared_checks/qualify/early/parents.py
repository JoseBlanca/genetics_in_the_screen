"""Print the basic record of the given IMDb ids and, for episodes, of their series."""

import gzip
import sys
from pathlib import Path

IMDB = Path("/Users/jose/analyses/film_and_genetics/cache/imdb")
wanted = set(sys.argv[1:])

parents = {}
with gzip.open(IMDB / "title.episode.tsv.gz", "rt") as handle:
    for line in handle:
        fields = line.rstrip("\n").split("\t")
        if fields[0] in wanted:
            parents[fields[0]] = fields[1:]

need = wanted | {fields[0] for fields in parents.values()}
basics = {}
with gzip.open(IMDB / "title.basics.tsv.gz", "rt") as handle:
    for line in handle:
        key = line[: line.index("\t")]
        if key in need:
            basics[key] = line.rstrip("\n").replace("\t", " | ")

for key in sys.argv[1:]:
    print(basics.get(key))
    if key in parents:
        print("    in", parents[key][1:], basics.get(parents[key][0]))
