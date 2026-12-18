"""Second revision batch (decisions 27-30, 2026-12-18): render one prompt per agent.

Each agent, for its works: (a) brings the settled judgements into line with decisions 27-29
(and, for decision 29, the fact coding's technique on ordinary IVF acts); (b) settles the work's
tags where the tag rule and the hand tags differ (decision 30).

Usage: uv run runs/codification/trial100/batch2.py   (after derive_all.py and calibrate_tags.py)
Writes rendered/batch2/<agent>.md and batch2/plan.json; outputs go to batch2/<agent>/.
"""
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, next(str(p / "code/codification") for p in Path(__file__).resolve().parents if (p / "code/codification").is_dir()))
from derive_all import settled  # noqa: E402

CAP = 470_000
TEMPLATE = HERE / "prompts/batch2.md"


def rel(p):
    return str(Path(p).resolve().relative_to(ROOT))


def tag_items():
    """{work: [(tag, rule value, rule basis, {coder: value})]} where rule and hand majority differ or tie."""
    plan = json.loads((HERE / "plan.json").read_text())
    obtained = json.loads((ROOT / "docs/agent_docs/sheets/B/tag_list.json").read_text())["obtained"]
    hand, files = defaultdict(dict), defaultdict(list)
    for a in plan["agents"]:
        if a["stage"] != "tags":
            continue
        coder = f"{a['track']}{a['coder']}" if a["phase"] == 1 else f"c{a['coder']}"
        for w in a["works"]:
            f = HERE / "tags" / ("B" if a["phase"] == 2 else a["track"]) / a["name"] / f"{w}.tags.json"
            if f.exists():
                hand[w][coder] = json.loads(f.read_text())["tags"]
                files[w].append((coder, rel(f)))
    items = defaultdict(list)
    for p in sorted((HERE / "derived/tags").glob("*.tags.json")):
        d = json.loads(p.read_text())
        w = d["imdb_id"]
        for t, how in obtained.items():
            if how != "derived_facts_conflicts" or t not in d["tags"]:
                continue
            vals = {c: v[t] for c, v in hand[w].items() if t in v}
            if not vals:
                continue
            y = list(vals.values()).count("yes")
            maj = "tie" if 2 * y == len(vals) else ("yes" if 2 * y > len(vals) else "no")
            if maj != d["tags"][t]:
                items[w].append((t, d["tags"][t], d["basis"][t], vals))
    return items, files


def size(w, facts):
    s = os.path.getsize(ROOT / f"works/dossiers/{w}.md") + os.path.getsize(facts)
    e = ROOT / f"works/dossiers/{w}.enrichment.md"
    return s + (os.path.getsize(e) if e.exists() else 0)


def main():
    works = settled()
    titles = {w["imdb_id"]: w["title"] for w in json.loads((HERE / "works.json").read_text())["works"]}
    items, tagfiles = tag_items()
    order = sorted(works, key=lambda w: -size(w, works[w][1]))
    groups = []
    for w in order:  # first fit, largest first
        s = size(w, works[w][1])
        for g in groups:
            if g["size"] + s <= CAP:
                g["works"].append(w)
                g["size"] += s
                break
        else:
            groups.append({"works": [w], "size": s})
    tmpl = TEMPLATE.read_text()
    (HERE / "rendered/batch2").mkdir(parents=True, exist_ok=True)
    plan = []
    for i, g in enumerate(groups, 1):
        name = f"batch2-b{i:02d}"
        out = HERE / "batch2" / name
        (out / "scratch").mkdir(parents=True, exist_ok=True)
        lines = []
        for w in sorted(g["works"], key=lambda w: titles[w].lower()):
            phase, f, c, j = works[w]
            lines.append(f"- {w} — {titles[w]} — dossier `works/dossiers/{w}.md`; enrichment "
                         f"`works/dossiers/{w}.enrichment.md`; facts `{rel(f)}`; conflicts `{rel(c)}`; "
                         f"judgements (settled) `{rel(j)}`; hand tags: "
                         + ", ".join(f"{cd} `{p}`" for cd, p in tagfiles[w]))
            if items[w]:
                lines.append("  Tags to settle (tag: rule value; hand values; the rule's basis):")
                for t, rv, basis, vals in items[w]:
                    b = basis if len(basis) <= 400 else basis[:397] + "..."
                    hv = ", ".join(f"{cd} {v}" for cd, v in vals.items())
                    lines.append(f"  - `{t}`: rule {rv}; hand {hv}; basis: {b}")
            else:
                lines.append("  Tags to settle: none (rule and hand tags agree).")
        text = (tmpl.replace("{AGENT}", name).replace("{N}", str(len(g["works"])))
                .replace("{WORKS}", "\n".join(lines)).replace("{OUTDIR}", rel(out))
                .replace("{SHEETDIR}", "docs/agent_docs/sheets/B"))
        (HERE / "rendered/batch2" / f"{name}.md").write_text(text)
        plan.append({"name": name, "works": g["works"], "kb": g["size"] // 1000,
                     "tag_items": sum(len(items[w]) for w in g["works"])})
    (HERE / "batch2/plan.json").write_text(json.dumps(plan, indent=1) + "\n")
    for p in plan:
        print(p["name"], len(p["works"]), "works", p["kb"], "KB", p["tag_items"], "tag items")


if __name__ == "__main__":
    main()
