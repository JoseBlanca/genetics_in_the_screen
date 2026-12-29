"""Prepare the agents' reading of the first 500 works of the draw. Run once: uv run runs/nature_applied/make_reading.py [--dry-run]

Agents read the works the local model let in (is_applied), those it could not read, those where it saw such work but doubted the file or the
fiction, and one in ten of the rest, to see what it misses. The order is shuffled, and they are not told its answer or why a work is
read. Writes the dialogues to cache/dialogues/, the prompts to runs/shared/run_n/, and reading.json with the reason of each work."""

import csv
import json
import random
import sys
import zipfile
from collections import Counter
from collections.abc import Mapping
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "code"))
from judge_applied import is_applied  # noqa: E402
from subtitle_corpus import ZIP, lines_of  # noqa: E402

RUN, TEXTS = ROOT / "runs/shared/run_n", ROOT / "cache/dialogues"
SEED = 20270702
BATCH = 8  # as in the earlier readings
READ_SHARE = 0.1  # the same


def find_reason(imdb_id: str, answer: Mapping[str, object] | None) -> str:
    """Why agents read this work, "" when they do not."""
    if answer is None:
        return "not read by the local model"
    doubted = not answer["is_fiction"] or answer["readable"] == "no" or answer["file_matches_title"] == "no"
    if is_applied(answer):
        return "let in, file or fiction in doubt" if doubted else "let in"
    return "tenth of the rest" if random.Random(f"{SEED}-{imdb_id}").random() < READ_SHARE else ""


def main() -> None:
    with (HERE / "sample.tsv").open(encoding="utf-8", newline="") as f:
        rows = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    local = {a["imdb"]: a for a in map(json.loads, (HERE / "qwen_applied.jsonl").read_text(encoding="utf-8").splitlines())}
    why = {i: reason for i in rows if (reason := find_reason(i, local.get(i)))}
    ids = sorted(why)
    random.Random(SEED).shuffle(ids)
    print(dict(Counter(why.values())), "| to read:", len(ids), "| agents:", -(-len(ids) // BATCH), "| words:", sum(int(rows[i]["words"]) for i in ids))
    if "--dry-run" in sys.argv:
        return
    if (HERE / "reading.json").exists() or RUN.exists():
        raise SystemExit("already prepared")
    prompt = (HERE / "prompt_reading.md").read_text(encoding="utf-8")
    (RUN / "rendered/reading").mkdir(parents=True)
    agents = []
    with zipfile.ZipFile(ZIP) as corpus:
        for n, k in enumerate(range(0, len(ids), BATCH), start=1):
            name, works, listed = f"reading-r1{n:02d}-c1", ids[k : k + BATCH], []
            for i in works:
                row = rows[i]
                (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(row["member"]), row["member"])), encoding="utf-8")
                of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
                listed.append(f"- {i} — {row['title']} ({row['year']}){of} — `cache/dialogues/{i}.txt`")
            out = f"runs/shared/run_n/reading/{name}"
            (ROOT / out / "scratch").mkdir(parents=True)
            text = prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out)
            (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
            agents.append({"name": name, "works": works})
    (RUN / "launch.md").write_text("# Launch log: run_n\n\n| agent | model | date | result | tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    (HERE / "reading.json").write_text(json.dumps({"seed": SEED, "why": dict(sorted(why.items())), "agents": agents}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
