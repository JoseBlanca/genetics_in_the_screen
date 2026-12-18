"""Third revision batch (decision 31 and the ten-work check, 2026-12-18): render one prompt per agent.

Works: every work whose current fact coding has an action whose only technique is `biologic` (with
`not_stated`/`none`), plus Dune (portrayal ruled negative). Heroes also restores two contested
elements (decision 27). Inputs are the second batch's outputs.

Usage: uv run runs/codification/trial100/batch3.py
Writes rendered/batch3/<agent>.md and batch3/plan.json; outputs go to batch3/<agent>/.
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
from derive_all import batch2, settled  # noqa: E402

CAP = 470_000
DUNE, HEROES = "tt1160419", "tt0813715"
NOTES = {
    DUNE: "Curator's reading (ten-work check): the portrayal is **negative**, not mixed: what Paul is "
          "bred to do as the Kwisatz Haderach (the holy war of his visions) is terrible, and he is a "
          "better person when he acts against the programming. Set `portrayal` (and, if the evidence "
          "requires, `intervention_outcome`) accordingly, with a reason, and bring the judgements that "
          "carry this reading into line (record as rule 9).",
    HEROES: "Also (decision 27): the adjudication dropped two elements one analyst judged `contested`: "
            "PI in the unit \"Chandra's list\" and ZR in \"Fugitives\" (see the `adjudication` list). "
            "Contested extras are kept: restore each if the work both endorses and condemns it "
            "(record as rule 9).",
}


def rel(p):
    return str(Path(p).resolve().relative_to(ROOT))


def biologic_only(F):
    out = []
    for a in F["actions"]:
        t = a.get("technique")
        t = [x for x in (t if isinstance(t, list) else [t]) if x != "not_applicable"]
        if t and "biologic" in t and set(t) <= {"biologic", "not_stated", "none"}:
            out.append(a["order"])
    return out


def main():
    works = batch2(settled())
    titles = {w["imdb_id"]: w["title"] for w in json.loads((HERE / "works.json").read_text())["works"]}
    pick = {}
    for w, (_, f, _, _) in works.items():
        acts = biologic_only(json.loads(Path(f).read_text()))
        if acts or w == DUNE:
            pick[w] = acts

    def size(w):
        s = os.path.getsize(ROOT / f"works/dossiers/{w}.md") + os.path.getsize(works[w][1])
        e = ROOT / f"works/dossiers/{w}.enrichment.md"
        return s + (os.path.getsize(e) if e.exists() else 0)

    groups = []
    for w in sorted(pick, key=lambda w: -size(w)):
        s = size(w)
        for g in groups:
            if g["size"] + s <= CAP:
                g["works"].append(w)
                g["size"] += s
                break
        else:
            groups.append({"works": [w], "size": s})
    tmpl = (HERE / "prompts/batch3.md").read_text()
    (HERE / "rendered/batch3").mkdir(parents=True, exist_ok=True)
    plan = []
    for i, g in enumerate(groups, 1):
        name = f"batch3-b{i:02d}"
        out = HERE / "batch3" / name
        (out / "scratch").mkdir(parents=True, exist_ok=True)
        lines = []
        for w in sorted(g["works"], key=lambda w: titles[w].lower()):
            _, f, c, j = works[w]
            lines.append(f"- {w} — {titles[w]} — dossier `works/dossiers/{w}.md`; enrichment "
                         f"`works/dossiers/{w}.enrichment.md`; facts `{rel(f)}`; conflicts `{rel(c)}`; "
                         f"judgements `{rel(j)}`; tags `runs/codification/trial100/derived_b2/tags_settled/{w}.tags.json`")
            if pick[w]:
                lines.append(f"  Actions coded with a medical technique only (`biologic`): {', '.join(map(str, pick[w]))}.")
            if w in NOTES:
                lines.append("  " + NOTES[w])
        text = (tmpl.replace("{AGENT}", name).replace("{N}", str(len(g["works"])))
                .replace("{WORKS}", "\n".join(lines)).replace("{OUTDIR}", rel(out)))
        (HERE / "rendered/batch3" / f"{name}.md").write_text(text)
        plan.append({"name": name, "works": g["works"], "kb": g["size"] // 1000})
    (HERE / "batch3/plan.json").write_text(json.dumps(plan, indent=1) + "\n")
    for p in plan:
        print(p["name"], len(p["works"]), "works", p["kb"], "KB")


if __name__ == "__main__":
    main()
