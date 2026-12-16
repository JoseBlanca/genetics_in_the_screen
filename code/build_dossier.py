"""Write a detailed dossier for each title with a local model (LM Studio), from cached sources.

Usage:
    uv run code/build_dossier.py [IMDB_ID ...] --model MODEL_ID [--force] [--url URL]

Reads works/sources/<imdb_id>/ (see fetch_sources.py) and writes
works/dossiers/<imdb_id>.md: a structured, source-grounded account of the
story, the people involved with genetics and how the work frames them. Dossiers
are evaluation material, not website content. Existing dossiers are skipped
unless --force is given. The model needs a context of at least 32k tokens.
"""

import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLES_DIR = ROOT / "works" / "entries"
SOURCES_DIR = ROOT / "works" / "sources"
DOSSIER_DIR = ROOT / "works" / "dossiers"

# Characters per source, by priority; the total keeps the prompt within ~20k tokens.
CAPS = [("wikipedia_en", 40_000), ("fandom", 20_000), ("wikipedia_es", 12_000), ("web", 10_000), ("wikipedia_", 10_000)]
TOTAL_CAP = 75_000

INSTRUCTIONS = """You write factual dossiers about films and TV shows for researchers who study how
genetics is portrayed on screen. Use ONLY the sources provided. After each factual claim, cite the
source label in square brackets, e.g. [wikipedia_en]. If the sources do not say something, write
"not stated in the sources"; never fill gaps from memory or guesswork. Sources may disagree: report
both versions and say which source says what. Write in English, in Markdown, using exactly these sections:

# {title} ({year})

## Synopsis
A detailed account of the whole story in order, including the ending (600-1500 words, less if the
sources are short). Name the characters.

## People involved with genetics or science
One bullet block per relevant character or organisation: anyone who does something genetic
(engineering, cloning, breeding or selection, genetic tests, sequencing, heredity studies or
experiments), any scientist, and anyone who funds or orders such work. For each give:
- **Role and profession** (as the work states it)
- **Employer or affiliation** (or "not stated")
- **Aims**: what they want, in their own words where the sources quote them
- **Methods**: what they actually do
- **How the work presents them**: hero, villain, sympathetic, ambivalent... and the evidence
  (what other characters say about them, how the story treats them, what critics say)
- **Fate**: what happens to them by the end

## Genetic elements
One bullet per genetic element (intervention, test, experiment, concept): what it is, who does it,
how, and its consequences in the story. Say explicitly if no genetic intervention happens.

## Science or medicine that is not genetics
Treatments, drugs, chemicals, radiation, surgery or magic that a reader might mistake for genetics.

## Framing and tone
Genre; how the story resolves; any explicit message about science or genetics; how critics read it,
if the sources say.

## Uncertainties
Gaps and contradictions in the sources.
"""


def load_sources(imdb_id: str) -> str:
    folder = SOURCES_DIR / imdb_id
    manifest = json.loads((folder / "manifest.json").read_text())
    used, total, blocks = set(), 0, []
    for prefix, cap in CAPS:
        for m in manifest:
            name = m["file"].removesuffix(".txt")
            if m["file"] in used or not name.startswith(prefix):
                continue
            # A title with few sources shares the whole budget among them (a season page or episode
            # guide can hold the plot far past the usual per-source cap).
            text = (folder / m["file"]).read_text(encoding="utf-8")[:max(cap, TOTAL_CAP // len(manifest))]
            text = text[:max(0, TOTAL_CAP - total)]
            if not text:
                continue
            used.add(m["file"])
            total += len(text)
            blocks.append(f"=== SOURCE [{name}] {m['url']} ===\n{text}")
    return "\n\n".join(blocks)


def call(url: str, model: str, system: str, user: str) -> str:
    body = {"model": model, "temperature": 0.2, "max_tokens": 9000, "reasoning_effort": "none",
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    req = urllib.request.Request(f"{url}/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=1800) as resp:
        data = json.load(resp)
    return data["choices"][0]["message"].get("content") or ""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--model", required=True)
    parser.add_argument("--url", default="http://localhost:1234/v1")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--candidates", type=Path, metavar="FILE",
                        help="write dossiers for candidate titles in FILE (see fetch_sources.py) instead of entries")
    parser.add_argument("--out-dir", type=Path, default=DOSSIER_DIR)
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    if args.candidates:
        from fetch_sources import candidate_entries
        entries = candidate_entries(args.candidates)
    else:
        entries = [json.loads(p.read_text()) for p in sorted(TITLES_DIR.glob("*.json"))]
    if args.ids:
        entries = [e for e in entries if e["imdb_id"] in args.ids]
    failed = 0
    for i, e in enumerate(entries, 1):
        imdb_id, title, year = e["imdb_id"], e["title"]["en"], e["year"]
        out = args.out_dir / f"{imdb_id}.md"
        if out.exists() and not args.force:
            continue
        if not (SOURCES_DIR / imdb_id / "manifest.json").exists():
            print(f"[{i}/{len(entries)}] {imdb_id} {title}: no sources fetched", flush=True)
            failed += 1
            continue
        sources = load_sources(imdb_id)
        if not sources:
            print(f"[{i}/{len(entries)}] {imdb_id} {title}: sources empty", flush=True)
            failed += 1
            continue
        kind = e["type"] + (f" of {e['episode']['series_title']}" if isinstance(e["episode"], dict) else "")
        system = INSTRUCTIONS.replace("{title}", title).replace("{year}", str(year))
        user = f"Title: {title} ({year}), {kind}. Original title: {e['title']['original']}.\n\n{sources}"
        start = time.monotonic()
        try:
            text = call(args.url, args.model, system, user)
        except Exception as exc:
            print(f"[{i}/{len(entries)}] {imdb_id} {title}: FAILED {exc}", flush=True)
            failed += 1
            continue
        if "## Synopsis" not in text:
            print(f"[{i}/{len(entries)}] {imdb_id} {title}: malformed output, not saved", flush=True)
            failed += 1
            continue
        urls = [m["url"] for m in json.loads((SOURCES_DIR / imdb_id / "manifest.json").read_text())]
        header = f"<!-- dossier: {imdb_id}; model: {args.model}; sources: {', '.join(urls)} -->\n"
        out.write_text(header + text.strip() + "\n", encoding="utf-8")
        print(f"[{i}/{len(entries)}] {imdb_id} {title}: {len(text.split())} words "
              f"({time.monotonic() - start:.0f} s)", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
