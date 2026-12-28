"""Prepare the agents' reading of the mind's draw: uv run runs/mind/make_reading.py P1 P2 P3 P4 [--dry-run]

P1 to P4: how many works of the draw to look at in each period, from the first; run it again with larger numbers to go further.
Of those, agents read every work where the local program saw an act on somebody's mind, however little it mattered, or doubted the file or that
it is fiction, those it could not read, and one in ten of the rest, each work with its own chance, so that going further changes nothing already
chosen. Writes the dialogues, the prompts (runs/shared/run_m) and reading.json."""

import argparse
import csv
import json
import random
import sys
import zipfile
from collections import Counter
from collections.abc import Mapping
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "medical/draw"))  # its make_reading.py, not this file
sys.path.remove(str(HERE))
from make_reading import BATCH, ROOT, TEXTS, ZIP, lines_of  # noqa: E402

RUN, SEED = ROOT / "runs/shared/run_m", 20270502
KINDS = ("psychiatric", "psychological", "mind_not_stated")
PERIODS = ("before 1960", "1960-1989", "1990-2009", "2010 on")
TENTH = "random tenth of the rest"
READ_SHARE = 0.1  # as in the medical and naturalists' draws


def find_reason(imdb_id: str, answer: Mapping[str, object] | None) -> str:
    """Why agents read this work, "" when they do not."""
    if answer is None:
        return "not read by the local program"
    if any(answer[kind] != "none" for kind in KINDS):
        return "act on the mind seen"
    if not answer["is_fiction"] or answer["readable"] == "no" or answer["file_matches_title"] == "no":
        return "file or fiction in doubt"
    return TENTH if random.Random(f"{SEED}-{imdb_id}").random() < READ_SHARE else ""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("places", type=int, nargs=len(PERIODS))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    look = dict(zip(PERIODS, args.places, strict=True))
    with (HERE / "sample.tsv").open(encoding="utf-8", newline="") as f:
        rows = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    local = {a["imdb"]: a for a in map(json.loads, (HERE / "qwen_mind.jsonl").read_text(encoding="utf-8").splitlines())}
    path = HERE / "reading.json"
    reading = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"seed": SEED, "why": {}, "rounds": [], "new_files": {}}
    looked = [i for i, r in rows.items() if int(r["number"]) <= look[r["period"]]]
    why = {i: reason for i in looked if i not in reading["why"] and (reason := find_reason(i, local.get(i)))}
    ids, number = sorted(why), len(reading["rounds"]) + 1
    random.Random(SEED + number).shuffle(ids)
    print(dict(Counter(why.values())), "| looked at:", len(looked), "| to read:", len(ids), "| agents:", -(-len(ids) // BATCH),
          "| words:", sum(int(rows[i]["words"]) for i in ids))
    if args.dry_run or not ids:
        return
    prompt = (HERE / "prompt_reading.md").read_text(encoding="utf-8")
    (RUN / "rendered/reading").mkdir(parents=True, exist_ok=True)
    agents = []
    with zipfile.ZipFile(ZIP) as corpus:
        for n, k in enumerate(range(0, len(ids), BATCH), start=1):
            name, works, listed = f"reading-r{number}{n:02d}-c1", ids[k : k + BATCH], []
            for i in works:
                row = rows[i]
                (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(row["member"]), row["member"])), encoding="utf-8")
                of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
                listed.append(f"- {i} — {row['title']} ({row['year']}){of} — `cache/dialogues/{i}.txt`")
            out = f"runs/shared/run_m/reading/{name}"
            (ROOT / out / "scratch").mkdir(parents=True)
            text = prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out)
            (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
            agents.append({"name": name, "works": works})
    if not (RUN / "launch.md").exists():
        (RUN / "launch.md").write_text("# Launch log: run_m\n\n| agent | model | date | result | tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    reading["why"] = dict(sorted((reading["why"] | why).items()))
    reading["looked"] = look
    reading["rounds"].append({"agents": agents})
    path.write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
