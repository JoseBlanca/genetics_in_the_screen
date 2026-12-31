"""The three pilot works that the curator's new rules touch, for two new coders (approved 2026-12-29). Launches nothing.
Run: uv run runs/therapy/build_again.py"""
import csv, json, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent; RUN = HERE/"round2"; WORKS = ["tt0948470", "tt0663234", "tt5957644"]
with (HERE.parents[1]/"runs/explore/genetic_therapy/pilot_works.csv").open(encoding="utf-8") as h: title = {r["imdb_id"]: r["title"] for r in csv.DictReader(h)}
RUN.mkdir(); (RUN/"rendered/therapy").mkdir(parents=True)
for i in WORKS: shutil.copytree(HERE/"pilot/packets"/i, RUN/"packets"/i)
(RUN/"batches.json").write_text(json.dumps({"r01": WORKS})+"\n", encoding="utf-8")
(RUN/"launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
template = (HERE/"prompt.md").read_text(encoding="utf-8").replace("runs/therapy/pilot", "runs/therapy/round2")
for c, order in (("c1", WORKS), ("c2", WORKS[::-1])):
    agent = f"therapy-r01-{c}"; (RUN/"coders"/agent/"scratch").mkdir(parents=True); works = "".join(f"- {i} {title[i]}: `runs/therapy/round2/packets/{i}/`\n" for i in order)
    (RUN/"coders"/agent/"works.md").write_text(works, encoding="utf-8"); (RUN/"rendered/therapy"/f"{agent}.md").write_text(template.replace("{AGENT}", agent).replace("{WORKS}", works), encoding="utf-8")
