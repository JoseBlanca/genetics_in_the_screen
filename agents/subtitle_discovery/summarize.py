"""Summarise the subtitle discovery run: yield per reading window, decisions, added titles, doubts, leads.

Usage (from the project root):
    uv run agents/subtitle_discovery/summarize.py [--window 100] [--out agents/subtitle_discovery/summary.md]
"""

import argparse
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "agents" / "subtitle_discovery"
ADDED = ("added", "added_as_series")


def load(path: Path, default):
    try:
        return json.loads(path.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--window", type=int, default=100)
    ap.add_argument("--out", type=Path, default=HERE / "summary.md")
    args = ap.parse_args()

    order = HERE.joinpath("reading_order.txt").read_text().split()
    rank = {i: n for n, i in enumerate(order, 1)}
    reads = [json.loads(l) for l in HERE.joinpath("reading.jsonl").read_text().splitlines() if l.strip()]
    cleared = {r["imdb"] for r in reads if r.get("is_fiction") is not False and (r["groups"] or r["borderline_groups"])}
    decisions, doubts, leads, added = {}, [], [], []
    batches = sorted(HERE.glob("batches/b[0-9]*"))
    for b in batches:
        for d in load(b / "decisions.json", []):
            decisions[d["imdb_id"]] = {**d, "batch": b.name}
        doubts += [{**d, "batch": b.name} for d in load(b / "doubts.json", [])]
        leads += [{**d, "batch": b.name} for d in load(b / "leads.json", [])]
    seen_added = set()
    for d in decisions.values():
        if d["decision"] in ADDED and d["added_id"] not in seen_added:
            seen_added.add(d["added_id"])
            added.append(d)

    lines = ["# Subtitle discovery: run summary", ""]
    lines.append(f"Qwen read {len(reads)} titles; it cleared {len(cleared)}. Opus decided {len(decisions)} "
                 f"in {len(batches)} batches: {len(added)} entries added, {len(doubts)} doubts, {len(leads)} leads.")
    lines.append("")
    lines.append(f"## Yield per {args.window} titles read (reading order)")
    lines.append("")
    lines.append("| ranks | read | Qwen cleared | decided | added | doubt | rejected | other |")
    lines.append("|---|---|---|---|---|---|---|---|")
    by_window: dict[int, Counter] = {}
    for r in reads:
        w = (rank.get(r["imdb"], 0) - 1) // args.window
        c = by_window.setdefault(w, Counter())
        c["read"] += 1
        c["cleared"] += r["imdb"] in cleared
        d = decisions.get(r["imdb"])
        if d:
            c["decided"] += 1
            k = d["decision"]
            c["added" if k in ADDED else k if k in ("doubt", "rejected") else "other"] += 1
    for w in sorted(by_window):
        c = by_window[w]
        lines.append(f"| {w * args.window + 1}-{(w + 1) * args.window} | {c['read']} | {c['cleared']} | {c['decided']} "
                     f"| {c['added']} | {c['doubt']} | {c['rejected']} | {c['other']} |")
    lines.append("")
    lines.append("Decisions overall: " + ", ".join(f"{k} {v}" for k, v in
                                                  Counter(d["decision"] for d in decisions.values()).most_common()))
    lines.append("")
    lines.append(f"## Added ({len(added)})")
    lines.append("")
    for d in added:
        scope = ", ".join(d.get("groups", []))
        if "genetics" in d.get("groups", []):
            scope += f" ({d.get('prominence')})"
        lines.append(f"- {d['added_id']} {d['title']}{' [series]' if d['decision'] == 'added_as_series' else ''}: "
                     f"{scope}. {d['reason']}")
    lines.append("")
    lines.append(f"## Doubts for the curator ({len(doubts)})")
    lines.append("")
    for d in doubts:
        lines.append(f"- {d['imdb_id']} {d['title']} ({d.get('year', '')}): {d['question']} "
                     f"Suggestion: {d.get('suggestion', '')}")
    lines.append("")
    lines.append(f"## Leads ({len(leads)})")
    lines.append("")
    for d in leads:
        lines.append(f"- {d.get('imdb_id', 'unknown')} {d.get('title', '')}: {d.get('why', '')}")
    args.out.write_text("\n".join(lines) + "\n")
    print(f"{args.out.relative_to(ROOT)}: {len(added)} added, {len(doubts)} doubts, {len(leads)} leads")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
