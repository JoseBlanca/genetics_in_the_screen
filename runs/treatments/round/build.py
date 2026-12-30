"""Packets, batches, prompts and settled answers of a run. Launches nothing. The works are in RUN/private/works.csv (field, imdb_id, title).
Run, in this order, each step after the pass before it is checked: uv run runs/treatments/round/build.py <RUN> facts | settlefacts | view | settleview | finish"""
import csv
import random
import re
import shutil
import sys
from pathlib import Path

from answers import ROOT, find_coder, find_facts_reasons, merge_facts, read_json, write_json

HERE = Path(__file__).resolve().parent
SEED, WORKS_PER_BATCH = 20261254, 6
ACT = ("order", "agents", "agency", "act", "technique", "technique_care", "technique_mind", "evidence", "caused_by", "purpose", "backstory", "by_omission", "revealed_late", "instigator")
WHO = ("id", "name", "kind", "collectivity", "life_stage", "mind", "expertise", "profession", "affiliation", "narrative_role")


def read_works(run):
    with (run / "private/works.csv").open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def find_dossiers(field, i):
    if field == "genetics":
        there = [p for x in ("main", "pilot") if (p := ROOT / "runs/therapy" / x / "packets" / i).exists()]
        if not there:
            sys.exit(f"{i}: no packet in runs/therapy")
        old = there[0]  # One work is in both, with the same files.
        return old / "summary.md", old / "enrichment.md", sorted((old / "episodes").glob("*.md"))
    home = ROOT / read_json(ROOT / f"runs/shared/codings/{i}/meta.json")["run"] / "dossiers"
    extra = home / f"{i}.enrichment.md"
    ids = sorted(set(re.findall(r"tt\d{7,8}", extra.read_text(encoding="utf-8"))) - {i})
    return home / f"{i}.md", extra, [p for e in ids if (p := home / "episodes" / f"{e}.md").exists()]


def make_packet(run, i, fields, found):
    """One packet per work, also for a work of two fields: then treatment_acts joins the acts of both."""
    f = found[fields[0], i]["facts"]
    if any(found[x, i]["facts"]["actions"] != f["actions"] for x in fields):
        sys.exit(f"{i}: its fields do not share one coding")
    summary, extra, episodes = find_dossiers(fields[0], i)
    out = run / "packets" / i
    out.mkdir(parents=True)
    acts = [{k: a[k] for k in ACT if k in a} | {"patients": [{"id": p["id"], "role": p["role"]} for p in a["patients"]], "evidence_extra": [e["quote"] for e in a.get("evidence_extra", [])]} for a in f["actions"]]
    listed = {x: sorted(found[x, i]["orders"]) for x in fields}
    write_json(out / "acts.json", {"title": f["title"], "treatment_acts": sorted({o for v in listed.values() for o in v}), "participants": [{k: p[k] for k in WHO if k in p} for p in f["participants"]], "acts": acts})
    shutil.copy(summary, out / "summary.md")
    shutil.copy(extra, out / "enrichment.md")
    for p in episodes:
        (out / "episodes").mkdir(exist_ok=True)
        shutil.copy(p, out / "episodes" / p.name)
    return listed


def render(run, stage, agents, title):
    """agents: {agent: [imdb_id]}."""
    name = run.relative_to(ROOT).as_posix()
    kind = "view" if "view" in stage else "facts"
    (run / "rendered" / stage).mkdir(parents=True)
    template = (HERE / ("prompt_settle.md" if stage.startswith("settle") else "prompt.md")).read_text(encoding="utf-8")
    for agent, ids in agents.items():
        (run / "coders" / agent / "scratch").mkdir(parents=True)
        text = "".join(f"- {i} {title[i]}: `{name}/packets/{i}/`\n" for i in ids)
        (run / "coders" / agent / "works.md").write_text(text, encoding="utf-8")
        t, code = template, "runs/treatments/round"
        for k, v in (("{AGENT}", agent), ("{RUN}", name), ("{SHEET}", f"{code}/sheet_{kind}.md"), ("{CHECK}", f"{code}/check.py"), ("{REVEAL}", f"{code}/reveal.py"),
                     ("{LIST}", ", `treatments.json` (the treatments to judge)" if kind == "view" else ""), ("{WORKS}", text)):
            t = t.replace(k, v)
        (run / "rendered" / stage / f"{agent}.md").write_text(t, encoding="utf-8")


def make_batches(ids, seed):
    ids = sorted(ids)
    random.Random(seed).shuffle(ids)
    return [ids[n:n + WORKS_PER_BATCH] for n in range(0, len(ids), WORKS_PER_BATCH)]


