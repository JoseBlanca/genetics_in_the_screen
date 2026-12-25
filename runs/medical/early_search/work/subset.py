"""Scratch: one pass over the IMDb tables -> pre1990.tsv (title rows before 1990) and
episodes_pre1990.tsv (episode id, series id, season, number, year, title, series title)."""
import gzip
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
rows = dict()
with gzip.open(ROOT / "cache/imdb/title.basics.tsv.gz", "rt", encoding="utf-8") as f, \
        open(HERE / "pre1990.tsv", "w", encoding="utf-8") as out:
    next(f)
    for line in f:
        c = line.rstrip("\n").split("\t")
        if c[5].isdigit() and int(c[5]) < 1990:
            out.write(line)
            rows[c[0]] = (c[2], c[5])
with gzip.open(ROOT / "cache/imdb/title.episode.tsv.gz", "rt", encoding="utf-8") as f, \
        open(HERE / "episodes_pre1990.tsv", "w", encoding="utf-8") as out:
    next(f)
    for line in f:
        ep, series, season, number = line.rstrip("\n").split("\t")
        if ep in rows:
            title, year = rows[ep]
            out.write("\t".join([ep, series, season, number, year, title,
                                 rows.get(series, ("unknown", ""))[0]]) + "\n")
print(len(rows), "titles before 1990")
