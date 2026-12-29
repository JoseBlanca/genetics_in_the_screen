"""P4 of plan_main.md: the order of the first sign and the first breaking away, for coders who are given two unnamed events, A and B, in a random order. Two coders a batch. Only beings whose first sign is an event
(from_the_start needs no judge: it comes before). From the first coders' answers. Run once, when the first coding is complete: uv run runs/beings/private/draw_order.py"""
import json
import random
import shutil

from check_v2 import HAPPENED
from draw_main import HERE, MAIN, PROMPT, RUNS, SERIES, SIZE, copy_files
from main_data import BREAKS as OWN
from main_data import read

SEED = 20270125
rng = random.Random(SEED)
works = json.loads((HERE / "main_works.json").read_text(encoding="utf-8"))
s, e = read("standing", "c1"), read("events", "c1")
both = [k for k in s.index.intersection(e.index) if s.applies[k] == e.applies[k] == "yes" and any(e.loc[k, b] in HAPPENED for b in OWN)]
print(len(both), "beings break away;", "from the start:", sum(s.first_sign[k] == "from_the_start" for k in both), "; no sign:", sum(s.first_sign[k] == "none" for k in both))
pairs = {}
for k in both:
    if s.first_sign[k] not in {"none", "from_the_start"}:
        sign_is = rng.choice("AB")
        pairs.setdefault(k[0], {})[k[1]] = {"sign_is": sign_is, "A": s.first_sign[k] if sign_is == "A" else e.first_break[k], "B": e.first_break[k] if sign_is == "A" else s.first_sign[k]}
(HERE / "main_order.json").write_text(json.dumps(pairs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
ids = sorted(pairs)
rng.shuffle(ids)
for n, k in enumerate(range(0, len(ids), SIZE), 1):
    for c in (1, 2):
        agent, order = f"order-b{n:02d}-c{c}", rng.sample(ids[k:k + SIZE], len(ids[k:k + SIZE]))
        folder = MAIN.parent / "main_order/agents" / agent
        (folder / "files").mkdir(parents=True)
        (folder / "sheets").mkdir()
        shutil.copy(RUNS / "beings/coder_v3/order.md", folder / "sheets")
        lines = []
        for i in order:
            files = copy_files(i, folder / "files")
            lines.append(f"- {i} · {works[i]['title']} ({works[i]['year']}, {works[i]['type']}): " + ", ".join(f"`{f}`" for f in files))
            names = {x["id"]: x["name"] for x in works[i]["beings"]}
            lines += [f"  - being `{b}`: {names[b]}\n    - A: {x['A']}\n    - B: {x['B']}" for b, x in pairs[i].items()]
        (folder / "task.json").write_text(json.dumps({"sheets": ["order"], "works": {i: list(pairs[i]) for i in order}}, indent=1), encoding="utf-8")
        text = PROMPT.replace("{SERIES}", SERIES if (folder / "files/episodes").exists() else "")
        for a, v in {"{AGENT}": agent, "{SHEET}": "order", "{N}": str(len(order)), "{WORKS}": "\n".join(lines)}.items():
            text = text.replace(a, v)
        (folder / "prompt.md").write_text(text, encoding="utf-8")
print(sum(len(x) for x in pairs.values()), "beings in", len(ids), "works to order;", -(-len(ids) // SIZE), "batches, two coders each")
