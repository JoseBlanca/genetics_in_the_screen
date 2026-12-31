"""Packets, batches and prompts for the works with both activities that the pilot did not code.
Run: uv run runs/activity/build.py"""
import csv, json, random, re, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; RUN = ROOT/"runs/activity/main"
MAX_KB, MAX_WORKS, SEED = 550, 6, 20261229  # sizes guessed from the pilot: 659 kB took 250k tokens
def rows(p):
    with (ROOT/p).open(encoding="utf-8") as h: return list(csv.DictReader(h))
V1 = "results/why_they_fear_us/v1/inputs/"
cells = {}
for r in rows(V1+"harm_cells.csv"):
    if r["counted"] == "yes" and r["cell"].startswith("genetic"): cells.setdefault(r["imdb_id"], set()).add(r["cell"])
both = {i for i, c in cells.items() if len(c) == 2}
ids = sorted(both - {r["imdb_id"] for r in rows("runs/activity_pilot/settled.csv")})
assert (len(both), len(ids)) == (320, 291)
title = {r["imdb_id"]: f'{r["title"]} ({r["year"]})' for r in rows(V1+"codings/works.csv")}
size = {}
for i in ids:
    out = RUN/"packets"/i; out.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT/f"works/dossiers/{i}.md", out/"summary.md")
    enr = ROOT/f"works/dossiers/{i}.enrichment.md"; shutil.copy(enr, out/"enrichment.md")
    shutil.copy(ROOT/f"works/codings/{i}/facts.json", out/"facts.json")
    for e in sorted(set(re.findall(r"tt\d{7,8}", enr.read_text(encoding="utf-8")))):
        if (p := ROOT/f"works/dossiers/episodes/{e}.md").exists(): (out/"episodes").mkdir(exist_ok=True); shutil.copy(p, out/"episodes"/p.name)
    size[i] = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())/1000
random.Random(SEED).shuffle(ids)
batches = []
for i in ids:
    for b in batches:
        if len(b) < MAX_WORKS and sum(size[x] for x in b)+size[i] <= MAX_KB: b.append(i); break
    else: batches.append([i])
random.Random(SEED+1).shuffle(batches)  # the big works do not all come last
named = {f"b{n:02d}": b for n, b in enumerate(batches, 1)}
assert sorted(x for b in batches for x in b) == sorted(ids)
(RUN/"batches.json").write_text(json.dumps(named, indent=1)+"\n", encoding="utf-8")
template = (ROOT/"runs/activity/prompt.md").read_text(encoding="utf-8")
for b, w in named.items():
    for c, order in (("c1", w), ("c2", w[::-1])):
        agent = f"activity-{b}-{c}"; (RUN/"coders"/agent/"scratch").mkdir(parents=True, exist_ok=True)
        works = "".join(f"- {i} {title[i]}: `runs/activity/main/packets/{i}/`\n" for i in order)
        (RUN/"coders"/agent/"works.md").write_text(works, encoding="utf-8")
        (RUN/"rendered/activity"/f"{agent}.md").write_text(template.replace("{AGENT}", agent).replace("{WORKS}", works), encoding="utf-8")
print(len(ids), "works", len(named), "batches; largest kB", sorted(round(sum(size[i] for i in b)) for b in batches)[-6:])
