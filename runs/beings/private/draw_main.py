"""The main run. `first`: 42 batches of the 416 works in random order, one coder a sheet, two in the first two batches. `second`: when all the first are coded, the works to code twice (plan_main.md).
Run once each: uv run runs/beings/private/draw_main.py first|second"""
import json
import random
import shutil
import sys

from draw_val2 import HERE, PROMPT, RUNS, SERIES, copy_files
from make import list_works, read_beings

SEED, SIZE, CHECKED, AT_RANDOM = 20270110, 10, 2, 60
MAIN = RUNS / "beings/main"
BREAKS = ("escapes", "rebels", "disobeys", "refuses_function", "harms_controller")


def write_folder(agent, sheet, order, works):
    folder = MAIN / "agents" / agent
    (folder / "files").mkdir(parents=True)
    (folder / "sheets").mkdir()
    shutil.copy(RUNS / f"beings/coder_v3/{sheet}.md", folder / "sheets")
    lines = []
    for i in order:
        files = copy_files(i, folder / "files")
        lines.append(f"- {i} · {works[i]['title']} ({works[i]['year']}, {works[i]['type']}): " + ", ".join(f"`{f}`" for f in files))
        lines += [f"  - being `{x['id']}`: {x['name']}. Made or changed: {x['how']}" for x in works[i]["beings"]]
    (folder / "task.json").write_text(json.dumps({"sheets": [sheet], "works": {i: [x["id"] for x in works[i]["beings"]] for i in order}}, indent=1), encoding="utf-8")
    text = PROMPT.replace("Another coder codes the same works independently.", "Other coders may code the same works independently.").replace("{SERIES}", SERIES if (folder / "files/episodes").exists() else "")
    for k, v in {"{AGENT}": agent, "{SHEET}": sheet, "{N}": str(len(order)), "{WORKS}": "\n".join(lines)}.items():
        text = text.replace(k, v)
    (folder / "prompt.md").write_text(text, encoding="utf-8")


def draw_first(beings, rng):
    works = list_works(beings)
    order = sorted(works)
    rng.shuffle(order)
    batches = [order[k:k + SIZE] for k in range(0, len(order), SIZE)]
    for n, batch in enumerate(batches, 1):
        for sheet in ("standing", "events"):
            for c in (1, 2) if n <= CHECKED else (1,):
                write_folder(f"{sheet}-b{n:02d}-c{c}", sheet, rng.sample(batch, len(batch)), works)
    (HERE / "main_works.json").write_text(json.dumps(works, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE / "main_batches.json").write_text(json.dumps(batches, indent=1) + "\n", encoding="utf-8")
    print(len(works), "works,", sum(len(w["beings"]) for w in works.values()), "beings,", len(batches), "batches")


def draw_second(beings, rng):
    works = json.loads((HERE / "main_works.json").read_text(encoding="utf-8"))
    batches = json.loads((HERE / "main_batches.json").read_text(encoding="utf-8"))
    said = {}
    for n in range(1, len(batches) + 1):
        for path in (MAIN / f"agents/events-b{n:02d}-c1/answers").glob("*.events.json"):
            w = json.loads(path.read_text(encoding="utf-8"))
            said[w["imdb_id"]] = any(b.get(k) in {"yes", "attempted"} for b in w["beings"] for k in BREAKS)
    assert said.keys() == works.keys()
    early = {i for b in batches[:CHECKED] for i in b}
    settled = set(beings[beings.breaks_free | beings.harms_maker].imdb_id)
    why = {i: "random at the start" if i in early else "settled" if i in settled else "first coder" if said[i] else "rest" for i in works}
    rest = sorted(i for i in works if why[i] == "rest")
    drawn = set(rng.sample(rest, AT_RANDOM))
    out = {i: {"group": why[i], "settled": i in settled, "first_coder": said[i], "twice": why[i] != "rest" or i in drawn, "probability": AT_RANDOM / len(rest) if why[i] == "rest" else 1} for i in works}
    (HERE / "main_second.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    ids = sorted(i for i in works if out[i]["twice"] and i not in early)
    rng.shuffle(ids)
    for n, k in enumerate(range(0, len(ids), SIZE), 51):
        for sheet in ("standing", "events"):
            write_folder(f"{sheet}-b{n}-c2", sheet, rng.sample(ids[k:k + SIZE], len(ids[k:k + SIZE])), works)
    print({w: sum(x["group"] == w for x in out.values()) for w in set(why.values())}, len(ids), "works to code again, besides the first", len(early))


if __name__ == "__main__":
    step = sys.argv[1]
    {"first": draw_first, "second": draw_second}[step](read_beings(), random.Random(SEED + (step == "second")))
