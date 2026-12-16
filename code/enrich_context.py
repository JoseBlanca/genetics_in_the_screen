"""What an enrichment agent needs to know about a title, without opening its entry.

Usage: uv run code/enrich_context.py IMDB_ID [--episodes]

Prints the title, year and type (with the series for an episode), the dossier and enrichment
paths, the cached sources (works/sources/<id>/manifest.json), the dialogue available (our
folder, and the OPUS text cache), and for a series (with --episodes) every episode from the
IMDb dump with its id, season, number, title and whether dialogue and an episode dossier exist.
The entry itself (ratings, themes, the curator's notes) is never shown: enrichment is evidence,
written blind to the site's evaluation (docs/agent_docs/enrich_dossiers.md).
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "works/entries"
SOURCES = ROOT / "works/sources"
DOSSIERS = ROOT / "works/dossiers"
EPISODE_DOSSIERS = DOSSIERS / "episodes"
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


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("imdb_id")
    ap.add_argument("--episodes", action="store_true", help="for a series: list its episodes")
    a = ap.parse_args(argv)
    i = a.imdb_id
    path = ENTRIES / f"{i}.json"
    if not path.exists():
        print(f"{i}: no entry", file=sys.stderr)
        return 1
    e = json.loads(path.read_text())
    title = e["title"].get("en") or e["title"].get("original")
    print(f"{i}: {title} ({e.get('year')}), {e['type']}")
    ep = e.get("episode")
    if isinstance(ep, dict):
        print(f"  episode of {ep.get('series_title')} ({ep.get('series_imdb_id')}), season {ep.get('season')}, number {ep.get('number')}")
    for label, p in (("dossier", DOSSIERS / f"{i}.md"), ("enrichment", DOSSIERS / f"{i}.enrichment.md")):
        print(f"  {label}: {p.relative_to(ROOT)}{'' if p.exists() else ' (not yet)'}")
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
            ed = "dossier" if (EPISODE_DOSSIERS / f"{x['id']}.md").exists() or (DOSSIERS / f"{x['id']}.md").exists() else "-"
            print(f"    {x['id']} {x['season']}.{x['number']} {x.get('title', '?')} | {dd} | {ed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
