"""Prepare the agents' reading of the next 720 works, as the local model lets them in: uv run runs/nature_applied/make_more.py [--last] [--part last]

Each run takes the works answered since the last one, chosen as in make_reading.py, and writes full batches of 8; the rest wait. With --last,
when the local model has finished, it also takes the works it could not read, and the last batch may be short. Adds to reading_more.json.
--part last does the same for sample_last.tsv, into reading_last.json."""

import csv
import json
import sys
import zipfile
from pathlib import Path

from make_reading import BATCH, HERE, ROOT, RUN, TEXTS, ZIP, find_reason, lines_of


def main() -> None:
    last = "--last" in sys.argv
    part, prefix = ("last", "reading-r3") if "--part" in sys.argv else ("more", "reading-r2")
    with (HERE / f"sample_{part}.tsv").open(encoding="utf-8", newline="") as f:
        rows = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    text = (HERE / f"qwen_applied_{part}.jsonl").read_text(encoding="utf-8")
    local = {a["imdb"]: a for a in map(json.loads, text[: text.rfind("\n") + 1].splitlines())}  # a line being written is left for the next run
    path = HERE / f"reading_{part}.json"
    reading = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"why": {}, "agents": []}
    why = {i: reason for i in rows if i not in reading["why"] and (i in local or last) and (reason := find_reason(i, local.get(i)))}
    ids = list(why) if last else list(why)[: len(why) // BATCH * BATCH]
    prompt = (HERE / "prompt_reading.md").read_text(encoding="utf-8")
    with zipfile.ZipFile(ZIP) as corpus:
        for k in range(0, len(ids), BATCH):
            name, works, listed = f"{prefix}{len(reading['agents']) + 1:02d}-c1", ids[k : k + BATCH], []
            for i in works:
                row = rows[i]
                (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(row["member"]), row["member"])), encoding="utf-8")
                of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
                listed.append(f"- {i} — {row['title']} ({row['year']}){of} — `cache/dialogues/{i}.txt`")
            out = f"runs/shared/run_n/reading/{name}"
            (ROOT / out / "scratch").mkdir(parents=True, exist_ok=True)
            (RUN / "rendered/reading" / f"{name}.md").write_text(prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out), encoding="utf-8")
            reading["agents"].append({"name": name, "works": works})
            reading["why"] |= {i: why[i] for i in works}
            path.write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(local)} answered, {len(ids)} works in new batches, {len(reading['agents'])} agents in all")


if __name__ == "__main__":
    main()
