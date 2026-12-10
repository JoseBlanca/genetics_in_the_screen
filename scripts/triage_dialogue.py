"""Read candidates' dialogue with a local model (LM Studio) and decide their scope, best scores first.

    uv run scripts/triage_dialogue.py run OUT.jsonl --ids IDS_FILE [--model M] [--max-words N]
    uv run scripts/triage_dialogue.py report OUT.jsonl [--window 100]

IDS_FILE lists IMDb IDs in the order to read them (one per line). Dialogue comes from
data/cache/opus/texts/<id>.txt.gz (new titles) or data/sources/<id>/dialogue/ (our titles, used blind
for calibration). Title, year, type and genres come from agents/subtitle_discovery/scores.tsv.
The brief is agents/subtitle_discovery/brief.md, with the scope rules read from
agents/evaluate_titles.md ("What counts as genetic" and "Scope: groups and prominence"), so a change of
the rules there reaches this pass. Results are appended to OUT.jsonl, one line per title; titles
already in it are skipped, so a run can be stopped and resumed.

`report` gives the yield (titles in a group) per window of reading order, to decide when to stop.
"""

import argparse
import csv
import gzip
import json
import threading
from concurrent.futures import ThreadPoolExecutor
import re
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRIEF = ROOT / "agents" / "subtitle_discovery" / "brief.md"
RUBRIC = ROOT / "agents" / "evaluate_titles.md"
SCORES = ROOT / "agents" / "subtitle_discovery" / "scores.tsv"
TEXTS = ROOT / "data" / "cache" / "opus" / "texts"
SOURCES = ROOT / "data" / "sources"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subtitle_corpus import NET  # noqa: E402

GROUPS = ["genetics", "eugenics", "nature_nurture", "forensics"]
SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["is_fiction", "genetic_elements", "evidence", "rationale", "groups", "prominence", "nature_nurture",
                 "borderline_groups", "confidence"],
    "properties": {
        "is_fiction": {"type": "boolean"},
        "genetic_elements": {"type": "string"},
        "evidence": {"type": "array", "items": {"type": "string"}, "maxItems": 3},
        "rationale": {"type": "string"},
        "groups": {"type": "array", "items": {"enum": GROUPS}},
        "prominence": {"enum": ["plot_theme", "mention", "not_applicable"]},
        "nature_nurture": {"enum": ["nature", "nurture", "both", "not_applicable"]},
        "borderline_groups": {"type": "array", "items": {"enum": GROUPS}},
        "confidence": {"enum": ["high", "medium", "low"]},
    },
}


def section(text: str, heading: str) -> str:
    start = text.index(heading)
    end = text.find("\n## ", start + len(heading))
    return text[start:end if end > 0 else None].strip()


def system_prompt() -> str:
    rubric = RUBRIC.read_text()
    rules = "\n\n".join(section(rubric, h).replace("## ", "### ", 1)
                        for h in ("## What counts as genetic", "## Scope: groups and prominence"))
    # The evaluation paragraph is about rating, which this pass does not do.
    rules = re.sub(r"\n\*\*Evaluation:\*\*.*", "", rules, flags=re.S)
    return BRIEF.read_text().replace("{RULES}", rules)


def dialogue(imdb: str) -> str:
    path = TEXTS / f"{imdb}.txt.gz"
    if path.exists():
        with gzip.open(path, "rt", encoding="utf-8") as f:
            return f.read()
    for name in ("opus_en.txt", "opensubtitles_en.txt"):
        if (SOURCES / imdb / "dialogue" / name).exists():
            return (SOURCES / imdb / "dialogue" / name).read_text(encoding="utf-8")
    raise FileNotFoundError(imdb)


