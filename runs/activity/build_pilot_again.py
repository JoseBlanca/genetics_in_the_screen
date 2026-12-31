"""Adds the pilot's 30 works to the run as batches p01-p05, to be coded again by headless coders.
Run once, after build.py: uv run runs/activity/build_pilot_again.py"""
import csv, json, random, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; RUN = ROOT/"runs/activity/main"; OLD = ROOT/"runs/activity_pilot/packets"
MAX_KB, MAX_WORKS, SEED = 660, 6, 20261230
with (ROOT/"runs/explore/research_vs_application/pilot_works.csv").open(encoding="utf-8") as h:
    title = {r["imdb_id"]: f'{r["title"]} ({r["year"]})' for r in csv.DictReader(h)}
named = json.loads((RUN/"batches.json").read_text())
assert len(title) == 30 and not any(b.startswith("p") for b in named) and not title.keys() & {i for w in named.values() for i in w}
size = {i: sum(f.stat().st_size for f in (OLD/i).rglob("*") if f.is_file())/1000 for i in title}
rng = random.Random(SEED); ids = sorted(title)
while True:  # draw again until no batch is too big
    rng.shuffle(ids); parts = [ids[n:n+MAX_WORKS] for n in range(0, 30, MAX_WORKS)]
    if all(sum(size[i] for i in p) <= MAX_KB for p in parts): break
template = (ROOT/"runs/activity/prompt.md").read_text(encoding="utf-8")
for i in ids: shutil.copytree(OLD/i, RUN/"packets"/i)
for n, w in enumerate(parts, 1):
    b = f"p{n:02d}"; named[b] = w
    for c, order in (("c1", w), ("c2", w[::-1])):
        agent = f"activity-{b}-{c}"; (RUN/"coders"/agent/"scratch").mkdir(parents=True)
        works = "".join(f"- {i} {title[i]}: `runs/activity/main/packets/{i}/`\n" for i in order)
        (RUN/"coders"/agent/"works.md").write_text(works, encoding="utf-8")
        (RUN/"rendered/activity"/f"{agent}.md").write_text(template.replace("{AGENT}", agent).replace("{WORKS}", works), encoding="utf-8")
    print(b, round(sum(size[i] for i in w)), "kB", [title[i] for i in w])
tmp = RUN/"batches.json.new"; tmp.write_text(json.dumps(named, indent=1)+"\n", encoding="utf-8"); tmp.replace(RUN/"batches.json")
