"""Two passes of 29 December 2026, asked by the curator. Run once: uv run runs/beings/private/draw_v4.py
`mind`: every recognised being that the settled coding calls something other than a person, mixed with comparison beings, two coders. `timing`: danger, harm and judgement in time, for every being that breaks away; a second coder where there is
danger or later harm. No coder is told why a being is there."""
import json
import random
import shutil

from draw_main import MAIN, PROMPT, RUNS, SERIES, SIZE, copy_files
from main_data import HERE, make, read_settled

SEED, COMPARED = 20270220, 12
rng = random.Random(SEED)
works = json.loads((HERE / "main_works.json").read_text(encoding="utf-8"))
a = make("c1", read_settled())


def deal(run, sheet, ids, coder, first=1):
    by = {}
    for i, b in ids:
        by.setdefault(i, []).append(b)
    order = sorted(by)
    rng.shuffle(order)
    for n, k in enumerate(range(0, len(order), SIZE), first):
        agent, batch = f"{sheet}-b{n:02d}-{coder}", rng.sample(order[k:k + SIZE], len(order[k:k + SIZE]))
        folder = MAIN.parent / run / "agents" / agent
        (folder / "files").mkdir(parents=True)
        (folder / "sheets").mkdir()
        shutil.copy(RUNS / f"beings/coder_v4/{sheet}.md", folder / "sheets")
        lines, asked = [], {}
        for i in batch:
            files = copy_files(i, folder / "files")
            lines.append(f"- {i} · {works[i]['title']} ({works[i]['year']}, {works[i]['type']}): " + ", ".join(f"`{f}`" for f in files))
            asked[i] = [x["id"] for x in works[i]["beings"] if x["id"] in by[i]]
            lines += [f"  - being `{x['id']}`: {x['name']}. Made or changed: {x['how']}" for x in works[i]["beings"] if x["id"] in by[i]]
        (folder / "task.json").write_text(json.dumps({"sheets": [sheet], "works": asked}, indent=1), encoding="utf-8")
        text = PROMPT.replace("Another coder codes the same works independently.", "Other coders may code the same works independently.").replace("{SERIES}", SERIES if (folder / "files/episodes").exists() else "")
        for x, v in {"{AGENT}": agent, "{SHEET}": sheet, "{N}": str(len(batch)), "{WORKS}": "\n".join(lines)}.items():
            text = text.replace(x, v)
        (folder / "prompt.md").write_text(text, encoding="utf-8")


asked = sorted(a.index[(a.R1 == "yes") & ~a.person])
groups = {"persons, not human, recognised": a.person & ~a.human & (a.R1 == "yes"), "persons, not recognised": a.person & (a.R1 == "no"), "not persons, not recognised": ~a.person & (a.R1 == "no"), "persons, human, recognised": a.human & a.person & (a.R1 == "yes")}
drawn = {name: rng.sample(sorted(a.index[mask]), COMPARED) for name, mask in groups.items()}
(HERE / "mind_draw.json").write_text(json.dumps({"seed": SEED, "asked": asked, "comparison": drawn}, indent=1) + "\n", encoding="utf-8")
ids = asked + [k for v in drawn.values() for k in v]
for c in ("c1", "c2"):
    deal("mind", "mind", ids, c)
broke = sorted(a.index[a.breaks])
doubled = sorted(a.index[a.breaks & ((a.break_dangerous == "yes") | a.harm_after_break.isin(["yes", "attempted"]))])
deal("timing", "timing", broke, "c1")
deal("timing", "timing", doubled, "c2")
print("mind", len(ids), "beings; timing", len(broke), "and", len(doubled))
