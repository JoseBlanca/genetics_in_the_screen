"""Draw the works, write the coders' folders and prompts. Reads the corrected beings.csv and works.csv of the exploration and the fact codings.
Run once each: uv run runs/beings/private/make.py val | uv run runs/beings/private/make.py main PLAN (see main_agents)"""
import json
import random
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
RUNS = HERE.parents[1]
ROOT = RUNS.parent
SOURCE = RUNS / "explore/technology_subject_and_fear"
SEED, MAX_BEINGS, PER_CODER = 20270105, 4, 10
# From the pilot, one difficulty each: never controlled (3), changed and changed back (2), animals that escape or are let go (2), refuses its function (2), many beings of one kind, thin files, villain with a voice
HARD = ["tt2299206", "tt0149027", "tt14169960", "tt14906826", "tt0076190", "tt0318819", "tt0100904", "tt1483013", "tt0439533", "tt0075859", "tt0096804", "tt6638240"]
NEW = {"animal": 3, "human mixed": 2, "human": 3}
ARMS = {"standing": ["standing"], "events": ["events"], "joint": ["standing", "events"]}


def read_beings():
    beings = pd.read_csv(SOURCE / "beings.csv", keep_default_na=False).merge(pd.read_csv(SOURCE / "works.csv", keep_default_na=False)[["imdb_id", "title", "year", "type"]], on="imdb_id", validate="many_to_one")
    beings = beings[(beings["sample"] == "v1") & ~beings.subject.isin(["plant", "microbe"])]
    part = [3 if r & {"protagonist", "antagonist"} else 2 if "supporting" in r else 1 for r in beings.roles.str.split("|").map(set)]
    return beings.assign(part=part).sort_values(["imdb_id", "part", "n_touching", "being"], ascending=[True, False, False, True])


def list_works(beings):
    """Each work with its beings and what was done to them, in the words of the fact coding."""
    out = {}
    for i, rows in beings.groupby("imdb_id"):
        facts = json.loads((ROOT / "works/codings" / i / "facts.json").read_text(encoding="utf-8"))
        listed = []
        for r in rows.head(MAX_BEINGS).itertuples():
            how = [a["evidence"] for a in facts["actions"] if any(q["id"] == r.being and (q["role"], a["act"]) in {("product", "create"), ("affected", "modify")} for q in a["patients"])]
            listed.append({"id": r.being, "name": r.name, "how": how[0] if isinstance(how[0], str) else how[0][0]})
        out[i] = {"title": r.title, "year": int(r.year), "type": r.type, "beings": listed, "left_out": max(0, len(rows) - MAX_BEINGS)}
    return out


def write_coder(run, arm, batch, coder, ids, works):
    agent = f"{arm}-b{batch:02d}-c{coder}"
    out = RUNS / "beings" / run / "coders" / agent
    out.mkdir(parents=True)
    ids = ids if coder == 1 else ids[::-1]  # the second coder reads them the other way round
    lines = []
    for i in ids:
        files = [f"works/dossiers/{i}{x}.md" for x in ("", ".enrichment") if (ROOT / f"works/dossiers/{i}{x}.md").exists()]
        lines.append(f"- {i} · {works[i]['title']} ({works[i]['year']}, {works[i]['type']}): " + ", ".join(f"`{f}`" for f in files))
        lines += [f"  - being `{b['id']}`: {b['name']}. Made or changed: {b['how']}" for b in works[i]["beings"]]
    sheets = ARMS[arm]
    (out / "works.json").write_text(json.dumps({"sheets": sheets, "works": {i: [b["id"] for b in works[i]["beings"]] for i in ids}}, indent=1), encoding="utf-8")
    text = (HERE / "prompt.template.md").read_text(encoding="utf-8")
    folder = f"runs/beings/{run}/coders/{agent}"
    for k, v in {"{AGENT}": agent, "{SHEETWORD}": "sheets" if len(sheets) > 1 else "sheet", "{N}": str(len(ids)), "{WORKS}": "\n".join(lines), "{OUTDIR}": folder, "{FILEWORD}": "files" if len(sheets) > 1 else "file",
                 "{SHEETS}": "\n".join(f"- {'your sheet' if len(sheets) == 1 else 'sheet ' + str(n)}, `runs/beings/coder/{s}.md` (in full, first);" for n, s in enumerate(sheets, 1)),
                 "{OUTPUT}": " and ".join(f"one `<imdb_id>.{s}.json` per work" for s in sheets), "{ORDER}": " Answer the first sheet for a work before the second." if len(sheets) > 1 else ""}.items():
        text = text.replace(k, v)
    rendered = RUNS / "beings" / run / "rendered/beings"
    rendered.mkdir(parents=True, exist_ok=True)
    (rendered / f"{agent}.md").write_text(text, encoding="utf-8")
    return agent


def make_val(beings):
    rng = random.Random(SEED)
    pilot = set(json.loads((RUNS / "being_pilot/works.json").read_text(encoding="utf-8")))
    pool = beings[~beings.imdb_id.isin(pilot) & (beings.breaks_free | beings.harms_maker) & (beings.part > 1)]
    ids = list(HARD)
    for subject, n in NEW.items():
        ids += rng.sample(sorted(set(pool[pool.subject == subject].imdb_id) - set(ids)), n)
    rng.shuffle(ids)
    works = list_works(beings[beings.imdb_id.isin(ids)])
    agents = [write_coder("val", arm, k + 1, c, ids[k * PER_CODER:(k + 1) * PER_CODER], works) for k in range(2) for arm in ARMS for c in (1, 2)]
    return {i: works[i] for i in ids}, agents


def make_main(beings, twice):
    """Two separate passes. Every work once in each; the works of the first `twice` batches of each pass by two coders. The passes are cut into different batches."""
    works = list_works(beings)
    agents = []
    for shift, arm in enumerate(("standing", "events")):
        order = sorted(works)
        random.Random(SEED + 1).shuffle(order)  # the same order for both, so that the works coded twice are the same
        batches = [order[k:k + PER_CODER] for k in range(0, len(order), PER_CODER)]
        for n, ids in enumerate(batches, 1):
            random.Random(SEED + 10 * n + shift).shuffle(ids)
            agents += [write_coder("main", arm, n, c, ids, works) for c in ((1, 2) if n <= twice else (1,))]
    return works, agents


def main():
    run = sys.argv[1]
    beings = read_beings()
    works, agents = make_val(beings) if run == "val" else make_main(beings, int(sys.argv[2]))
    (HERE / f"{run}_works.json").write_text(json.dumps(works, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / f"{run}_agents.txt").write_text("\n".join(agents) + "\n", encoding="utf-8")
    print(run, len(works), "works", sum(len(w["beings"]) for w in works.values()), "beings", len(agents), "coders;", sum(w["left_out"] for w in works.values()), "beings left out")


if __name__ == "__main__":
    main()
