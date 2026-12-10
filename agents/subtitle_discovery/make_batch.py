"""Make the next batch of Qwen-cleared subtitle candidates for an Opus decision agent.

Usage (from the project root):
    uv run agents/subtitle_discovery/make_batch.py [--max-titles 12] [--no-fetch]
    uv run agents/subtitle_discovery/make_batch.py --pending      # how many cleared titles wait

Takes the titles in reading.jsonl that Qwen called fiction and in scope (any group, or borderline), drops
those already in a batch, in the database (or whose series is), or unknown to IMDb, groups the episodes
by series (a series group is never split across batches), and writes batches/bNNN/:
    input.json        the groups, with Qwen's verdict and the paths of the dialogue
    candidates.json   fetch_sources.py format, for the titles and the series of episode groups
Then it fetches the sources (fetch_sources.py --candidates), unless --no-fetch.
State: dispatched.json (IMDb ID -> batch). Prints the batch folder, or nothing when nothing is pending.
"""

import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "agents" / "subtitle_discovery"
READING = HERE / "reading.jsonl"
SCORES = HERE / "scores.tsv"
DISPATCHED = HERE / "dispatched.json"
BATCHES = HERE / "batches"
TITLES = ROOT / "data" / "titles"
TEXTS = ROOT / "data" / "cache" / "opus" / "texts"
BASICS = ROOT / "data" / "cache" / "imdb" / "title.basics.tsv.gz"

# Series that are versions of a work already in the database (re-edits), so their episodes are skipped.
SAME_WORK = {"tt5779830", "tt14028208"}   # Starhunter ReduX (re-edit of tt0250750); Clone High revival (covered by tt0305011)

TYPES = {"movie": "film", "tvMovie": "film", "short": "film", "video": "film", "tvShort": "film",
         "tvSpecial": "film", "tvEpisode": "episode", "tvSeries": "series", "tvMiniSeries": "series"}


def cleared(r: dict) -> bool:
    return r.get("is_fiction") is not False and bool(r["groups"] or r["borderline_groups"])


def series_info(ids: set[str]) -> dict[str, dict]:
    import gzip
    out = {}
    with gzip.open(BASICS, "rt", encoding="utf-8") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if p[0] in ids:
                out[p[0]] = {"title": p[2], "original_title": p[3], "year": p[5], "end_year": p[6],
                             "type": TYPES.get(p[1], p[1]), "genres": p[8]}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-titles", type=int, default=12)
    ap.add_argument("--no-fetch", action="store_true")
    ap.add_argument("--pending", action="store_true")
    args = ap.parse_args()

    dispatched = json.loads(DISPATCHED.read_text()) if DISPATCHED.exists() else {}
    ours = {p.stem for p in TITLES.glob("*.json")} | SAME_WORK
    with open(SCORES) as f:
        rows = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    reads = [json.loads(l) for l in READING.read_text().splitlines() if l.strip()]
    todo = []
    for r in reads:
        row = rows.get(r["imdb"])
        if not cleared(r) or r["imdb"] in dispatched or r["imdb"] in ours:
            continue
        if len(r["imdb"]) > 10 or not row or row["status"] != "new" or row["title"] in ("", "?"):
            continue
        if row["series"] and row["series"] in ours:
            continue
        todo.append((r, row))
    groups: dict[str, list] = {}
    for r, row in todo:
        groups.setdefault(row["series"] or r["imdb"], []).append((r, row))
    if args.pending:
        print(f"{len(todo)} cleared titles pending in {len(groups)} groups")
        return 0
    if not groups:
        return 0

    chosen, n = [], 0
    for key, members in groups.items():   # reading order: best-scoring first
        if chosen and n + len(members) > args.max_titles:
            continue
        chosen.append((key, members))
        n += len(members)
        if n >= args.max_titles:
            break

    BATCHES.mkdir(exist_ok=True)
    num = 1 + max([int(p.name[1:]) for p in BATCHES.glob("b[0-9]*")] or [0])
    out = BATCHES / f"b{num:03d}"
    out.mkdir()
    series = series_info({k for k, m in chosen if m[0][1]["series"]})
    input_groups, candidates = [], []
    for key, members in chosen:
        sr = members[0][1]["series"]
        group = {"series": ({"imdb_id": sr, **series.get(sr, {"title": members[0][1]["series_title"]}),
                             "in_database": "no"} if sr else "not_applicable"), "titles": []}
        if sr and sr in series:
            s = series[sr]
            candidates.append({"imdb_id": sr, "title": s["title"], "original_title": s["original_title"],
                               "year": int(s["year"]) if s["year"].isdigit() else 0, "type": "series"})
        for r, row in members:
            typ = TYPES.get(row["type"], row["type"])
            year = int(row["year"]) if row["year"].isdigit() else 0
            t = {"imdb_id": r["imdb"], "title": row["title"], "year": year, "type": typ,
                 "imdb_genres": row["genres"], "subtitle_score": float(row["score"]),
                 "dialogue": str((TEXTS / f"{r['imdb']}.txt.gz").relative_to(ROOT)),
                 "qwen": {k: r[k] for k in ("groups", "prominence", "nature_nurture", "borderline_groups",
                                            "genetic_elements", "evidence", "rationale", "confidence")}}
            c = {"imdb_id": r["imdb"], "title": row["title"], "original_title": row["title"], "year": year,
                 "type": typ}
            if typ == "episode":
                t.update(season=row["season"], episode=row["episode"])
                c.update(series_title=row["series_title"], season=row["season"], episode=row["episode"])
            group["titles"].append(t)
            candidates.append(c)
            dispatched[r["imdb"]] = out.name
        input_groups.append(group)
    (out / "input.json").write_text(json.dumps(input_groups, ensure_ascii=False, indent=1) + "\n")
    (out / "candidates.json").write_text(json.dumps(candidates, ensure_ascii=False, indent=1) + "\n")
    DISPATCHED.write_text(json.dumps(dispatched, indent=0) + "\n")
    if not args.no_fetch:
        subprocess.run(["uv", "run", "scripts/fetch_sources.py", "--candidates", str(out / "candidates.json")],
                       cwd=ROOT, stdout=open(out / "fetch.log", "w"), stderr=subprocess.STDOUT)
    print(out.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
