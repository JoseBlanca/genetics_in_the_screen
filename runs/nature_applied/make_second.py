"""A second, blind reader for the doubtful works of the first round. Run once: uv run runs/nature_applied/make_second.py [--dry-run]

Every usable work whose reader was not sure and answered central, relevant or mention: both sides of the line, so that the check cannot only
take works away. Works left out by the curator's rule on aliens (rules_draft.md) are not read again. The prompts are those of the first reading;
the readers are not told that there was one. Writes second.json."""

import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = ROOT / "runs/shared/run_n"
SEED, BATCH = 20270703, 8
ALIENS = {"The Arrival", "Juvenile", "Man of Steel"}  # the curator, 2026-12-28


def main() -> None:
    with (HERE / "sample.tsv").open(encoding="utf-8", newline="") as f:
        rows = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    chosen = {}
    for path in sorted((RUN / "reading").glob("reading-r1*-c1/*.applied.json")):
        a = json.loads(path.read_text(encoding="utf-8"))
        level = a["practice"]["relevance"]
        if a["is_fiction"] == "yes" and a["file"] in ("right", "partly") and a["sure"] == "no" and level != "none" and rows[a["imdb_id"]]["title"] not in ALIENS:
            chosen[a["imdb_id"]] = level
    ids = sorted(chosen)
    random.Random(SEED).shuffle(ids)
    print(dict(Counter(chosen.values())), "| agents:", -(-len(ids) // BATCH))
    if "--dry-run" in sys.argv:
        return
    if (HERE / "second.json").exists():
        raise SystemExit("already prepared")
    prompt = (HERE / "prompt_reading.md").read_text(encoding="utf-8")
    agents = []
    for n, k in enumerate(range(0, len(ids), BATCH), start=1):
        name, works = f"reading-s1{n:02d}-c2", ids[k : k + BATCH]
        listed = [f"- {i} — {rows[i]['title']} ({rows[i]['year']})"
                  + (f", episode {rows[i]['season']}.{rows[i]['episode']} of {rows[i]['series_title']}" if rows[i]["series_title"] else "")
                  + f" — `cache/dialogues/{i}.txt`" for i in works]
        out = f"runs/shared/run_n/reading/{name}"
        (ROOT / out / "scratch").mkdir(parents=True)
        (RUN / "rendered/reading" / f"{name}.md").write_text(prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out), encoding="utf-8")
        agents.append({"name": name, "works": works})
    (HERE / "second.json").write_text(json.dumps({"seed": SEED, "first": chosen, "agents": agents}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
