"""Compare the judgements coders of the 100-work trial's phase 1, within each sheet and across.

Each sheet's coders judged from that sheet's adjudicated conflicts, so the judgements trial's
comparison (`runs/codification/trials/judgements/compare_judgements.py`, which derives the script
values from facts + conflicts) runs once per sheet: `compare/judgements_p1_{A,B}/` with coders
A1, A2 (or B1, B2; c1 Opus, c2 Sonnet), the Opus fact coding, and that sheet's adjudicated
conflicts. A third table, `compare/judgements_p1_portrayal.md`, sets the four coders' portrayals
(their own judgement, whole entry and per unit) side by side.

Usage: uv run runs/codification/trial100/compare_judgements.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
JDIR = ROOT / "runs/codification/trials/judgements"
sys.path.insert(0, str(JDIR))
import compare_judgements as CJ  # noqa: E402
sys.path.insert(0, next(str(p / "code/codification") for p in Path(__file__).resolve().parents if (p / "code/codification").is_dir()))
import derive_common as C  # noqa: E402


def link(dst: Path, src: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink() or dst.exists():
        dst.unlink()
    if src.exists():
        dst.symlink_to(src)


def main():
    plan = json.loads((HERE / "plan.json").read_text())
    titles = {w["imdb_id"]: w["title"] for w in json.loads((HERE / "works.json").read_text())["works"]}
    agents = [a for a in plan["agents"] if a["phase"] == 1]
    facts = {w: HERE / "facts" / a["name"] / f"{w}.facts.json"
             for a in agents if a["stage"] == "facts" and a["coder"] == 1 for w in a["works"]}
    ids = list(facts)
    works = {"anchors": [], "round1": ids,
             "works": {w: {"imdb_id": w, "title": titles[w], "facts": str(p.relative_to(ROOT))} for w, p in facts.items()}}
    portrayal = {}
    for track in "AB":
        out = HERE / f"compare/judgements_p1_{track}"
        cdir = out / "conflicts"
        for a in agents:
            for w in a["works"]:
                if a["stage"] == "conflicts" and a["track"] == track and a["coder"] == "adjudicator":
                    link(cdir / f"{w}.conflicts.json", HERE / "conflicts" / track / a["name"] / f"{w}.conflicts.json")
                if a["stage"] == "judgements" and a["track"] == track:
                    src = HERE / "judgements" / track / a["name"] / f"{w}.judgements.json"
                    link(out / f"{track}{a['coder']}" / f"{w}.judgements.json", src)
                    if src.exists():
                        d = json.loads(src.read_text())
                        for r in d.get("portrayal", []):
                            portrayal.setdefault((w, r.get("unit")), {})[f"{track}{a['coder']}"] = r.get("value")
        wfile = out / "works.json"
        wfile.write_text(json.dumps(works, indent=1) + "\n")
        C.CONFLICTS_DIR = cdir
        C.WORKS_JSON = wfile
        CJ.main([str(out), "--works", str(wfile), "--round", "1"])
    coders = ["A1", "A2", "B1", "B2"]
    L = ["# Phase 1: the four coders' portrayals", "",
         "A1, B1 Opus; A2, B2 Sonnet. Each sheet's coders read that sheet's adjudicated conflicts.", "",
         "| Work | Unit | " + " | ".join(coders) + " | all agree |", "|---|---|" + "---|" * (len(coders) + 1)]
    agree = total = 0
    for (w, u), vals in sorted(portrayal.items(), key=lambda x: (ids.index(x[0][0]), str(x[0][1]))):
        row = [vals.get(c, "") for c in coders]
        same = len(set(v for v in row if v)) == 1 and all(row)
        total += 1
        agree += same
        L.append(f"| {titles[w]} | {u} | " + " | ".join(row) + f" | {'yes' if same else '**no**'} |")
    L += ["", f"All four agree on {agree} of {total} portrayals."]
    (HERE / "compare/judgements_p1_portrayal.md").write_text("\n".join(L) + "\n")
    print(f"portrayal: all four agree on {agree} of {total}")


if __name__ == "__main__":
    main()
