"""Packets, batches and prompts of the pilot (private/plan.md). Launches nothing.
Run: uv run runs/treatments/build.py facts, and when that pass is checked, uv run runs/treatments/build.py view"""
import csv
import json
import random
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = HERE / "pilot"
R006 = ROOT / "runs/explore/comparable_care"
sys.path.append(str(R006))
SEED, WORKS_PER_BATCH = 20261253, 6
ACT = ("order", "agents", "agency", "act", "technique", "technique_care", "technique_mind", "evidence", "caused_by", "purpose", "backstory", "by_omission", "revealed_late", "instigator")
WHO = ("id", "name", "kind", "collectivity", "life_stage", "mind", "expertise", "profession", "affiliation", "narrative_role")


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def packet(field, i, w):
    out, f = RUN / "packets" / i, w["facts"]
    out.mkdir(parents=True)
    acts = [{k: a[k] for k in ACT if k in a} | {"patients": [{"id": p["id"], "role": p["role"]} for p in a["patients"]], "evidence_extra": [e["quote"] for e in a.get("evidence_extra", [])]} for a in f["actions"]]
    write(out / "acts.json", {"title": f["title"], "treatment_acts": sorted(w["orders"]), "participants": [{k: p[k] for k in WHO if k in p} for p in f["participants"]], "acts": acts})
    if field == "genetics":
        old = ROOT / "runs/therapy/main/packets" / i
        for name in ("summary.md", "enrichment.md"):
            shutil.copy(old / name, out / name)
        if (old / "episodes").exists():
            shutil.copytree(old / "episodes", out / "episodes")
        return
    dossiers = ROOT / json.loads((ROOT / f"runs/shared/codings/{i}/meta.json").read_text(encoding="utf-8"))["run"] / "dossiers"
    shutil.copy(dossiers / f"{i}.md", out / "summary.md")
    shutil.copy(dossiers / f"{i}.enrichment.md", out / "enrichment.md")
    for e in sorted(set(re.findall(r"tt\d{7,8}", (out / "enrichment.md").read_text(encoding="utf-8"))) - {i}):
        if (p := dossiers / "episodes" / f"{e}.md").exists():
            (out / "episodes").mkdir(exist_ok=True)
            shutil.copy(p, out / "episodes" / p.name)


def render(stage, batches, title):
    (RUN / "rendered" / stage).mkdir(parents=True)
    template = (HERE / "prompt.md").read_text(encoding="utf-8")
    listed = ", `treatments.json` (the treatments to judge)" if stage == "view" else ""
    for b, ids in batches.items():
        for c, order in (("c1", ids), ("c2", ids[::-1])):
            agent = f"{stage}-{b}-{c}"
            (RUN / "coders" / agent / "scratch").mkdir(parents=True)
            text = "".join(f"- {i} {title[i]}: `runs/treatments/pilot/packets/{i}/`\n" for i in order)
            (RUN / "coders" / agent / "works.md").write_text(text, encoding="utf-8")
            t = template
            for k, v in (("{AGENT}", agent), ("{RUN}", "runs/treatments/pilot"), ("{SHEET}", f"runs/treatments/sheet_{stage}.md"), ("{CHECK}", "runs/treatments/check.py"), ("{LIST}", listed), ("{WORKS}", text)):
                t = t.replace(k, v)
            (RUN / "rendered" / stage / f"{agent}.md").write_text(t, encoding="utf-8")


def build_facts():
    from common import works  # Only here: it reads every settled coding.

    if RUN.exists():
        sys.exit("already built")
    with (R006 / "pilot/sample.csv").open(encoding="utf-8") as h:
        sample = [(r["field"], r["imdb_id"], r["title"]) for r in csv.DictReader(h)]
    ws = works()
    for f, i, _ in sample:
        packet(f, i, ws[f, i])
    random.Random(SEED).shuffle(sample)
    ids = [i for _, i, _ in sample]
    batches = {f"b{n // WORKS_PER_BATCH + 1:02d}": ids[n:n + WORKS_PER_BATCH] for n in range(0, len(ids), WORKS_PER_BATCH)}
    render("facts", batches, {i: t for _, i, t in sample})
    write(RUN / "batches.json", {"batches": batches, "titles": {i: t for _, i, t in sample}})
    (RUN / "launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    print(len(ids), "works", {b: len(x) for b, x in batches.items()}, round(sum(p.stat().st_size for p in (RUN / "packets").rglob("*") if p.is_file()) / 1000), "kB per coder pass")


def build_view():
    d = json.loads((RUN / "batches.json").read_text(encoding="utf-8"))
    ids = sorted(i for b in d["batches"].values() for i in b)
    random.Random(SEED + 1).shuffle(ids)
    source, empty = {}, set()
    for n, i in enumerate(ids):
        for c in ("12", "21")[n % 2]:  # The other coder's list when the first one lists nothing.
            [path] = RUN.glob(f"coders/facts-b*-c{c}/{i}.json")
            listed = json.loads(path.read_text(encoding="utf-8"))["treatments"]
            if listed:
                write(RUN / "packets" / i / "treatments.json", [{k: t[k] for k in ("id", "remedy", "recipients", "orders")} for t in listed])
                source[i] = f"c{c}"
                break
        else:
            empty.add(i)
    write(HERE / "private/view_lists.json", {"source": source, "no_treatment": sorted(empty)})
    render("view", {b: [i for i in x if i not in empty] for b, x in d["batches"].items()}, d["titles"])
    print("lists from", source, "| without treatment", empty)


if __name__ == "__main__":
    {"facts": build_facts, "view": build_view}[sys.argv[1]]()