def make_coders(stage, ids, seed):
    """Two coders per batch, the second in the opposite order."""
    return {f"{stage}-b{n:02d}-c{c}": b[::step] for n, b in enumerate(make_batches(ids, seed), 1) for c, step in (("1", 1), ("2", -1))}


def build_facts(run, title):
    from common import works  # Only here: it reads every settled coding.

    found, fields = works(), {}
    for r in read_works(run):
        fields.setdefault(r["imdb_id"], []).append(r["field"])
    write_json(run / "private/field_acts.json", {i: make_packet(run, i, fs, found) for i, fs in sorted(fields.items())})
    (run / "launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    render(run, "facts", make_coders("facts", title, SEED), title)


def build_settling(run, stage, reasons, title, seed):
    """One third reader per batch, only for the works with a reason."""
    write_json(run / f"private/reasons_{stage}.json", {i: r for i, r in sorted(reasons.items()) if r})
    render(run, f"settle{stage}", {f"settle{stage}-b{n:02d}": b for n, b in enumerate(make_batches([i for i, r in reasons.items() if r], seed), 1)}, title)


def find_two(run, stage, i, key="treatments"):
    return [read_json(find_coder(run, stage, c, i))[key] for c in "12"]


def find_view_reasons(one, two):
    b = {t["id"]: t for t in two}
    return ["value"] * any(t["value"] != b[t["id"]]["value"] for t in one)


def get_settled(run, stage, i):
    """The third reader's answer, or None when the work did not need one."""
    if i not in read_json(run / f"private/reasons_{stage}.json"):
        return None
    [path] = run.glob(f"coders/settle{stage}-b*/{i}.json")
    return read_json(path)


def build_view(run, title):
    """Settles the facts, and gives the view coders the settled list with nothing of what was found."""
    (run / "settled").mkdir()
    order = sorted(title)
    random.Random(SEED + 2).shuffle(order)
    kept = []
    for n, i in enumerate(order):
        third, step = get_settled(run, "facts", i), 1 if n % 2 else -1
        if third is None:  # Agreed: the wording of one coder and of the other in turn.
            ts, out, by = merge_facts(*find_two(run, "facts", i)[::step]), {k: find_two(run, "facts", i, k)[::step][0] for k in ("left_out", "beyond_six")}, "coders"
        else:
            ts, out, by = third["treatments"], {k: third[k] for k in ("left_out", "beyond_six")}, "third reader"
        write_json(run / "settled" / f"{i}.json", {"imdb_id": i, "facts_by": by, "treatments": ts} | out)
        if ts:
            write_json(run / "packets" / i / "treatments.json", [{k: t[k] for k in ("id", "remedy", "recipients", "orders")} for t in ts])
            kept.append(i)
    render(run, "view", make_coders("view", kept, SEED + 3), title)


def finish(run):
    """Adds the settled portrayal to settled/."""
    for path in sorted((run / "settled").glob("tt*.json")):
        d = read_json(path)
        if d["treatments"]:
            third = get_settled(run, "view", d["imdb_id"])
            d["view_by"] = "coders" if third is None else "third reader"
            one, two = find_two(run, "view", d["imdb_id"])
            b = {t["id"]: t for t in two}
            view = {t["id"]: t for t in third["treatments"]} if third is not None else {t["id"]: t if t["without_cost_to_others"] == b[t["id"]]["without_cost_to_others"] else t | {"without_cost_to_others": "not_settled"} for t in one}
            d["treatments"] = [t | {k: view[t["id"]][k] for k in ("value", "without_cost_to_others", "reason")} for t in d["treatments"]]
            write_json(path, d)


def main():
    run, step = Path(sys.argv[1]).resolve(), sys.argv[2]
    title = {r["imdb_id"]: r["title"] for r in read_works(run)}
    if step == "facts":
        sys.path.append(str(ROOT / "runs/explore/comparable_care"))
        build_facts(run, title)
    elif step == "settlefacts":
        build_settling(run, "facts", {i: find_facts_reasons(*find_two(run, "facts", i), read_json(run / "private/field_acts.json")[i]) for i in title}, title, SEED + 1)
    elif step == "view":
        build_view(run, title)
    elif step == "settleview":
        ids = [p.parent.name for p in run.glob("packets/*/treatments.json")]
        build_settling(run, "view", {i: find_view_reasons(*find_two(run, "view", i)) for i in ids}, title, SEED + 4)
    elif step == "finish":
        finish(run)
    else:
        sys.exit(f"no step {step}")


if __name__ == "__main__":
    main()
