"""Compare the two judgements analysts of the 100-work trial's phase 2 (sheet B, both Opus).

Each batch had two analysts (c1, c2) and an adjudicator, all reading the revised conflict codings
(`conflicts/B/conf-p2-bNN-chosen-rev/`). The judgements trial's comparison
(`runs/codification/trials/judgements/compare_judgements.py`) runs on the two analysts:
`compare/judgements_p2/` with coders B1 (c1) and B2 (c2), the primary fact coding and the revised
conflicts. A second table, `compare/judgements_p2_portrayal.md`, sets the analysts' and the
adjudicator's portrayals (whole entry and per unit) side by side.

Usage: uv run runs/codification/trial100/compare_judgements_p2.py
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
    agents = [a for a in plan["agents"] if a["phase"] == 2]
    facts = {w: HERE / "facts" / a["name"] / f"{w}.facts.json"
             for a in agents if a["stage"] == "facts" and a["coder"] == 1 for w in a["works"]}
    ids = [w for a in agents if a["stage"] == "judgements" and a["coder"] == "adjudicator" for w in a["works"]]
    works = {"anchors": [], "round1": ids,
             "works": {w: {"imdb_id": w, "title": titles[w], "facts": str(facts[w].relative_to(ROOT))} for w in ids}}
    out = HERE / "compare/judgements_p2"
    cdir = out / "conflicts"
    portrayal = {}
    for a in agents:
        for w in a["works"]:
            if a["stage"] == "conflicts" and a["coder"] == "adjudicator":
                rev = a["name"].removesuffix("-adj") + "-rev"
                link(cdir / f"{w}.conflicts.json", HERE / "conflicts/B" / rev / f"{w}.conflicts.json")
            if a["stage"] == "judgements":
                src = HERE / "judgements/B" / a["name"] / f"{w}.judgements.json"
                who = "adj" if a["coder"] == "adjudicator" else f"B{a['coder']}"
                if who != "adj":
                    link(out / who / f"{w}.judgements.json", src)
                if src.exists():
                    d = json.loads(src.read_text())
                    for r in d.get("portrayal", []):
                        portrayal.setdefault((w, r.get("unit")), {})[who] = r.get("value")
    wfile = out / "works.json"
    wfile.write_text(json.dumps(works, indent=1) + "\n")
    C.CONFLICTS_DIR = cdir
    C.WORKS_JSON = wfile
    CJ.main([str(out), "--works", str(wfile), "--round", "1"])
    cols = ["B1", "B2", "adj"]
    L = ["# Phase 2: the analysts' and the adjudicator's portrayals", "",
         "B1, B2: the two Opus analysts; adj: the adjudicator's settled value.", "",
         "| Work | Unit | " + " | ".join(cols) + " | analysts agree |", "|---|---|" + "---|" * (len(cols) + 1)]
    agree = total = 0
    for (w, u), vals in sorted(portrayal.items(), key=lambda x: (ids.index(x[0][0]), str(x[0][1]))):
        row = [vals.get(c, "") for c in cols]
        same = bool(row[0]) and row[0] == row[1]
        total += 1
        agree += same
        L.append(f"| {titles[w]} | {u} | " + " | ".join(row) + f" | {'yes' if same else '**no**'} |")
    L += ["", f"The two analysts agree on {agree} of {total} portrayals."]
    (HERE / "compare/judgements_p2_portrayal.md").write_text("\n".join(L) + "\n")
    print(f"portrayal: analysts agree on {agree} of {total}")


if __name__ == "__main__":
    main()
