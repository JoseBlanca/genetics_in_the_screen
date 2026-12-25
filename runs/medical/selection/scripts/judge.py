"""Judge the pilot titles from their dialogue with the local Qwen model (LM Studio).

    uv run runs/medical/selection/scripts/judge.py acts|dna [--workers 1] [--limit N]

Reads runs/medical/selection/pilot/sample_<task>.tsv and prompt_<task>.md, the dialogue from the OPUS zip, and
the hit lines of cache/medical/scan/ (to shorten the few very long dialogues around them). Appends to
pilot/qwen_<task>.jsonl; titles already there are skipped. The model is not told the score group.
"""

import argparse
import csv
import json
import sys
import threading
import time
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from subtitle_corpus import ZIP, lines_of  # noqa: E402

from nets import ANY, ANIMALS, MEDICINE_CLINICAL, MIND  # noqa: E402

PILOT = ROOT / "runs" / "medical" / "selection" / "pilot"
MODELS = ("qwen/qwen3.6-27b", "qwen/qwen3.6-35b-a3b")
URL = "http://localhost:1234/v1/chat/completions"
MAX_WORDS = 15000
MAX_TOKENS = 5000  # an answer that runs on is cut, fails to parse, and is reported as an error
YES_NO = {"enum": ["yes", "partly", "no", "cannot_tell"]}
TEXT = {"type": "string"}
EVIDENCE = {"type": "array", "items": TEXT, "maxItems": 3}
KINDS = {"type": "array", "items": {"enum": [
    "medical", "psychiatric", "psychological", "mind_not_stated", "profiler", "veterinary", "animal_experiment",
    "dead_bodies", "assisted_reproduction", "genetic"]}}
PROPERTIES = {
    "acts": {
        "is_fiction": {"type": "boolean"}, "readable": {"enum": ["yes", "no"]}, "file_matches_title": YES_NO,
        "story": TEXT, "main_story_in_one_line": TEXT, "acts": TEXT, "turning_act": TEXT, "driving_kinds": KINDS, "background_kinds": KINDS,
        "borderline_kinds": KINDS,
        "therapist_said_to_be": {"enum": ["psychiatrist", "psychologist", "both", "not_stated", "nobody"]},
        "therapist_words": TEXT, "evidence": EVIDENCE},
    "dna": {
        "is_fiction": {"type": "boolean"}, "readable": {"enum": ["yes", "no"]}, "file_matches_title": YES_NO,
        "story": TEXT, "identification_use": TEXT, "without_it": TEXT, "evidence": EVIDENCE,
        "identification": {"enum": ["plot_point", "passing", "none"]},
        "identification_kind": {"type": "array", "items": {"enum": ["crime", "paternity_or_kin", "remains", "other"]}},
        "other_genetics": {"enum": ["plot", "passing", "none"]},
        "borderline": {"type": "boolean"}},
}


def shorten(lines: list[str], task: str) -> str:
    """The whole dialogue, or the opening, the end and the lines around the hits, up to MAX_WORDS."""
    if sum(len(t.split()) for t in lines) <= MAX_WORDS:
        return "\n".join(lines)
    patterns = (*MEDICINE_CLINICAL.values(), *MIND.values(), *ANIMALS.values()) if task == "acts" else (ANY["dna"],)
    hits = [i for i, t in enumerate(lines) if any(p.search(t) for p in patterns)]
    for width in (160, 80, 40, 20, 10, 4, 0):
        wanted = set(range(150)) | set(range(len(lines) - 150, len(lines)))
        for i in hits:
            wanted |= set(range(max(0, i - width), min(len(lines), i + width + 1)))
        if sum(len(lines[j].split()) for j in wanted) <= MAX_WORDS or width == 0:
            break
    out, previous = [], -1
    for j in sorted(wanted):
        if j != previous + 1:
            out.append("[...]")
        out.append(lines[j])
        previous = j
    return "\n".join(out)


def ask(model: str, task: str, system: str, user: str) -> dict:
    schema = {"type": "object", "additionalProperties": False, "required": list(PROPERTIES[task]),
              "properties": PROPERTIES[task]}
    body = {"model": model, "temperature": 0.2, "max_tokens": MAX_TOKENS,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "response_format": {"type": "json_schema", "json_schema": {"name": task, "strict": True, "schema": schema}}}
    request = urllib.request.Request(URL, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=600) as response:
        message = json.load(response)["choices"][0]["message"]
    return json.loads(message.get("content") or message.get("reasoning_content") or "")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=sorted(PROPERTIES))
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--model", choices=MODELS, default=MODELS[0])
    parser.add_argument("--dir", type=Path, default=PILOT, help="folder of the sample and the answers")
    parser.add_argument("--prompt", type=Path, help="another prompt than the pilot's")
    args = parser.parse_args()
    system = (args.prompt or PILOT / f"prompt_{args.task}.md").read_text(encoding="utf-8")
    with open(args.dir / f"sample_{args.task}.tsv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    out_path = args.dir / f"qwen_{args.task}.jsonl"
    done = set()
    if out_path.exists():
        done = {json.loads(line)["imdb"] for line in out_path.read_text(encoding="utf-8").splitlines()}
    todo = [r for r in rows if r["imdb"] not in done][: args.limit or None]
    print(f"{len(todo)} to read, {len(done)} done", flush=True)
    lock = threading.Lock()

    def judge(row: dict[str, str]) -> None:
        with zipfile.ZipFile(ZIP) as zf:
            lines = lines_of(zf.read(row["member"]), row["member"])
        head = f"Title: {row['title']} ({row['year']})\nIMDb type: {row['type']}\nIMDb genres: {row['genres']}\n"
        if row["series_title"]:
            head = f"Series: {row['series_title']}, season {row['season']}, episode {row['episode']}\n" + head
        start = time.monotonic()
        try:
            answer = ask(args.model, args.task, system, f"{head}\nDialogue:\n\n{shorten(lines, args.task)}")
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as err:
            # left out of the output, so that the next run asks again
            print(f"{row['imdb']}: ERROR {err!r}", flush=True)
            return
        record = {"imdb": row["imdb"], "seconds": round(time.monotonic() - start), "model": args.model, **answer}
        with lock, open(out_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        print(f"{row['imdb']} {row['title'][:40]}: {answer.get('driving_kinds', answer.get('identification'))} "
              f"{answer.get('other_genetics', answer.get('therapist_said_to_be'))} {record['seconds']} s", flush=True)

    with ThreadPoolExecutor(args.workers) as pool:
        list(pool.map(judge, todo))


if __name__ == "__main__":
    main()
