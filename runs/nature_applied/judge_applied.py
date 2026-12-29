"""First reading of the draw of applied knowledge of nature with the local model: uv run runs/nature_applied/judge_applied.py [--ids tt1,tt2 --out FILE]

Reads sample.tsv and prompt_local.md, asks the model of LM Studio about each work, one at a time, and appends to qwen_applied.jsonl; works
already there are skipped, and a failed one is asked again by the next run. The model is not told the score. --ids reads chosen
works instead, to test the prompt."""

import argparse
import csv
import json
import sys
import time
import urllib.error
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "runs/medical/selection/scripts"), str(ROOT / "code")]
import judge  # noqa: E402
from sample_pilot import read_scores  # noqa: E402
from scan_applied import CLASSES  # noqa: E402
from subtitle_corpus import ZIP, lines_of  # noqa: E402

HERE = ROOT / "runs/nature_applied"
MODEL = "qwen/qwen3.6-35b-a3b"
KINDS = ["pest_control", "farming_forestry", "species_introduction", "wildlife_ecosystem_management", "conservation", "making_habitable", "one_animal"]
judge.PROPERTIES["applied"] = {
    "is_fiction": {"type": "boolean"}, "readable": {"enum": ["yes", "no"]}, "file_matches_title": judge.YES_NO,
    "story": judge.TEXT, "who_acts": judge.TEXT, "what_they_do": judge.TEXT, "knowledge_used": judge.TEXT,
    "acted_on": {"enum": ["nature", "people", "things", "nobody"]}, "knowledge_about": {"enum": ["living_nature", "human_health", "other", "none"]}, "without_it": judge.TEXT,
    "genetic": {"enum": ["yes", "partly", "no"]}, "kinds": {"type": "array", "items": {"enum": KINDS}}, "main_kind": {"enum": [*KINDS, "none"]},
    "relevance": {"enum": ["central", "relevant", "mention", "none"]}, "borderline": {"type": "boolean"}, "evidence": judge.EVIDENCE}


def is_applied(answer: dict) -> bool:
    """The curator's rule (2026-12-28): work on living nature that applies knowledge of living nature; genetic work is left out."""
    return (answer["acted_on"] == "nature" and answer["knowledge_about"] == "living_nature" and answer["genetic"] != "yes"
            and answer["main_kind"] != "none" and answer["relevance"] != "none")


def shorten(lines: list[str]) -> str:
    """The whole dialogue, or the opening, the end and the lines around the hits, up to the limit of words."""
    if sum(len(t.split()) for t in lines) <= judge.MAX_WORDS:
        return "\n".join(lines)
    hits = [i for i, t in enumerate(lines) if any(p.search(t) for p in CLASSES.values())]
    for width in (160, 80, 40, 20, 10, 4, 0):
        wanted = {*range(min(150, len(lines))), *range(max(0, len(lines) - 150), len(lines))}
        wanted |= {j for i in hits for j in range(max(0, i - width), min(len(lines), i + width + 1))}
        if sum(len(lines[j].split()) for j in wanted) <= judge.MAX_WORDS:
            break
    out, previous = [], -1
    for j in sorted(wanted):
        out += ["[...]"] * (j != previous + 1) + [lines[j]]
        previous = j
    return "\n".join(out)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ids", default="")
    parser.add_argument("--out", type=Path, default=HERE / "qwen_applied.jsonl")
    parser.add_argument("--sample", type=Path, default=HERE / "sample.tsv")
    args = parser.parse_args()
    if args.ids:
        wanted = args.ids.split(",")
        rows = [r for r in read_scores() if r["imdb"] in wanted]
    else:
        with args.sample.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
    done = {json.loads(line)["imdb"] for line in args.out.read_text(encoding="utf-8").splitlines()} if args.out.exists() else set()
    todo = [r for r in rows if r["imdb"] not in done]
    print(f"{len(todo)} to read, {len(done)} done", flush=True)
    system = (HERE / "prompt_local.md").read_text(encoding="utf-8")
    with zipfile.ZipFile(ZIP) as corpus:
        for row in todo:
            lines = lines_of(corpus.read(row["member"]), row["member"])
            head = f"Title: {row['title']} ({row['year']})\nIMDb type: {row['type']}\nIMDb genres: {row['genres']}\n"
            if row["series_title"]:
                head = f"Series: {row['series_title']}, season {row['season']}, episode {row['episode']}\n" + head
            start = time.monotonic()
            try:
                answer = judge.ask(MODEL, "applied", system, f"{head}\nDialogue:\n\n{shorten(lines)}")
            except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as err:
                print(f"{row['imdb']}: ERROR {err!r}", flush=True)
                continue
            seconds = round(time.monotonic() - start)
            with args.out.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"imdb": row["imdb"], "seconds": seconds, "model": MODEL, **answer}, ensure_ascii=False) + "\n")
            print(f"{row['imdb']} {row['title'][:40]}: {answer["relevance"]} {answer["main_kind"]} in {is_applied(answer)} fiction {answer['is_fiction']} {seconds} s", flush=True)


if __name__ == "__main__":
    main()
