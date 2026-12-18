"""Compare the phase-1 redo (team approach, current sheet B) with the first phase-1 coding.

First coding: track B, two analysts with no adjudicator, read the old conflicts. Redo ("chosen"
track): fresh conflicts (two analysts and an adjudicator) on the current sheet B, then two
judgements analysts and an adjudicator. Writes `compare/p1_redo_portrayal.md`: portrayal per work
and unit, and the intervention outcome, for the old analysts (B1, B2), the new analysts (N1, N2)
and the new adjudicator (adj).

Usage: uv run runs/codification/trial100/compare_p1_redo.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLS = ["B1", "B2", "N1", "N2", "adj"]


def folder(batch: str, who: str) -> Path:
    name = {"B1": "B-c1", "B2": "B-c2", "N1": "chosen-c1", "N2": "chosen-c2", "adj": "chosen-adj"}[who]
    return HERE / "judgements/B" / f"judg-p1-{batch}-{name}"


def main():
    plan = json.loads((HERE / "plan.json").read_text())
    titles = {w["imdb_id"]: w["title"] for w in json.loads((HERE / "works.json").read_text())["works"]}
    works = [(a["name"].split("-")[2], w) for a in plan["agents"]
             if a["phase"] == 1 and a["stage"] == "judgements" and a["name"].endswith("chosen-adj")
             for w in a["works"]]
    port, outc = {}, {}
    for batch, w in works:
        for who in COLS:
            f = folder(batch, who) / f"{w}.judgements.json"
            if not f.exists():
                continue
            d = json.loads(f.read_text())
            for r in d.get("portrayal", []):
                port.setdefault((w, str(r.get("unit"))), {})[who] = r.get("value")
            o = d.get("intervention_outcome")
            if isinstance(o, dict):
                o = o.get("value")
            elif isinstance(o, list):
                o = "; ".join(str(x.get("value") if isinstance(x, dict) else x) for x in o)
            outc.setdefault(w, {})[who] = o
    L = ["# Phase 1: the first coding against the redo", "",
         "B1, B2: the first coding's two sheet-B analysts (old conflicts, no adjudicator). N1, N2: the",
         "redo's two analysts; adj: the redo's settled value. Units are matched by label; a unit only one",
         "coding has shows blanks in the other.", "",
         "## Portrayal", "",
         "| Work | Unit | " + " | ".join(COLS) + " | settled differs from both old |",
         "|---|---|" + "---|" * (len(COLS) + 1)]
    order = [w for _, w in works]
    changed = total = 0
    for (w, u), v in sorted(port.items(), key=lambda x: (order.index(x[0][0]), x[0][1] not in ("None", "not_applicable"), x[0][1])):
        row = [v.get(c, "") or "" for c in COLS]
        old = {v.get("B1"), v.get("B2")} - {None}
        diff = bool(v.get("adj")) and bool(old) and v.get("adj") not in old
        total += 1
        changed += diff
        L.append(f"| {titles[w]} | {'whole' if u in ("None", "not_applicable") else u} | " + " | ".join(row)
                 + f" | {'**yes**' if diff else ''} |")
    L += ["", f"The settled portrayal differs from both old analysts in {changed} of {total} rows.", "",
          "## Intervention outcome", "", "| Work | " + " | ".join(COLS) + " |", "|---|" + "---|" * len(COLS)]
    for w in order:
        v = outc.get(w, {})
        L.append(f"| {titles[w]} | " + " | ".join(str(v.get(c, "")) for c in COLS) + " |")
    (HERE / "compare/p1_redo_portrayal.md").write_text("\n".join(L) + "\n")
    print(f"portrayal rows {total}; settled differs from both old analysts in {changed}")


if __name__ == "__main__":
    main()
