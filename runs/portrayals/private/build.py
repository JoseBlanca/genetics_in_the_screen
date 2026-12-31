"""Packets, batches and prompts of one round. Launches nothing. Run: uv run runs/portrayals/private/build.py pilot|main|psych
Every coder gets units of several fields in random order, never two units of one work, and the second coder of a batch the reverse order."""
import csv, json, random, re, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; BASE = HERE.parent; ROOT = HERE.parents[2]
MAX_KB, MAX_UNITS, SEED = 600, 8, 20261231
ACT = ("order","agents","agency","act","patients","evidence","evidence_extra","caused_by","purpose","motive","success","beneficiary","experimental","backstory","by_omission","revealed_late","instigator","stance")
WHO = ("id","name","kind","collectivity","expertise","affiliation","narrative_role","story_end")
ROUNDS = {"pilot": {"pilot"}, "main": {"field","pair"}, "psych": {"psych"}}
sample = [r for n in ("sample.csv","sample_psych.csv") if (HERE/n).exists() for r in csv.DictReader((HERE/n).open(encoding="utf-8"))]
v1 = {}
for r in csv.DictReader((ROOT/"results/why_they_fear_us/v1/inputs/codings/actions.csv").open(encoding="utf-8")):
    if r["genetic"] == "yes": v1.setdefault(r["imdb_id"], set()).add(int(r["order"]))
def packet(r, out):
    i, field = r["imdb_id"], r["unit"].split("-")[1]; old = r["field"] == "genetics"
    if old: facts, dossiers = ROOT/f"works/codings/{i}/facts.json", ROOT/"works/dossiers"
    else: facts, dossiers = ROOT/f"runs/shared/codings/{i}/facts.json", ROOT/r["coded_in"]/"dossiers"
    if not (dossiers/f"{i}.enrichment.md").exists(): dossiers = next(p.parent for p in sorted((ROOT/"runs/shared").glob(f"run_*/dossiers/{i}.enrichment.md")))
    f = json.loads(facts.read_text(encoding="utf-8")); out.mkdir(parents=True)
    mine = sorted(v1[i] if old else (a["order"] for a in f["actions"] if field in a["field"])); assert mine, r["unit"]
    assert set(mine) <= {a["order"] for a in f["actions"]}
    acts = {"title": f["title"], "activity": field, "activity_acts": mine, "participants": [{k: p[k] for k in WHO if k in p} for p in f["participants"]], "acts": [{k: a[k] for k in ACT if k in a} for a in f["actions"]]}
    (out/"acts.json").write_text(json.dumps(acts, ensure_ascii=False, indent=1)+"\n", encoding="utf-8")
    shutil.copy(dossiers/f"{i}.md", out/"summary.md"); shutil.copy(dossiers/f"{i}.enrichment.md", out/"enrichment.md")
    for e in sorted(set(re.findall(r"tt\d{7,8}", (out/"enrichment.md").read_text(encoding="utf-8")))):
        if e != i and (p := dossiers/"episodes"/f"{e}.md").exists(): (out/"episodes").mkdir(exist_ok=True); shutil.copy(p, out/"episodes"/p.name)
    return sum(p.stat().st_size for p in out.rglob("*") if p.is_file())/1000
def batches(units, size, rng):
    units = units[:]; rng.shuffle(units); out = []
    for u in units:
        for b in out:
            if len(b) < MAX_UNITS and sum(size[x["unit"]] for x in b)+size[u["unit"]] <= MAX_KB and u["imdb_id"] not in {x["imdb_id"] for x in b}: b.append(u); break
        else: out.append([u])
    return out
def render(run, agent, sheet, units, template):
    d = BASE/run/"coders"/agent; (d/"scratch").mkdir(parents=True)
    text = "".join(f"- `{u['unit']}`: {u['title']}, activity `{u['unit'].split('-')[1]}`; packet `runs/portrayals/{run}/packets/{u['unit']}/`\n" for u in units)
    (d/"units.md").write_text(text, encoding="utf-8"); t = (BASE/template).read_text(encoding="utf-8")
    for k, v in (("{AGENT}", agent), ("{RUN}", f"runs/portrayals/{run}"), ("{SHEET}", sheet), ("{UNITS}", text)): t = t.replace(k, v)
    p = BASE/run/"rendered/judge"/f"{agent}.md"; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t, encoding="utf-8")
if __name__ == "__main__":
    run = sys.argv[1]; assert run in ROUNDS; assert not list((BASE/run).glob("coders/*/tt*.json")), "has answers: do not rebuild"
    if (BASE/run).exists(): shutil.rmtree(BASE/run)
    mine = [r for r in sample if r["part"] in ROUNDS[run]]; size = {r["unit"]: packet(r, BASE/run/"packets"/r["unit"]) for r in mine}
    rng = random.Random(SEED); named = {}
    for arm, units in (("a", mine), ("b", [r for r in mine if r["repeat"] == "yes"])):
        for n, b in enumerate(batches(units, size, rng), 1):
            named[f"{arm}-b{n:02d}"] = [u["unit"] for u in b]
            for c, order in (("c1", b), ("c2", b[::-1])): render(run, f"{arm}-b{n:02d}-{c}", f"sheet_{arm}.md", order, "prompt.md")
    (BASE/run/"batches.json").write_text(json.dumps(named, indent=1)+"\n", encoding="utf-8")
    for k, b in named.items(): print(k, len(b), round(sum(size[u] for u in b)), "kB")
    print(2*len(named), "coders")
