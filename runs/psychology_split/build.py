"""Packets, batches and prompts of one round, two coders each. Launches nothing. Reads no portrayal.
Pilot: 10 works drawn at random within four groups of coded facts, so that every kind is likely to turn up.
Main: all the works, the pilot's again with the final sheet. Works of the human reading form are kept out of the pilot, because the pilot is discussed with the curator.
Writes private/<round>_works.csv, kept away from the coders. Run: uv run runs/psychology_split/build.py pilot|main"""

import csv
import json
import random
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MAX_KB, MAX_WORKS = 450, 5  # per coder; as in the therapy run
SEED = 20261240
PER_GROUP = {"experiment": 3, "other ends": 3, "without consent, no other end": 2, "none of these": 2}
AGAINST = {"overridden", "deceived", "unaware", "coerced", "proxy_deceived"}
OTHER_ENDS = {"control", "reform", "punish", "acquire", "evade", "weapon"}
OUT_OF_SCOPE = {"tt0257106", "tt6101820"}  # both checkers of run_u; no coding
NOT_DRIVEN = {"tt0095679", "tt1258197", "tt4659186", "tt3824950"}  # settled in run_u's scope: coded, but not to be counted
ACT = ("order", "agents", "agency", "act", "technique_mind", "patients", "evidence", "evidence_extra", "caused_by", "purpose", "motive", "success", "beneficiary", "experimental", "backstory", "by_omission", "revealed_late", "instigator", "stance")
WHO = ("id", "name", "kind", "collectivity", "expertise", "profession", "affiliation", "narrative_role", "story_end")


def group_of(actions):
    """What the coded facts show of the psychological acts, first match. Facts only, never a judgement."""
    acts = [a for a in actions if "psychological" in a["field"] and a["success"] != "stopped"]
    if any(a["experimental"] == "yes" or "experiment" in a["technique_mind"] for a in acts):
        return "experiment"
    if any(OTHER_ENDS & set(a["purpose"]) for a in acts):
        return "other ends"
    if any(p["consent"] in AGAINST for a in acts for p in a["patients"] if p["role"] in ("affected", "source")):
        return "without consent, no other end"
    return "none of these"


def read_works():
    """The psychologists' list, less the works that psychology does not drive and those without a settled psychological act."""
    listed = json.loads((ROOT / "runs/mind/psychologists.json").read_text(encoding="utf-8"))["psychologists"]
    works, left_out = [], []
    for work in listed:
        if work["imdb_id"] in OUT_OF_SCOPE | NOT_DRIVEN:
            left_out.append(f"{work['imdb_id']} {work['title']}: {'out of scope' if work['imdb_id'] in OUT_OF_SCOPE else 'not driven by psychology'}")
            continue
        actions = json.loads((ROOT / "runs/shared/codings" / work["imdb_id"] / "facts.json").read_text(encoding="utf-8"))["actions"]
        if not any("psychological" in a["field"] for a in actions):
            left_out.append(f"{work['imdb_id']} {work['title']}: no psychological act")
            continue
        works.append({"imdb_id": work["imdb_id"], "title": work["title"], "year": work["year"], "group": group_of(actions)})
    print("left out:", *left_out, sep="\n  ")
    return works


def draw_pilot(works):
    key = (ROOT / "runs/portrayals/private/human_key.json").read_text(encoding="utf-8")
    form = set(re.findall(r"tt\d+", key))
    assert form, "no works found in the key of the human form"
    rng, pilot = random.Random(SEED), []
    for group, n in PER_GROUP.items():
        pilot += rng.sample(sorted(w["imdb_id"] for w in works if w["group"] == group and w["imdb_id"] not in form), n)
    return pilot


def write_packet(imdb_id, out):
    settled = ROOT / "runs/shared/codings" / imdb_id
    facts = json.loads((settled / "facts.json").read_text(encoding="utf-8"))
    run = ROOT / json.loads((settled / "meta.json").read_text(encoding="utf-8"))["run"]
    dossiers = run / "dossiers"
    mine = sorted(a["order"] for a in facts["actions"] if "psychological" in a["field"])
    assert mine, imdb_id
    out.mkdir(parents=True)
    acts = {"title": facts["title"], "activity_acts": mine, "participants": [{k: p[k] for k in WHO if k in p} for p in facts["participants"]], "acts": [{k: a[k] for k in ACT if k in a} for a in facts["actions"]]}
    (out / "acts.json").write_text(json.dumps(acts, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    shutil.copy(dossiers / f"{imdb_id}.md", out / "summary.md")
    shutil.copy(dossiers / f"{imdb_id}.enrichment.md", out / "enrichment.md")
    for episode in sorted(set(re.findall(r"tt\d{7,8}", (out / "enrichment.md").read_text(encoding="utf-8"))) - {imdb_id}):
        if (path := dossiers / "episodes" / f"{episode}.md").exists():
            (out / "episodes").mkdir(exist_ok=True)
            shutil.copy(path, out / "episodes" / path.name)
    return sum(p.stat().st_size for p in out.rglob("*") if p.is_file()) / 1000


def make_batches(ids, size):
    batches = []
    for imdb_id in ids:
        for batch in batches:
            if len(batch) < MAX_WORKS and sum(size[x] for x in batch) + size[imdb_id] <= MAX_KB:
                batch.append(imdb_id)
                break
        else:
            batches.append([imdb_id])
    return batches


def render(run, agent, ids, works, template):
    folder = run / "coders" / agent
    (folder / "scratch").mkdir(parents=True)
    where = run.relative_to(ROOT)
    text = "".join(f"- {i} {works[i]['title']} ({works[i]['year']}): `{where}/packets/{i}/`\n" for i in ids)
    (folder / "works.md").write_text(text, encoding="utf-8")
    prompt = (HERE / template).read_text(encoding="utf-8")
    for key, value in (("{AGENT}", agent), ("{RUN}", str(where)), ("{WORKS}", text)):
        prompt = prompt.replace(key, value)
    (run / "rendered/split").mkdir(parents=True, exist_ok=True)
    (run / "rendered/split" / f"{agent}.md").write_text(prompt, encoding="utf-8")


def main():
    name = sys.argv[1]
    assert name in ("pilot", "main")
    run = HERE / name
    assert not run.exists(), "already built"
    works = {w["imdb_id"]: w for w in read_works()}
    pilot = draw_pilot(list(works.values()))
    ids = pilot if name == "pilot" else sorted(works)
    random.Random(SEED + 1).shuffle(ids)
    size = {i: write_packet(i, run / "packets" / i) for i in ids}
    named = {f"b{n:02d}": b for n, b in enumerate(make_batches(ids, size), 1)}
    assert sorted(i for b in named.values() for i in b) == sorted(ids)
    for b, batch in named.items():
        render(run, f"split-{b}-c1", batch, works, "prompt.md")
        render(run, f"split-{b}-c2", batch[::-1], works, "prompt.md")
    (run / "batches.json").write_text(json.dumps(named, indent=1) + "\n", encoding="utf-8")
    (run / "launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    with (HERE / "private" / f"{name}_works.csv").open("w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(("imdb_id", "title", "year", "group", "kB"))
        out.writerows((i, works[i]["title"], works[i]["year"], works[i]["group"], round(size[i])) for i in ids)
    print(len(ids), "works,", len(named), "batches,", 2 * len(named), "coders,", round(sum(size.values())), "kB")


if __name__ == "__main__":
    main()
