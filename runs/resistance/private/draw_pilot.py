"""The pilot: 20 cases, scientists and made beings mixed, each in a work of its own. Step 0 only: one preparer per ten cases names the act and copies the passages up to it.
Writes runs/resistance/pilot/agents/passages-b*/ and private/pilot_cases.json. Run once: uv run runs/resistance/private/draw_pilot.py"""
import json
import random
import shutil
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "beings/private"))
from draw_val2 import copy_files  # noqa: E402
from make import ROOT, RUNS, read_beings  # noqa: E402

SEED = 20261230
PROMPT = """You are preparer {AGENT} in the codification of fiction films and TV about genetics. Follow your task sheet exactly.

**Read:** first `sheets/passages.md`, in full. Then, case by case, the files listed with it, whole: a dossier and its enrichment (where it corrects the dossier, follow it).{SERIES} Work from the files, not from memory of the works. You have no other tool than reading and writing files in this folder; you need no other.

**Your cases ({N}):**
{CASES}

**Write**, in `answers/`: one `<case>.json` per case, and `feedback.md` (where the task was unclear or forced a choice; short). That every passage is word for word will be checked when you finish.

**Final message:** in under 100 words: the hardest calls.
"""
SERIES = " For a series, also the episode dossiers in `files/episodes/` for the episodes of the acts listed."


def pick_cases():
    rng, taken, cases = random.Random(SEED), set(json.loads((ROOT / "runs/beings/private/val2_works.json").read_text(encoding="utf-8"))), []
    scientists = pd.read_csv(RUNS / "beings/results/chain_scientists.csv", keep_default_na=False)
    beings = read_beings()
    free = beings[beings.breaks_free & (beings.part > 1)]
    both = set(zip(scientists.imdb_id, scientists.scientist)) & set(zip(free.imdb_id, free.being))
    scientists = scientists[[(r.imdb_id, r.scientist) not in both for r in scientists.itertuples()]].rename(columns={"scientist": "who"})
    free = free[[(r.imdb_id, r.being) not in both for r in free.itertuples()]].rename(columns={"being": "who"})
    held = beings[(beings.used_or_confined) & ~beings.breaks_free & ~beings.harms_maker & (beings.part > 1)].rename(columns={"being": "who"})
    read = scientists[scientists.reading != ""]
    strata = [  # the first reading is used only to have every sort in the pilot
        ("scientist, for the being", read[read.for_being == "yes"], 3), ("scientist, for other people", read[(read.for_others == "yes") & (read.for_being != "yes") & (read.for_self != "yes")], 2),
        ("scientist, for oneself", read[read.for_self == "yes"], 3), ("scientist, serves", scientists[(scientists.position == "serves") & (scientists.uses_confines_harms.astype(str).isin(["yes", "True"]))], 2),
        ("person made or changed, harms its maker", free[(free.mind == "person") & free.harms_maker], 2), ("person made or changed, no harm to its maker", free[(free.mind == "person") & ~free.harms_maker], 3),
        ("animal or creature, breaks free", free[free.mind != "person"], 3), ("being, held or used, does not break free", held[held.mind == "person"], 2)]
    for name, rows, n in strata:
        rows = rows[~rows.imdb_id.isin(taken)]
        for i in rng.sample(sorted(set(rows.imdb_id)), n):
            r = rows[rows.imdb_id == i].sort_values("who").iloc[0]
            taken.add(i)
            cases.append({"imdb_id": i, "who": r.who, "name": r["name"], "stratum": name})
    rng.shuffle(cases)
    return [{"case": f"c{n:02d}"} | c for n, c in enumerate(cases, 1)]


def main():
    cases = pick_cases()
    for b in (1, 2):
        batch = cases[b - 1::2]
        folder = RUNS / f"resistance/pilot/agents/passages-b{b}"
        (folder / "files").mkdir(parents=True)
        (folder / "sheets").mkdir()
        shutil.copy(RUNS / "resistance/coder/passages.md", folder / "sheets")
        lines = []
        for c in batch:
            files = copy_files(c["imdb_id"], folder / "files")
            facts = json.loads((ROOT / "works/codings" / c["imdb_id"] / "facts.json").read_text(encoding="utf-8"))
            lines.append(f"- {c['case']}: **{c['name']}**. Files: " + ", ".join(f"`{f}`" for f in files) + ". Their acts:")
            for a in facts["actions"]:
                if c["who"] in a["agents"]:
                    said = a["evidence"] if isinstance(a["evidence"], str) else a["evidence"][0]
                    lines.append(f"  - {a['order']} · {a['act']} · {said}")
        (folder / "task.json").write_text(json.dumps({"sheets": ["passages"], "cases": [c["case"] for c in batch]}, indent=1), encoding="utf-8")
        text = PROMPT.replace("{SERIES}", SERIES if (folder / "files/episodes").exists() else "")
        for k, v in {"{AGENT}": folder.name, "{N}": str(len(batch)), "{CASES}": "\n".join(lines)}.items():
            text = text.replace(k, v)
        (folder / "prompt.md").write_text(text, encoding="utf-8")
    (HERE / "pilot_cases.json").write_text(json.dumps(cases, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for c in cases:
        print(*c.values(), sep=" | ")


if __name__ == "__main__":
    main()
