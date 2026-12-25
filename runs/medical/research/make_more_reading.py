"""Prepare the agents' reading of the works added to the practitioners' draw: uv run runs/medical/research/make_more_reading.py [--dry-run]

Run once, after extend_practitioners.py and the local program. The rule of the first reading: every work where the local program names a
medical act, those it could not read or doubted, and a random tenth of the rest; but asked about treating and research apart, with
prompt_reading.md. Adds a round to reading.json, and writes more/episodes.json (files of each film or series, for the weights)."""

import csv
import json
import random
import sys
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "draw"), str(HERE.parent / "selection/scripts")]
from make_reading import BATCH, ROOT, TEXTS, ZIP, lines_of  # noqa: E402
from sample_pilot import read_scores  # noqa: E402

RUN, SEED = ROOT / "runs/shared/run_e", 20270204


def find_reason(answer: dict | None) -> str:
    if answer is None:
        return "not read by the local program"
    if "medical" in answer["driving_kinds"] + answer["background_kinds"] + answer["borderline_kinds"]:
        return "medical act named"
    if not answer["is_fiction"] or answer["readable"] == "no" or answer["file_matches_title"] == "no":
        return "file or fiction in doubt"
    return ""


def write_episodes(units: set[str]) -> None:
    trial = json.loads((ROOT / "runs/medical/trial_works.json").read_text(encoding="utf-8"))
    excluded = {i for i in json.dumps(trial).replace('"', " ").replace(",", " ").split() if i.startswith("tt")}
    count = Counter(r["unit"] for r in read_scores() if r["imdb"] not in excluded and r["year"].isdigit())
    (HERE / "more/episodes.json").write_text(json.dumps({u: count[u] for u in sorted(units)}, indent=1) + "\n", encoding="utf-8")


def main() -> None:
    reading = json.loads((HERE / "reading.json").read_text(encoding="utf-8"))
    if "more" in reading:
        raise SystemExit("already made")
    with (HERE / "more/sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        rows = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    local = {a["imdb"]: a for a in map(json.loads, (HERE / "more/qwen_acts.jsonl").read_text(encoding="utf-8").splitlines())}
    known = {i for r in reading["rounds"] for a in r["agents"] for i in a["works"]}
    why = {i: reason for i in rows if (reason := find_reason(local.get(i)))}
    rng = random.Random(SEED)
    rest = sorted(rows.keys() - why.keys())
    why |= dict.fromkeys(rng.sample(rest, round(len(rest) / 10)), "random tenth of the rest")
    ids = sorted(why.keys() - known)
    rng.shuffle(ids)
    print(dict(Counter(why.values())), "| already read for the other list:", len(why.keys() & known), "| to read:", len(ids), "| agents:", -(-len(ids) // BATCH),
          file=sys.stderr)
    if "--dry-run" in sys.argv:
        return
    write_episodes({r["unit"] for r in rows.values()})
    prompt, number, agents = (HERE / "prompt_reading.md").read_text(encoding="utf-8"), len(reading["rounds"]) + 1, []
    with zipfile.ZipFile(ZIP) as corpus:
        for n, k in enumerate(range(0, len(ids), BATCH), start=1):
            name, works, listed = f"reading-h{number}{n:02d}-c1", ids[k : k + BATCH], []
            for i in works:
                row = rows[i]
                (TEXTS / f"{i}.txt").write_text("\n".join(lines_of(corpus.read(row["member"]), row["member"])), encoding="utf-8")
                of = f", episode {row['season']}.{row['episode']} of {row['series_title']}" if row["series_title"] else ""
                listed.append(f"- {i} — {row['title']} ({row['year']}){of} — `cache/dialogues/{i}.txt`")
            out = f"runs/shared/run_e/reading/{name}"
            (ROOT / out / "scratch").mkdir(parents=True)
            text = prompt.format(name=name, root=ROOT, n=len(works), works="\n".join(listed), out=out)
            (RUN / "rendered/reading" / f"{name}.md").write_text(text, encoding="utf-8")
            agents.append({"name": name, "works": works})
            print(name)
    reading["rounds"].append({"agents": agents, "checks": []})
    reading["more"] = dict(sorted(why.items()))
    (HERE / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
