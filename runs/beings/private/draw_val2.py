"""The second validation of the being sheets: ten works of the first, ten new ones with beings that may be treated as something (oversampled on purpose). Writes runs/beings/val2/agents/ and
val2_works.json. Run once: uv run runs/beings/private/draw_val2.py"""
import json
import random
import re
import shutil
from pathlib import Path

import pandas as pd

from make import RUNS, ROOT, list_works, read_beings

HERE = Path(__file__).resolve().parent
SEED = 20261229
OLD = ["tt1619880", "tt0096804", "tt8322060", "tt0439533", "tt7086706", "tt1483013", "tt6638240", "tt0075859", "tt0984977", "tt2299206"]  # with a being answered something or not_shown
NEW = {"product": 3, "animal": 3, "creature": 2, "group": 2}  # drawn in this order
PROMPT = """You are coder {AGENT} in the codification of fiction films and TV about genetics. Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read:** first your sheet, `sheets/{SHEET}.md`, in full. Then, work by work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it).{SERIES} Read these files whole.

Work from the files, not from memory of the works. You have no other tool than reading and writing files in this folder; you need no other.

**Your works ({N}):**
{WORKS}

**Write**, in `answers/`: one `<imdb_id>.{SHEET}.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field; short). Read one work, write its file, and only then go on to the next. The format will be checked when you finish.

**Final message:** in under 100 words: works coded and the three hardest calls.
"""
SERIES = " For a series, also the episode dossiers in `files/episodes/` that the enrichment's table \"The genetic stories\" names for the stories your beings appear in; skip the episodes marked \"genetics mentioned only\"."


def is_for_its_body(i, being):
    """Whether an act that makes or changes it is for spare parts, food or material (settled facts)."""
    facts = json.loads((ROOT / "works/codings" / i / "facts.json").read_text(encoding="utf-8"))
    return any(a["act"] in {"create", "modify"} and set(a["purpose"]) & {"spare_parts", "food", "material"} and any(q["id"] == being and q["role"] in {"product", "affected"} for q in a["patients"]) for a in facts["actions"])


def pick_new(beings, rng):
    seen = set(json.loads((RUNS / "being_pilot/works.json").read_text(encoding="utf-8"))) | set(json.loads((HERE / "val_works.json").read_text(encoding="utf-8")))
    pool = beings[~beings.imdb_id.isin(seen)]
    lead = pool.roles.str.contains("protagonist")
    bodily = pd.Series([is_for_its_body(r.imdb_id, r.being) for r in pool.itertuples()], index=pool.index)
    strata = {"product": bodily & ~lead, "animal": (pool.subject == "animal") & (pool.mind != "person") & ~lead,
              "creature": pool.subject.isin(["human mixed", "other"]) & (pool.mind != "person") & ~lead, "group": pool.collectivity.isin(["group", "population"]) & pool.roles.str.contains("minor|not_applicable")}
    picked = {}
    for name, n in NEW.items():
        rows = pool[strata[name] & ~pool.imdb_id.isin(picked)]
        for i in rng.sample(sorted(set(rows.imdb_id)), n):
            picked[i] = (name, rng.choice(sorted(rows[rows.imdb_id == i].being)))
    return picked


def copy_files(i, folder):
    """The dossier and the enrichment of a work, and the episode dossiers its enrichment names."""
    files = []
    for x in ("", ".enrichment"):
        path = ROOT / f"works/dossiers/{i}{x}.md"
        if path.exists():
            shutil.copy(path, folder / path.name)
            files.append(f"files/{path.name}")
            for e in sorted(set(re.findall(r"tt\d{7,8}", path.read_text(encoding="utf-8")))):
                for source in sorted((ROOT / "works/dossiers/episodes").glob(f"{e}*.md")):
                    (folder / "episodes").mkdir(exist_ok=True)
                    shutil.copy(source, folder / "episodes" / source.name)
    return files


def main():
    beings = read_beings()
    rng = random.Random(SEED)
    picked = pick_new(beings, rng)
    ids = [*OLD, *picked]
    chosen = beings[beings.imdb_id.isin(ids)].copy()
    chosen["part"] = [9 if picked.get(r.imdb_id, ("", ""))[1] == r.being else r.part for r in chosen.itertuples()]  # the being drawn is always among the four
    works = list_works(chosen.sort_values(["imdb_id", "part", "n_touching", "being"], ascending=[True, False, False, True]))
    rng.shuffle(ids)
    ids = sorted(ids, key=lambda i: i in OLD)  # then dealt in turn, so that each batch has five old and five new
    batches = [ids[0::2], ids[1::2]]
    for b, batch in enumerate(batches, 1):
        rng.shuffle(batch)
        for sheet in ("standing", "events"):
            for c in (1, 2):
                order, agent = batch if c == 1 else batch[::-1], f"{sheet}-b{b}-c{c}"
                folder = RUNS / "beings/val2/agents" / agent
                (folder / "files").mkdir(parents=True)
                (folder / "sheets").mkdir()
                shutil.copy(RUNS / f"beings/coder_v2/{sheet}.md", folder / "sheets")
                lines = []
                for i in order:
                    files = copy_files(i, folder / "files")
                    lines.append(f"- {i} · {works[i]['title']} ({works[i]['year']}, {works[i]['type']}): " + ", ".join(f"`{f}`" for f in files))
                    lines += [f"  - being `{x['id']}`: {x['name']}. Made or changed: {x['how']}" for x in works[i]["beings"]]
                (folder / "task.json").write_text(json.dumps({"sheets": [sheet], "works": {i: [x["id"] for x in works[i]["beings"]] for i in order}}, indent=1), encoding="utf-8")
                text = PROMPT.replace("{SERIES}", SERIES if (folder / "files/episodes").exists() else "")
                for k, v in {"{AGENT}": agent, "{SHEET}": sheet, "{N}": str(len(order)), "{WORKS}": "\n".join(lines)}.items():
                    text = text.replace(k, v)
                (folder / "prompt.md").write_text(text, encoding="utf-8")
    out = {i: works[i] | {"why": "old" if i in OLD else picked[i][0], "drawn_for": "" if i in OLD else picked[i][1]} for i in ids}
    (HERE / "val2_works.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for i, w in out.items():
        print(i, w["title"], w["why"], w["drawn_for"], [(x["id"], x["name"][:30]) for x in w["beings"]], w["left_out"])


if __name__ == "__main__":
    main()
