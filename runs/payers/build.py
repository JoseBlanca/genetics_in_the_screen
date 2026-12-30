"""Packets, batches and prompts of the blind reading (private/plan.md). Launches nothing and copies no portrayal. Run: uv run runs/payers/build.py"""
import csv
import json
import random
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = HERE / "main"
SEED = 20261242
MAX_KB, MAX_WORKS = 450, 7


def main():
    assert not RUN.exists(), "already built"
    with (ROOT / "runs/explore/treatment_outcomes/cases.csv").open(encoding="utf-8") as h:
        ids = sorted(r["imdb_id"] for r in csv.DictReader(h))
    acts = {}
    with (ROOT / "runs/explore/treatment_outcomes/acts.csv").open(encoding="utf-8") as h:
        for r in csv.DictReader(h):
            if r["field"] == "genetics":
                acts.setdefault(r["imdb_id"], []).append(int(r["order"]))
    with (ROOT / "results/why_they_fear_us/v1/inputs/codings/works.csv").open(encoding="utf-8") as h:
        title = {r["imdb_id"]: f"{r['title']} ({r['year']})" for r in csv.DictReader(h)}
    assert len(ids) == 39
    size = {}
    for i in ids:
        src = next(p for r in ("main", "round2", "pilot") if (p := ROOT / f"runs/therapy/{r}/packets/{i}").exists())
        out = RUN / "packets" / i
        shutil.copytree(src, out)
        (out / "treatment_acts.json").write_text(json.dumps({"title": title[i], "treatment_acts": sorted(acts[i])}, ensure_ascii=False) + "\n", encoding="utf-8")
        assert {p.name for p in out.iterdir()} <= {"summary.md", "enrichment.md", "facts.json", "episodes", "treatment_acts.json"}, i
        size[i] = sum(p.stat().st_size for p in out.rglob("*") if p.is_file()) / 1000
    random.Random(SEED).shuffle(ids)
    batches = []
    for i in ids:
        for b in batches:
            if len(b) < MAX_WORKS and sum(size[x] for x in b) + size[i] <= MAX_KB:
                b.append(i)
                break
        else:
            batches.append([i])
    named = {f"b{n:02d}": b for n, b in enumerate(batches, 1)}
    (RUN / "rendered/payers").mkdir(parents=True)
    template = (HERE / "prompt.md").read_text(encoding="utf-8")
    for b, x in named.items():
        agent = f"payers-{b}"
        (RUN / "coders" / agent / "scratch").mkdir(parents=True)
        text = "".join(f"- {i} {title[i]}: `runs/payers/main/packets/{i}/`\n" for i in x)
        (RUN / "coders" / agent / "works.md").write_text(text, encoding="utf-8")
        t = template
        for k, v in (("{AGENT}", agent), ("{RUN}", "runs/payers/main"), ("{SHEET}", "runs/payers/sheet.md"), ("{CHECK}", "runs/payers/check.py"), ("{WORKS}", text)):
            t = t.replace(k, v)
        (RUN / "rendered/payers" / f"{agent}.md").write_text(t, encoding="utf-8")
    (RUN / "batches.json").write_text(json.dumps(named, indent=1) + "\n", encoding="utf-8")
    (RUN / "launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    print({b: (len(x), round(sum(size[i] for i in x))) for b, x in named.items()}, round(sum(size.values())), "kB")


if __name__ == "__main__":
    main()
