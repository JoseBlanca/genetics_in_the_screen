"""IMDb titles whose name itself points to assisted reproduction -> work/imdb_titles.tsv"""
import csv, gzip, re
from pathlib import Path
R = Path(__file__).resolve().parents[4]; O = Path(__file__).resolve().parents[1] / "work"
rx = re.compile(r"\bsurroga|test[- ]tube|inseminat|insémina|inseminac|inseminaz|\bivf\b|in[- ]vitro|\bsperm|semen\b|\bembryo|egg don|donor egg|sperma|\bfertility|infertil|unfertil|retorten|leihm[uü]tter|befruchtung|mère porteuse|mères porteuses|éprouvette|provetta|fecondazion|utero in aff|barriga de alug|vientre de alq|madre de alq|madres de alq|probeta|artificial womb|provrör|reagensglas|reageerbuis|draagm|surrogat|суррогатн|代理母|人工授精|体外受精|代理出産|試験管ベビー|精子|不妊|taşıyıcı|tüp bebek|donor[- ](?:dad|baby|father|child)|donor 1|baby farm|womb for rent|rent[- ]a[- ]womb|womb to rent|designer bab|frozen egg|egg freez|made to order|babymaker|baby maker|baby factory|babyfabrik|insemin", re.I)
eps = {}
with gzip.open(R / "cache/imdb/title.episode.tsv.gz", "rt") as f:
    for r in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE): eps[r[0]] = r[1:]
rows, names = [], {}
with gzip.open(R / "cache/imdb/title.basics.tsv.gz", "rt") as f:
    for r in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
        if r[1] in ("tvSeries", "tvMiniSeries"): names[r[0]] = r[2]
        if r[1] in ("videoGame",) or r[4] == "1": continue
        if rx.search(r[2]) or rx.search(r[3]): rows.append(r)
with open(O / "imdb_titles.tsv", "w") as out:
    for r in rows:
        e = eps.get(r[0]); s = f"{names.get(e[0], e[0])} S{e[1]}E{e[2]}" if e else ""
        out.write("\t".join([r[0], r[1], r[2], r[3], r[5], r[8], s]) + "\n")
print(len(rows))
