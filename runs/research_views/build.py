"""Draws the pilot's works, makes the packets, batches and prompts (private/plan.md). Launches nothing and copies no coding. Run once: uv run runs/research_views/build.py"""
import csv
import gzip
import json
import random
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = HERE / "pilot"
TOP = "runs/research_views"
SEED = 20261250
MAX_KB = 420
WHAT = {
    "genetic": "seeking to find something out about heredity or genes, by study, observation, test or experiment",
    "medical": "medical research: seeking the cause of an illness or a remedy for it, and trying remedies",
    "mind": "studies and experiments on the mind",
    "any": "any seeking to find something out in the story: by study, exploration, observation, test or experiment",
}
SET_B = {"tt0386741": "genetic", "tt1920846": "genetic", "tt0050718": "any", "tt0113682": "any", "tt0058468": "any", "tt2903538": "genetic", "tt8908432": "genetic", "tt0063442": "any"}
PLAN = {"genetic": 2, "medical": 1, "mind": 1}


def rows(p):
    with (ROOT / p).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def draw():
    held = {r["imdb_id"] for f in ("sample.csv", "sample_psych.csv") for r in rows(f"runs/portrayals/private/{f}")}
    cases = [r for r in rows("runs/explore/why_research_negative/cases.csv") if r["no_act"] == "no" and r["imdb_id"] not in held | set(SET_B)]
    chance, out = random.Random(SEED), {}
    for field, n in PLAN.items():
        for value in ("negative", "mixed", "neutral", "positive"):
            pool = sorted({r["imdb_id"] for r in cases if r["portrayal"] == value and ("mind" if r["field"].startswith("psych") else r["field"]) == field} - set(out))
            assert len(pool) >= n, (field, value, len(pool))
            out |= dict.fromkeys(chance.sample(pool, n), field)
    return out


def make_packet(i, field, title, medium):
    if (ROOT / f"works/dossiers/{i}.enrichment.md").exists():
        source = ROOT / "works/dossiers"
    else:
        run = json.loads((ROOT / f"runs/shared/codings/{i}/meta.json").read_text(encoding="utf-8"))["run"]
        source = ROOT / run / "dossiers"
        if not (source / f"{i}.enrichment.md").exists():
            source = next(p.parent for p in sorted((ROOT / "runs/shared").glob(f"run_*/dossiers/{i}.enrichment.md")))
    out = RUN / "packets" / i
    out.mkdir(parents=True)
    shutil.copy(source / f"{i}.md", out / "summary.md")
    shutil.copy(source / f"{i}.enrichment.md", out / "enrichment.md")
    for e in sorted(set(re.findall(r"tt\d{7,8}", (out / "enrichment.md").read_text(encoding="utf-8"))) - {i}):
        if (p := source / "episodes" / f"{e}.md").exists():
            (out / "episodes").mkdir(exist_ok=True)
            shutil.copy(p, out / "episodes" / p.name)
    text = ROOT / f"cache/opus/texts/{i}.txt.gz"
    full = medium != "series" and text.exists()
    if full:
        with gzip.open(text, "rt", encoding="utf-8") as h:
            (out / "dialogue.txt").write_text(h.read(), encoding="utf-8")
    (out / "about.json").write_text(json.dumps({"imdb_id": i, "title": title, "research": WHAT[field], "full_dialogue": "yes" if full else "no: only the lines quoted in the other files"}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return sum(p.stat().st_size for p in out.rglob("*") if p.is_file()) / 1000


def make_agents(stage, sheet, ids, size, title):
    batches = []
    for i in ids:
        for b in batches:
            if sum(size[x] for x in b) + size[i] <= MAX_KB:
                b.append(i)
                break
        else:
            batches.append([i])
    template = (HERE / "prompt.md").read_text(encoding="utf-8")
    (RUN / "rendered" / stage.split("-")[0]).mkdir(parents=True, exist_ok=True)
    for n, b in enumerate(batches, 1):
        agent = f"{stage}-b{n:02d}"
        (RUN / "coders" / agent / "scratch").mkdir(parents=True)
        text = "".join(f"- {i} {title[i]}: `{TOP}/pilot/packets/{i}/`\n" for i in b)
        (RUN / "coders" / agent / "works.md").write_text(text, encoding="utf-8")
        t = template
        for k, v in (("{AGENT}", agent), ("{RUN}", f"{TOP}/pilot"), ("{SHEET}", f"{TOP}/{sheet}"), ("{TOP}", TOP), ("{WORKS}", text)):
            t = t.replace(k, v)
        (RUN / "rendered" / stage.split("-")[0] / f"{agent}.md").write_text(t, encoding="utf-8")
    return len(batches)


def main():
    assert not RUN.exists(), "already built"
    fields = draw() | SET_B
    assert len(fields) == 24
    known = {r["imdb_id"]: r for r in rows("runs/explore/why_research_negative/cases.csv")}
    title, medium = {}, {}
    for i in fields:
        base = "works/codings" if (ROOT / f"works/codings/{i}/facts.json").exists() else "runs/shared/codings"
        title[i] = json.loads((ROOT / base / i / "facts.json").read_text(encoding="utf-8"))["title"]
        medium[i] = known[i]["medium"] if i in known else "film"
    size = {i: make_packet(i, f, title[i], medium[i]) for i, f in fields.items()}
    chance = random.Random(SEED + 1)
    for stage, sheet in (("reasons-c1", "sheet_reasons_1.md"), ("reasons-c2", "sheet_reasons_2.md"), ("events-c1", "sheet_events.md")):
        ids = sorted(fields)
        chance.shuffle(ids)
        print(stage, "readers", make_agents(stage, sheet, ids, size, title))
    with (HERE / "private/works.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(("imdb_id", "title", "field", "set", "medium", "kb"))
        w.writerows((i, title[i], f, "B" if i in SET_B else "A", medium[i], round(size[i])) for i, f in fields.items())
    (RUN / "launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    print("kB", round(sum(size.values())), "largest", sorted(((round(s), title[i]) for i, s in size.items()), reverse=True)[:5])


if __name__ == "__main__":
    main()
