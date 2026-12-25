"""Prepare the agents' reading of the naturalists' draw: uv run runs/nature/make_reading.py [--dry-run]   (run once)

Every work where the local program saw somebody study nature, however little it mattered, or doubted the file or that it is fiction, those
it could not read, and a random tenth of the rest. Writes the dialogues, the prompts (runs/shared/run_f) and reading.json."""

import csv
import json
import random
import sys
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "medical/draw"))
from make_reading import BATCH, ROOT, TEXTS, ZIP, lines_of  # noqa: E402

RUN, SEED = ROOT / "runs/shared/run_f", 20270302


def find_reason(answer: dict | None) -> str:
    if answer is None:
        return "not read by the local program"
    if answer["relevance"] != "none":
        return "study of nature seen"
    if not answer["is_fiction"] or answer["readable"] == "no" or answer["file_matches_title"] == "no":
        return "file or fiction in doubt"
    return ""


def main() -> None:
    if (HERE / "reading.json").exists():
        raise SystemExit("already made")
    with (HERE / "sample.tsv").open(encoding="utf-8", newline="") as f:
        rows = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    local = {a["imdb"]: a for a in map(json.loads, (HERE / "qwen_nature.jsonl").read_text(encoding="utf-8").splitlines())}
    why = {i: reason for i in rows if (reason := find_reason(local.get(i)))}
    rng = random.Random(SEED)
    rest = sorted(rows.keys() - why.keys())
    why |= dict.fromkeys(rng.sample(rest, round(len(rest) / 10)), "random tenth of the rest")
    ids = sorted(why)
    rng.shuffle(ids)
    print(dict(Counter(why.values())), "| to read:", len(ids), "| agents:", -(-len(ids) // BATCH))
    if "--dry-run" in sys.argv:
        return
    prompt = (HERE / "prompt_reading.md").read_text(encoding="utf-8")
    (RUN / "rendered/reading").mkdir(parents=True)
    agents = []
    with zipfile.ZipFile(ZIP) as corpus:
        for number, k in enumerate(range(0, len(ids), BATCH), start=1):
            name, works, listed = f"reading-a{number:02d}-c1", ids[k : k + BATCH], []
            for i in works:
                row = rows[i]
                (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(row["member"]), row["member"])), encoding="utf-8")
                of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
                listed.append(f"- {i} — {row['title']} ({row['year']}){of} — `cache/dialogues/{i}.txt`")
            out = f"runs/shared/run_f/reading/{name}"
            (ROOT / out / "scratch").mkdir(parents=True)
            text = prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out)
            (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
            agents.append({"name": name, "works": works})
    (RUN / "launch.md").write_text("# Launch log: run_f\n\n| agent | model | date | result | tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    reading = {"seed": SEED, "why": dict(sorted(why.items())), "rounds": [{"agents": agents}], "new_files": {}}
    (HERE / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
