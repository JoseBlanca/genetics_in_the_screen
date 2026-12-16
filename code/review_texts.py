"""Render entries as a readable Markdown file for reviewing their texts.

Usage:
    uv run code/review_texts.py [--out FILE] [--all] [IMDB_ID ...]

By default includes every entry with at least one unreviewed AI text;
--all includes every entry; IDs restrict it to those entries.
Default output: review/texts.md (git-ignored).
"""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLES_DIR = ROOT / "works" / "entries"


def text_block(label: str, value) -> list[str]:
    if isinstance(value, str):
        return [f"**{label}:** _{value}_", ""]
    status = "AI, not reviewed" if value["origin"] == "ai" and value["reviewed"] == "no" else value["origin"]
    lines = [f"**{label}** ({status}, {len(value['text'].split())} words)", "", value["text"], ""]
    if value["sources"]:
        lines += ["Sources: " + ", ".join(f"<{s}>" for s in value["sources"]), ""]
    return lines


def has_unreviewed_ai(entry: dict) -> bool:
    for field in ("plot", "genetics_summary"):
        for v in entry[field].values():
            if isinstance(v, dict) and v["origin"] == "ai" and v["reviewed"] == "no":
                return True
    return False


def render(entry: dict) -> list[str]:
    t = entry["title"]
    head = f"## {t['en']} ({entry['year']})"
    lines = [head, ""]
    meta = [f"`{entry['imdb_id']}`", entry["type"]]
    if entry["documentary"] == "yes":
        meta.append("documentary")
    if isinstance(entry["episode"], dict):
        e = entry["episode"]
        meta.append(f"{e['series_title']} S{e['season']}E{e['number']}")
    meta.append(f"original: {t['original']}")
    meta.append(f"es: {t['es']}")
    meta.append(f"[IMDb]({entry['links']['imdb']})")
    lines += [" · ".join(meta), ""]
    if isinstance(entry["image"], dict):
        lines += [f"![poster](../data/{entry['image']['file']})", ""]
    lines += text_block("Curator note (es)", entry["curator_note"]["es"])
    lines += text_block("Plot", entry["plot"]["en"])
    lines += text_block("Genetics", entry["genetics_summary"]["en"])
    lines += ["---", ""]
    return lines


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--out", type=Path, default=ROOT / "runs" / "archive" / "review" / "texts.md")
    args = parser.parse_args()

    entries = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(TITLES_DIR.glob("*.json"))]
    if args.ids:
        entries = [e for e in entries if e["imdb_id"] in args.ids]
    elif not args.all:
        entries = [e for e in entries if has_unreviewed_ai(e)]
    entries.sort(key=lambda e: (e["year"], e["title"]["en"]))

    lines = [f"# Texts to review ({len(entries)} entries)", ""]
    for entry in entries:
        lines += render(entry)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(entries)} entries to {args.out}")


if __name__ == "__main__":
    main()
