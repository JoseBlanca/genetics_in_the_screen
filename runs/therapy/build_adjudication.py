"""Prompts for the works whose coders differ and that no third reader has yet. Launches nothing; prints the new agents.
Run after agree.py: uv run runs/therapy/build_adjudication.py"""
import csv, os, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent; NAME = os.environ.get("THERAPY_RUN", "pilot"); RUN = HERE/NAME; MAX_KB, MAX_WORKS = 450, 5
def rows(p):
    with p.open(encoding="utf-8") as h: return list(csv.DictReader(h))
title = {r["imdb_id"]: r["title"] for r in rows(HERE.parents[1]/"results/why_they_fear_us/v1/inputs/codings/works.csv")}
old = sorted((RUN/"coders").glob("therapy-adj*")); given = {p.name.split(".")[0] for d in old for p in d.glob("*.coder1.json")}
todo = {r["imdb_id"]: r["batch"] for r in rows(RUN/"compare.csv") if r["differ"] != "none" and r["imdb_id"] not in given}
size = {i: sum(f.stat().st_size for f in (RUN/"packets"/i).rglob("*") if f.is_file())/1000 for i in todo}; parts = []
for i in todo:
    for p in parts:
        if len(p) < MAX_WORKS and sum(size[x] for x in p)+size[i] <= MAX_KB: p.append(i); break
    else: parts.append([i])
template = (HERE/"prompt_adjudicator.md").read_text(encoding="utf-8").replace("runs/therapy/pilot", f"runs/therapy/{NAME}")
for n, p in enumerate(parts, len(old)+1):
    agent = f"therapy-adj{n:02d}"; d = RUN/"coders"/agent; (d/"scratch").mkdir(parents=True)
    works = "".join(f"- {i} {title[i]}: `runs/therapy/{NAME}/packets/{i}/`\n" for i in p); (d/"works.md").write_text(works, encoding="utf-8")
    for i in p:
        for c in "12": shutil.copy(RUN/f"coders/therapy-{todo[i]}-c{c}/{i}.json", d/f"{i}.coder{c}.json")
    (RUN/"rendered/therapy"/f"{agent}.md").write_text(template.replace("{AGENT}", agent).replace("{WORKS}", works), encoding="utf-8"); print(agent)
