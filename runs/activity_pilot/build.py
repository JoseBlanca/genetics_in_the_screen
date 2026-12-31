"""Packets and batches for the coders, from the pilot's list of works. Run: uv run runs/activity_pilot/build.py"""
import csv, json, random, re, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader((ROOT/"runs/explore/research_vs_application/pilot_works.csv").open(encoding="utf-8")))
ids = [r["imdb_id"] for r in rows]; title = {r["imdb_id"]: f'{r["title"]} ({r["year"]})' for r in rows}
for i in ids:
    out = HERE/"packets"/i; out.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT/f"works/dossiers/{i}.md", out/"summary.md")
    enr = ROOT/f"works/dossiers/{i}.enrichment.md"; shutil.copy(enr, out/"enrichment.md")
    shutil.copy(ROOT/f"works/codings/{i}/facts.json", out/"facts.json")
    for e in sorted(set(re.findall(r"tt\d{7,8}", enr.read_text(encoding="utf-8")))):
        ep = ROOT/f"works/dossiers/episodes/{e}.md"
        if ep.exists(): (out/"episodes").mkdir(exist_ok=True); shutil.copy(ep, out/"episodes"/ep.name)
random.Random(7).shuffle(ids)
a, b = ids.index("tt2758950"), ids.index("tt1509125")  # two long series fell in one batch
ids[a], ids[b] = ids[b], ids[a]
batches = {f"b{n//6+1}": ids[n:n+6] for n in range(0, len(ids), 6)}
(HERE/"batches.json").write_text(json.dumps(batches, indent=1)+"\n", encoding="utf-8")
for b, w in batches.items():
    for c, order in (("c1", w), ("c2", w[::-1])):
        d = HERE/"coders"/f"{b}-{c}"; d.mkdir(parents=True, exist_ok=True)
        (d/"works.md").write_text("".join(f"- {i} {title[i]}: `runs/activity_pilot/packets/{i}/`\n" for i in order), encoding="utf-8")
    print(b, [title[i] for i in w], sum(f.stat().st_size for i in w for f in (HERE/"packets"/i).rglob("*") if f.is_file())//1000, "kB")
