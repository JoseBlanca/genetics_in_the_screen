"""Calibrate the derived tags of the 100 settled works against the hand-coded tags.

Derived tags: derived/tags/<id>.tags.json, written by
    uv run code/codification/derive_tags.py --works derived/works.json \
        --conflicts-dir derived/c --root . --out derived/tags
(run derive_all.py first). They use the settled facts and conflicts.

Hand values: every tag coder of the work (phase 1: A1, A2, B1, B2; phase 2: c1, and c2 on the
double-coded works); the hand value is the majority, and a tie is left out and counted.
Writes derived/tags_calibration.md.

Usage: uv run runs/codification/trial100/calibrate_tags.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TAGS = ROOT / "runs/codification/trials/tags"
sys.path.insert(0, str(TAGS))
from compare_tags import alpha  # noqa: E402

OUT = HERE / "derived"


def main():
    plan = json.loads((HERE / "plan.json").read_text())
    titles = {w["imdb_id"]: w["title"] for w in json.loads((HERE / "works.json").read_text())["works"]}
    obtained = json.loads((ROOT / "docs/agent_docs/sheets/B/tag_list.json").read_text())["obtained"]
    derived = {p.name.split(".")[0]: json.loads(p.read_text()) for p in (OUT / "tags").glob("*.tags.json")}
    hand = defaultdict(dict)   # work -> coder -> tags
    phase = {}
    for a in plan["agents"]:
        if a["stage"] != "tags":
            continue
        coder = f"{a['track']}{a['coder']}" if a["phase"] == 1 else f"c{a['coder']}"
        for w in a["works"]:
            f = HERE / "tags" / ("B" if a["phase"] == 2 else a["track"]) / a["name"] / f"{w}.tags.json"
            if f.exists():
                hand[w][coder] = json.loads(f.read_text())["tags"]
                phase[w] = a["phase"]
    tags = [t for t, how in obtained.items() if how == "derived_facts_conflicts"
            and any(t in c for cs in hand.values() for c in cs.values())]

    L = ["# Derived tags against the hand-coded tags (100 settled works)", "",
         "Derived from the settled facts and conflicts; hand value = majority of the work's tag coders "
         "(phase 1: four coders, phase 2: one, or two on the double-coded works). Ties left out.", "",
         "| tag | derived yes | hand yes | agree | alpha | derived only | hand only | ties |",
         "|---|---|---|---|---|---|---|---|"]
    rows = []
    for t in tags:
        units, dy, hy, ties = [], 0, 0, 0
        for w, d in derived.items():
            vals = [c[t] for c in hand.get(w, {}).values() if t in c]
            if not vals:
                continue
            y = vals.count("yes")
            if 2 * y == len(vals):
                ties += 1
                continue
            h = "yes" if 2 * y > len(vals) else "no"
            dv = d["tags"][t]
            units.append([(dv, h)])
            dy += dv == "yes"
            hy += h == "yes"
            if dv != h:
                rows.append((t, w, dv, h, vals, d["basis"][t]))
        a, pct, _ = alpha(units)
        fmt = lambda x: x if isinstance(x, str) else f"{x:.2f}"  # noqa: E731
        plus = sum(1 for r in rows if r[0] == t and r[2] == "yes")
        minus = sum(1 for r in rows if r[0] == t and r[2] == "no")
        L.append(f"| {t} | {dy} | {hy} | {fmt(pct)} | {fmt(a)} | {plus} | {minus} | {ties} |")
    L += ["", "## Disagreements", "", "| tag | work | derived | hand (coders) | derived basis |", "|---|---|---|---|---|"]
    for t, w, dv, h, vals, basis in rows:
        b = basis if len(basis) < 220 else basis[:217] + "..."
        L.append(f"| {t} | {titles[w]} (p{phase[w]}) | {dv} | {h} ({'/'.join(vals)}) | {b.replace('|', '/')} |")
    (OUT / "tags_calibration.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:len(tags) + 6]))
    print(f"{len(rows)} disagreements; written {OUT / 'tags_calibration.md'}")


if __name__ == "__main__":
    main()
