"""Steps 1 and 2 of the resistance pilot, once the passages are chosen: coders on the cut texts, coders on the whole story, and coders of the appraisal. Every coder gets the act in the preparer's neutral line.
Run once: uv run runs/resistance/private/draw_coders.py"""
import json
import random
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "beings/private"))
from draw_val2 import copy_files  # noqa: E402

PILOT = HERE.parent / "pilot"
SEED = 20261231
HEAD = "You are coder {AGENT} in the codification of fiction films and TV about genetics. Another coder codes the same cases independently. Follow your {SHEETWORD} exactly, judge from the evidence as carefully as you can, and never go beyond it.\n\n"
TOOLS = " Work from the files, not from memory of the works. You have no other tool than reading and writing files in this folder; you need no other.\n\n"
READ = {
    "cut": "**Read:** first your sheet, `sheets/motives.md`, in full. Then, case by case, its file: passages of a longer account that tell the story up to the act named. What comes afterwards has been left out on purpose: do not guess it." + TOOLS,
    "whole": "**Read:** first `sheets/motives.md`, in full. Then, case by case, the files listed with it, whole: a dossier and its enrichment (where it corrects the dossier, follow it).{SERIES}" + TOOLS
             + "When every case has its first answer, read `sheets/outcome.md` and answer it for each case.\n\n",
    "appraisal": "**Read:** first your sheet, `sheets/appraisal.md`, in full. Then, case by case, the files listed with it, whole: a dossier and its enrichment (where it corrects the dossier, follow it).{SERIES}" + TOOLS,
}
SERIES = " For a series, also the episode dossiers in `files/episodes/` for the episodes in which the participant's part of the story is told, up to the act and after it."
TAIL = "**Your cases ({N}):**\n{CASES}\n\n**Write**, in `answers/`: {OUTPUT}, and `feedback.md` (where the sheet was unclear or forced a choice, naming the cases and the field; short). Read one case, write its file, and only then go on to the next. The format will be checked when you finish.\n\n**Final message:** in under 100 words: the three hardest calls.\n"
SHEETS = {"cut": ["motives"], "whole": ["motives", "outcome"], "appraisal": ["appraisal"]}


def main():
    cases = {c["case"]: c for c in json.loads((HERE / "pilot_cases.json").read_text(encoding="utf-8"))}
    cut = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in PILOT.glob("agents/passages-*/answers/c*.json")}
    assert cut.keys() == cases.keys()
    for kind, sheets in SHEETS.items():
        order = sorted(cases)
        random.Random(SEED + len(kind)).shuffle(order)
        size = 20 if kind == "cut" else 10  # the cut texts are short
        for b, start in enumerate(range(0, 20, size), 1):
            for n in (1, 2):
                batch = order[start:start + size] if n == 1 else order[start:start + size][::-1]
                folder = PILOT / "agents" / f"{kind}-b{b}-c{n}"
                (folder / "files").mkdir(parents=True)
                (folder / "sheets").mkdir()
                for s in sheets:
                    shutil.copy(HERE.parent / f"coder/{s}.md", folder / "sheets")
                lines = []
                for c in batch:
                    if kind == "cut":
                        (folder / f"files/{c}.md").write_text("\n\n".join(p["text"] for p in cut[c]["passages"]) + "\n", encoding="utf-8")
                        files = [f"files/{c}.md"]
                    else:
                        files = copy_files(cases[c]["imdb_id"], folder / "files")
                    lines.append(f"- {c}: **{cases[c]['name']}**. Act: {cut[c]['act']} Files: " + ", ".join(f"`{f}`" for f in files))
                (folder / "task.json").write_text(json.dumps({"sheets": sheets, "cases": batch}, indent=1), encoding="utf-8")
                text = HEAD + READ[kind] + TAIL
                for k, v in {"{SERIES}": SERIES if (folder / "files/episodes").exists() else "", "{AGENT}": folder.name, "{SHEETWORD}": "sheets" if len(sheets) > 1 else "sheet", "{N}": str(len(batch)), "{CASES}": "\n".join(lines),
                             "{OUTPUT}": " and ".join(f"one `<case>.{s}.json` per case" for s in sheets)}.items():
                    text = text.replace(k, v)
                (folder / "prompt.md").write_text(text, encoding="utf-8")
                print(folder.name, len(batch))


if __name__ == "__main__":
    main()
