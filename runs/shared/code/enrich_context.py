"""What an enrichment agent or a scope checker needs to know about a title of a run.

Usage: uv run runs/shared/code/enrich_context.py --run RUN IMDB_ID [--episodes]

Prints the title, year and type (with the series for an episode), the dossier and enrichment
paths, the cached sources (works/sources/<id>/manifest.json), the dialogue available (our
folder, and the OPUS text cache), and for a series (with --episodes) every episode from the
IMDb dump with its id, season, number, title and whether dialogue and an episode dossier exist.
The title, year and type come from the run's works.json and the dossiers from its dossiers folder; the
entry, if the work has one, is not read: enrichment is evidence, written blind to the site's
evaluation (runs/shared/sheets/enrich_dossiers.md).
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys
from pathlib import Path

import run_settings as RS

ROOT = RS.ROOT
SOURCES = ROOT / "works/sources"
OPUS_TEXTS = ROOT / "cache/opus/texts"
IMDB = ROOT / "cache/imdb"
OPUS_MEMBERS = ROOT / "cache/opus/hits/members.json"
_members = None


def in_opus_zip(imdb_id: str) -> bool:
    global _members
    if _members is None:
        _members = json.loads(OPUS_MEMBERS.read_text()) if OPUS_MEMBERS.exists() else {}
    return imdb_id in _members


def dialogue(imdb_id: str) -> list[str]:
    out = []
    folder = SOURCES / imdb_id / "dialogue"
    for name, meta in (("opus_en.txt", "opus_meta.json"), ("opensubtitles_en.txt", "meta.json")):
        if (folder / name).exists():
            m = json.loads((folder / meta).read_text()) if (folder / meta).exists() else {}
            out.append(f"{(folder / name).relative_to(ROOT)} ({m.get('words', '?')} words, verified: {m.get('verified', '?')})")
    if (OPUS_TEXTS / f"{imdb_id}.txt.gz").exists():
        out.append(f"{(OPUS_TEXTS / f'{imdb_id}.txt.gz').relative_to(ROOT)} (OPUS cache, gzip; read with gzcat)")
    elif in_opus_zip(imdb_id):
        out.append(f"in the OPUS corpus: get it with `uv run code/subtitle_corpus.py get {imdb_id}`")
    return out


def episodes(series_id: str) -> list[dict]:
    eps = {}
    with gzip.open(IMDB / "title.episode.tsv.gz", "rt") as fh:
        next(fh)
        for line in fh:
            t, parent, s, n = line.rstrip("\n").split("\t")
            if parent == series_id:
                eps[t] = {"id": t, "season": s, "number": n}
    with gzip.open(IMDB / "title.basics.tsv.gz", "rt") as fh:
        next(fh)
        for line in fh:
            t = line.split("\t", 3)
            if t[0] in eps:
                eps[t[0]]["title"] = t[2]
    key = lambda e: (int(e["season"]) if e["season"].isdigit() else 999, int(e["number"]) if e["number"].isdigit() else 999)
    return sorted(eps.values(), key=key)


def series_of(episode_id: str) -> str:
    """Which series an episode is of, from the IMDb dump."""
    with gzip.open(IMDB / "title.episode.tsv.gz", "rt", encoding="utf-8") as fh:
        row = next((r for r in (line.rstrip("\n").split("\t") for line in fh) if r[0] == episode_id), None)
    if row is None:
        return "an episode; its series is not in the IMDb dump"
    with gzip.open(IMDB / "title.basics.tsv.gz", "rt", encoding="utf-8") as fh:
        title = next((r[2] for r in (line.split("\t", 3) for line in fh) if r[0] == row[1]), "title not known")
    return f"episode of {title} ({row[1]}), season {row[2]}, number {row[3]}"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("imdb_id")
    ap.add_argument("--run", required=True, type=Path)
    ap.add_argument("--episodes", action="store_true", help="for a series: list its episodes")
    a = ap.parse_args(argv)
    i = a.imdb_id
    works = {w["imdb_id"]: w for w in json.loads((a.run / "works.json").read_text(encoding="utf-8"))["works"]}
    if i not in works:
        print(f"{i}: not a work of {a.run}", file=sys.stderr)
        return 1
    e = works[i]
    dossiers = RS.read_settings(a.run).dossiers
    print(f"{i}: {e['title']} ({e['year']}), {e['type']}")
    if e["type"] == "episode":
        print(f"  {series_of(i)}")
    for label, p in (("dossier", dossiers / f"{i}.md"), ("enrichment", dossiers / f"{i}.enrichment.md")):
        print(f"  {label}: {p.relative_to(ROOT) if p.is_relative_to(ROOT) else p}{'' if p.exists() else ' (not yet)'}")
    man = SOURCES / i / "manifest.json"
    print("  sources:")
    for m in json.loads(man.read_text()) if man.exists() else []:
        print(f"    works/sources/{i}/{m['file']} ({m['chars']} chars) {m['url']}")
    d = dialogue(i)
    print("  dialogue:" + ("" if d else " none"))
    for x in d:
        print(f"    {x}")
    if a.episodes:
        if e["type"] != "series":
            print("  (not a series)")
            return 0
        eps = episodes(i)
        print(f"  episodes ({len(eps)}): id, season.number, title, dialogue, episode dossier")
        for x in eps:
            dd = "dialogue" if dialogue(x["id"]) else "-"
            ed = "dossier" if (dossiers / "episodes" / f"{x['id']}.md").exists() or (dossiers / f"{x['id']}.md").exists() else "-"
            print(f"    {x['id']} {x['season']}.{x['number']} {x.get('title', '?')} | {dd} | {ed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
