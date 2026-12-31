"""The settled answers of the pilot: the third reader's where there was one, else the coders' common one (its text is the first coder's).
Writes runs/explore/genetic_therapy/pilot_settled.csv. Run: uv run runs/therapy/settle.py"""
import csv, json
from pathlib import Path
HERE = Path(__file__).resolve().parent; RUN = HERE/"pilot"; OUT = HERE.parents[1]/"runs/explore/genetic_therapy"
def rows(p):
    with p.open(encoding="utf-8") as h: return list(csv.DictReader(h))
title = {r["imdb_id"]: r["title"] for r in rows(OUT/"pilot_works.csv")}; out = []
adj = {p.stem: p for p in RUN.glob("coders/therapy-adj*/tt*.json") if ".coder" not in p.name}
for r in rows(RUN/"compare.csv"):
    i = r["imdb_id"]; third = r["differ"] != "none"; x = json.loads((adj[i] if third else RUN/f"coders/therapy-{r['batch']}-c1/{i}.json").read_text(encoding="utf-8")); t = x["therapy"]
    out.append((i, title[i], t["value"], t["without_unblamed_harm"], t["result"], x["other"]["value"], "|".join(k for k, v in x["health_acts"].items() if v), "third reader" if third else "agreed", t["reason"], x["other"]["reason"]))
assert len(out) == len(title) == 13
with (OUT/"pilot_settled.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(("imdb_id","title","therapy","without_unblamed_harm","result","other","kinds","how","reason_therapy","reason_other")); w.writerows(out)
for o in out: print(o[1:8])
