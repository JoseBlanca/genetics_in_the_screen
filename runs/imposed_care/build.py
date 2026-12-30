"""Packets, batches and prompts of the pilot (private/plan.md). Launches nothing and reads no portrayal: of the splits only whether a kind is shown.
Run: uv run runs/imposed_care/build.py"""
import csv
import json
import random
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = HERE / "pilot"
SEED = 20261241
PER_GROUP = 2
MAX_KB, MAX_WORKS = 450, 6
AGAINST = {"deceived", "unaware", "coerced", "proxy_deceived", "no_one"}
SPLITS = {"psychiatry": "psychiatric", "psychology": "psychological"}
ACT = ("order", "agents", "agency", "act", "technique_mind", "patients", "evidence", "evidence_extra", "caused_by", "purpose", "motive", "beneficiary", "experimental", "backstory", "by_omission", "revealed_late", "instigator")
WHO = ("id", "name", "kind", "collectivity", "expertise", "profession", "affiliation", "narrative_role", "story_end")


def facts(i):
    return json.loads((ROOT / f"runs/shared/codings/{i}/facts.json").read_text(encoding="utf-8"))


def groups(field):
    with (ROOT / f"runs/{field}_split/private/results/settled.csv").open(encoding="utf-8") as h:
        settled = list(csv.DictReader(h))
    out = {"overridden": [], "deceived, unaware or coerced": [], "no force in the facts": [], "plain care only": []}
    for r in settled:
        shown = {k: r[k] != "not_shown" for k in ("care", "imposed_care")}
        if not any(shown.values()):
            continue
        by = {a["order"]: a for a in facts(r["imdb_id"])["actions"]}
        orders = [] if r["acts_imposed_care"] == "none" else [int(o) for o in r["acts_imposed_care"].split("|")]
        seen = {p["consent"] for o in orders for p in by[o]["patients"] if p["role"] in ("affected", "source")}
        g = "plain care only" if not shown["imposed_care"] else "overridden" if "overridden" in seen else "deceived, unaware or coerced" if seen & AGAINST else "no force in the facts"
        out[g].append({"imdb_id": r["imdb_id"], "title": r["title"], "year": r["year"], "field": field, "group": g})
    return out, {r["imdb_id"] for r in settled}


def packet(w):
    i, out = w["imdb_id"], RUN / "packets" / w["imdb_id"]
    f = facts(i)
    meta = json.loads((ROOT / f"runs/shared/codings/{i}/meta.json").read_text(encoding="utf-8"))
    dossiers = ROOT / meta["run"] / "dossiers"
    mine = sorted(a["order"] for a in f["actions"] if SPLITS[w["field"]] in a["field"])
    assert mine, i
    out.mkdir(parents=True)
    acts = [{k: a[k] for k in ACT if k in a} | {"patients": [{"id": p["id"], "role": p["role"], "outcomes": p["outcomes"]} for p in a["patients"]], "evidence_extra": [e["quote"] for e in a.get("evidence_extra", [])]} for a in f["actions"]]
    d = {"title": f["title"], "activity_acts": mine, "participants": [{k: p[k] for k in WHO if k in p} for p in f["participants"]], "acts": acts}
    (out / "acts.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    shutil.copy(dossiers / f"{i}.md", out / "summary.md")
    shutil.copy(dossiers / f"{i}.enrichment.md", out / "enrichment.md")
    for e in sorted(set(re.findall(r"tt\d{7,8}", (out / "enrichment.md").read_text(encoding="utf-8"))) - {i}):
        if (p := dossiers / "episodes" / f"{e}.md").exists():
            (out / "episodes").mkdir(exist_ok=True)
            shutil.copy(p, out / "episodes" / p.name)
    return len(mine), sum(p.stat().st_size for p in out.rglob("*") if p.is_file()) / 1000


def main():
    assert not RUN.exists(), "already built"
    form = set(re.findall(r"tt\d+", (ROOT / "runs/portrayals/private/human_key.json").read_text(encoding="utf-8")))
    assert form
    found = {f: groups(f) for f in SPLITS}
    both = found["psychiatry"][1] & found["psychology"][1]
    rng, works = random.Random(SEED), []
    for f, (g, _) in found.items():
        for name, ws in g.items():
            pool = sorted((w for w in ws if w["imdb_id"] not in form | both), key=lambda w: w["imdb_id"])
            print(f, name, len(ws), "eligible", len(pool))
            works += rng.sample(pool, PER_GROUP)
    rng.shuffle(works)
    size, n_acts = {}, {}
    for w in works:
        n_acts[w["imdb_id"]], size[w["imdb_id"]] = packet(w)
    title = {w["imdb_id"]: f"{w['title']} ({w['year']})" for w in works}
    batches = []
    for i in title:
        for b in batches:
            if len(b) < MAX_WORKS and sum(size[x] for x in b) + size[i] <= MAX_KB:
                b.append(i)
                break
        else:
            batches.append([i])
    (RUN / "rendered/care").mkdir(parents=True)
    named = {f"b{n:02d}": b for n, b in enumerate(batches, 1)}
    template = (HERE / "prompt.md").read_text(encoding="utf-8")
    for b, ids in named.items():
        for p in ("facts", "view"):
            for c, order in (("c1", ids), ("c2", ids[::-1])):
                agent = f"{p}-{b}-{c}"
                (RUN / "coders" / agent / "scratch").mkdir(parents=True)
                text = "".join(f"- {i} {title[i]}: `runs/imposed_care/pilot/packets/{i}/`\n" for i in order)
                (RUN / "coders" / agent / "works.md").write_text(text, encoding="utf-8")
                t = template
                for k, v in (("{AGENT}", agent), ("{RUN}", "runs/imposed_care/pilot"), ("{SHEET}", f"runs/imposed_care/sheet_{p}.md"), ("{CHECK}", "runs/imposed_care/check.py"), ("{WORKS}", text)):
                    t = t.replace(k, v)
                (RUN / "rendered/care" / f"{agent}.md").write_text(t, encoding="utf-8")
    (RUN / "batches.json").write_text(json.dumps(named, indent=1) + "\n", encoding="utf-8")
    (RUN / "launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    with (HERE / "private/pilot_works.csv").open("w", encoding="utf-8", newline="") as h:
        q = csv.writer(h, lineterminator="\n")
        q.writerow(("imdb_id", "title", "year", "field", "group", "acts", "kB"))
        q.writerows((w["imdb_id"], w["title"], w["year"], w["field"], w["group"], n_acts[w["imdb_id"]], round(size[w["imdb_id"]])) for w in works)
    print(len(works), "works", sum(n_acts.values()), "acts", {b: len(x) for b, x in named.items()}, round(sum(size.values())), "kB per coder pass")


if __name__ == "__main__":
    main()
