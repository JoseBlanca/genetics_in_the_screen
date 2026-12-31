"""Prompts for the works whose coders differ and that no adjudicator has yet. Prints the new agents.
Run: uv run runs/activity/build_adjudication.py"""
import csv, json, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; RUN = ROOT/"runs/activity/main"; MAX_KB, MAX_WORKS = 450, 5
def rows(p):
    with p.open(encoding="utf-8") as h: return list(csv.DictReader(h))
title = {r["imdb_id"]: f'{r["title"]} ({r["year"]})' for r in rows(ROOT/"results/why_they_fear_us/v1/inputs/codings/works.csv")}
old = sorted((RUN/"coders").glob("activity-adj*")); given = {p.name.split(".")[0] for d in old for p in d.glob("*.coder1.json")}
todo = {r["imdb_id"]: r["batch"] for r in rows(RUN/"compare.csv") if r["same"] == "no" and r["imdb_id"] not in given}
size = {i: sum(f.stat().st_size for f in (RUN/"packets"/i).rglob("*") if f.is_file())/1000 for i in todo}
parts = []
for i in todo:
    for p in parts:
        if len(p) < MAX_WORKS and sum(size[x] for x in p)+size[i] <= MAX_KB: p.append(i); break
    else: parts.append([i])
template = (ROOT/"runs/activity/prompt_adjudicator.md").read_text(encoding="utf-8")
for n, p in enumerate(parts, len(old)+1):
    agent = f"activity-adj{n:02d}"; d = RUN/"coders"/agent; (d/"scratch").mkdir(parents=True)
    works = "".join(f"- {i} {title[i]}: `runs/activity/main/packets/{i}/`\n" for i in p)
    (d/"works.md").write_text(works, encoding="utf-8")
    for i in p:
        for c in "12": shutil.copy(RUN/f"coders/activity-{todo[i]}-c{c}/{i}.json", d/f"{i}.coder{c}.json")
    (RUN/"rendered/activity"/f"{agent}.md").write_text(template.replace("{AGENT}", agent).replace("{WORKS}", works), encoding="utf-8")
    print(agent)