def shorten(text: str, max_words: int, keep: int = 40) -> str:
    """Whole dialogue if short enough; otherwise the lines around the genetic terms (widening the
    window while it fits), with '[...]' where lines are left out."""
    lines = text.splitlines()
    if len(text.split()) <= max_words:
        return text
    hits = [i for i, line in enumerate(lines) if NET.search(line)]
    best = None
    for width in (keep * 4, keep * 2, keep, keep // 2, 10, 4):
        wanted = sorted({j for i in hits for j in range(max(0, i - width), min(len(lines), i + width + 1))})
        if sum(len(lines[j].split()) for j in wanted) <= max_words:
            best = wanted
            break
    if best is None:  # even narrow windows are too long: take hits in order until full
        best, words = [], 0
        for i in hits:
            words += len(lines[i].split())
            if words > max_words:
                break
            best.append(i)
    out, prev = [], -2
    for j in best:
        if j != prev + 1:
            out.append("[...]")
        out.append(lines[j])
        prev = j
    if prev < len(lines) - 1:
        out.append("[...]")
    return "\n".join(out) + "\n"


def describe(row: dict) -> str:
    parts = [f"Title: {row['title']} ({row['year']})", f"IMDb type: {row['type']}", f"IMDb genres: {row['genres']}"]
    if row.get("series_title"):
        parts.insert(1, f"Series: {row['series_title']}, season {row['season']}, episode {row['episode']}")
    return "\n".join(parts)


def call(url: str, model: str, system: str, user: str) -> dict:
    body = {"model": model, "temperature": 0.2,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "response_format": {"type": "json_schema",
                                "json_schema": {"name": "scope", "strict": True, "schema": SCHEMA}}}
    req = urllib.request.Request(f"{url}/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as resp:
        data = json.load(resp)
    message = data["choices"][0]["message"]
    return json.loads(message.get("content") or message.get("reasoning_content") or "")


def load_rows() -> dict:
    with open(SCORES) as f:
        return {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}


def cmd_run(args) -> int:
    rows = load_rows()
    ids = [l.strip() for l in Path(args.ids).read_text().split() if l.strip()]
    done = set()
    if args.out.exists():
        done = {json.loads(l)["imdb"] for l in args.out.read_text().splitlines() if l.strip()}
    system = system_prompt()
    todo = [i for i in ids if i not in done][:args.limit or None]
    print(f"{len(todo)} titles to read ({len(done)} already done)", flush=True)
    lock = threading.Lock()
    counter = iter(range(1, len(todo) + 1))

    def read_one(imdb: str) -> None:
        row = rows.get(imdb, {"title": "?", "year": "?", "type": "?", "genres": "?"})
        text = shorten(dialogue(imdb), args.max_words)
        user = f"{describe(row)}\n\nDialogue:\n\n{text}"
        start = time.monotonic()
        try:
            result = call(args.url, args.model, system, user)
        except Exception as exc:
            with lock:
                print(f"[{next(counter)}/{len(todo)}] {imdb}: error {exc}", flush=True)
            return
        result = {"imdb": imdb, "title": row["title"], "series_title": row.get("series_title", ""),
                  "score": row.get("score", ""), "words_sent": len(text.split()),
                  "seconds": round(time.monotonic() - start), "model": args.model, **result}
        groups = "NOT FICTION" if result.get("is_fiction") is False else ",".join(result["groups"]) or (
            "borderline " + ",".join(result["borderline_groups"]) if result["borderline_groups"] else "out")
        with lock:
            out.write(json.dumps(result, ensure_ascii=False) + "\n")
            out.flush()
            print(f"[{next(counter)}/{len(todo)}] {imdb} {(row.get('series_title', '') + ' / ' if row.get('series_title') else '') + row['title']}"[:80]
                  + f": {groups} {result['prominence'] if 'genetics' in result['groups'] else ''} "
                  f"({result['confidence']}, {result['seconds']} s)", flush=True)

    with open(args.out, "a") as out, ThreadPoolExecutor(args.workers) as pool:
        list(pool.map(read_one, todo))
    return 0


CATEGORIES = ("plot_theme/eugenics", "nature_nurture", "mention", "forensics", "borderline", "out", "nonfiction")


def category(r: dict) -> str:
    if r.get("is_fiction") is False:
        return "nonfiction"
    if "genetics" in r["groups"] and r["prominence"] == "plot_theme" or "eugenics" in r["groups"]:
        return "plot_theme/eugenics"
    if "nature_nurture" in r["groups"]:
        return "nature_nurture"
    if "genetics" in r["groups"]:
        return "mention"
    if "forensics" in r["groups"]:
        return "forensics"
    if r.get("borderline_groups"):
        return "borderline"
    return "out"


def cmd_report(args) -> int:
    results = [json.loads(l) for l in args.out.read_text().splitlines() if l.strip()]
    print(f"{len(results)} titles read; mean {sum(r['seconds'] for r in results) / max(1, len(results)):.0f} s each")
    print(f"{'titles':>12} {'score':>12}  " + "  ".join(f"{c:>19}" for c in
          CATEGORIES))
    for s in range(0, len(results), args.window):
        win = results[s:s + args.window]
        c = Counter(category(r) for r in win)
        print(f"{s + 1:>5}-{s + len(win):<6} {win[0]['score']:>5}-{win[-1]['score']:<6}  " + "  ".join(
            f"{c[k]:>19}" for k in CATEGORIES))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("out", type=Path)
    r.add_argument("--ids", required=True)
    r.add_argument("--model", default="qwen/qwen3.6-27b")
    r.add_argument("--url", default="http://localhost:1234/v1")
    r.add_argument("--max-words", type=int, default=22000)
    r.add_argument("--limit", type=int, default=0)
    r.add_argument("--workers", type=int, default=1, help="parallel requests (LM Studio --parallel)")
    p = sub.add_parser("report")
    p.add_argument("out", type=Path)
    p.add_argument("--window", type=int, default=100)
    args = parser.parse_args()
    return {"run": cmd_run, "report": cmd_report}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
