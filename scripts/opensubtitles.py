"""Subtitles (the dialogue) of the titles, from the OpenSubtitles REST API.

Credentials: a KEY=VALUE file with OPENSUBTITLES_API_KEY, OPENSUBTITLES_USERNAME and
OPENSUBTITLES_PASSWORD, at ~/.config/opensubtitles/credentials or the path in $OPENSUBTITLES_CREDENTIALS. Never commit it.

    uv run scripts/opensubtitles.py search      # which titles have subtitles (free: searches use no quota)
    uv run scripts/opensubtitles.py download    # download as many as today's quota allows (20 a day, free account)
    uv run scripts/opensubtitles.py status      # how many are available, downloaded, still to do
    uv run scripts/opensubtitles.py verify ID yes|no   # after reading the dialogue against the dossier

Uploaders mislabel files (a "S01E05" that is really episode 6), so every download starts as
`verified: pending` and must be checked against the dossier. `verify ID no` blocks that file and puts
the title back in the queue, where the next candidate is tried.

`search` writes agents/subtitles/availability.json. `download` takes the titles in priority order
(episodes first, then films with the thinnest sources) and writes, for each,
data/sources/<imdb_id>/dialogue/:
    opensubtitles_en.srt   the subtitle file as downloaded
    opensubtitles_en.txt   the dialogue alone (no numbers, timings or formatting tags)
    meta.json              which subtitle was chosen and why
The dialogue folder is not in the sources manifest, so dossier builds don't use it yet.
Series entries are only counted by `search`: which of their episodes to fetch is decided later.
All network access goes through webget.
"""

import argparse
import html
import json
import unicodedata
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from webget import get, post_json  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TITLES_DIR = ROOT / "data" / "titles"
SOURCES_DIR = ROOT / "data" / "sources"
OUT_DIR = ROOT / "agents" / "subtitles"
AVAILABILITY = OUT_DIR / "availability.json"
CREDENTIALS = Path(os.environ.get("OPENSUBTITLES_CREDENTIALS", Path.home() / ".config" / "opensubtitles" / "credentials"))
API = "https://api.opensubtitles.com/api/v1"
LANG = "en"


def credentials() -> dict:
    if not CREDENTIALS.exists():
        sys.exit(f"No credentials file at {CREDENTIALS}")
    return dict(line.strip().split("=", 1) for line in CREDENTIALS.read_text().splitlines() if "=" in line)


def api_headers(cred: dict, token: str = "") -> dict:
    headers = {"Api-Key": cred["OPENSUBTITLES_API_KEY"]}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def search(cred: dict, **params) -> dict:
    # The API wants its parameters sorted and lower case (it redirects otherwise).
    return json.loads(get(f"{API}/subtitles", dict(sorted(params.items())), headers=api_headers(cred)))


def numeric(imdb_id: str) -> str:
    return str(int(imdb_id.removeprefix("tt")))


def entries() -> list[dict]:
    out = []
    for path in sorted(TITLES_DIR.glob("*.json")):
        e = json.loads(path.read_text())
        if e.get("documentary") == "yes":
            continue
        out.append(e)
    return out


def rank(item: dict) -> tuple:
    """Best subtitle first: human-made, one file, hearing-impaired (sound cues, sometimes speakers), most used."""
    a = item["attributes"]
    return (not (a.get("ai_translated") or a.get("machine_translated")), len(a["files"]) == 1,
            bool(a.get("hearing_impaired")), bool(a.get("from_trusted")), a.get("download_count", 0))


def candidates(result: dict) -> list[dict]:
    rows = []
    for item in sorted(result.get("data", []), key=rank, reverse=True):
        a = item["attributes"]
        rows.append({"file_ids": [f["file_id"] for f in a["files"]], "release": a.get("release", ""),
                     "download_count": a.get("download_count", 0),
                     "hearing_impaired": "yes" if a.get("hearing_impaired") else "no",
                     "machine_translated": "yes" if (a.get("ai_translated") or a.get("machine_translated")) else "no",
                     "feature_title": a.get("feature_details", {}).get("title", ""),
                     "feature_year": a.get("feature_details", {}).get("year", 0)})
    return rows


# Matches checked by hand and found to be another work: never download these.
WRONG_MATCH = {
    "tt0093815": "Life Story (1987): the API's match is the documentary 'What Makes an Animal Smart?'",
}


def norm(text: str) -> str:
    text = unicodedata.normalize("NFKD", html.unescape(text)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", text)


def title_matches(entry: dict, feature_title: str) -> bool:
    names = {norm(v) for v in entry["title"].values() if isinstance(v, str)} - {""}
    found = norm(re.sub(r"\(\d+\)$", "", feature_title))
    return bool(found) and any(n in found or found in n for n in names)


def episode_candidates(cred: dict, e: dict, res: dict) -> tuple[dict, list[dict]]:
    """An episode's subtitles, checked by title: OpenSubtitles sometimes files them under the wrong
    episode ID. When the ID search finds another episode, search by series, season and number."""
    good = [c for c in candidates(res) if title_matches(e, c["feature_title"])]
    if good:
        return res, good
    ep = e.get("episode", {})
    if ep.get("series_imdb_id") and ep.get("season") and ep.get("number"):
        res = search(cred, episode_number=ep["number"], languages=LANG,
                     parent_imdb_id=numeric(ep["series_imdb_id"]), season_number=ep["season"])
        good = [c for c in candidates(res) if title_matches(e, c["feature_title"])]
    return res, good


def cmd_search(args) -> int:
    cred = credentials()
    found = json.loads(AVAILABILITY.read_text()) if AVAILABILITY.exists() else {}
    todo = [e for e in entries() if (e["imdb_id"] in args.ids if args.ids else (args.redo or e["imdb_id"] not in found))]
    print(f"{len(todo)} titles to search", flush=True)
    for i, e in enumerate(todo, 1):
        imdb_id, kind = e["imdb_id"], e["type"]
        if kind == "series":
            res = search(cred, parent_imdb_id=numeric(imdb_id), languages=LANG)
            row = {"type": kind, "en_subtitles": res.get("total_count", 0), "candidates": []}
        elif kind == "episode":
            res, good = episode_candidates(cred, e, search(cred, imdb_id=numeric(imdb_id), languages=LANG))
            row = {"type": kind, "en_subtitles": len(good), "candidates": good[:5]}
        else:
            res = search(cred, imdb_id=numeric(imdb_id), languages=LANG)
            row = {"type": kind, "en_subtitles": res.get("total_count", 0), "candidates": candidates(res)[:5]}
            if imdb_id in WRONG_MATCH:
                row.update(en_subtitles=0, candidates=[], wrong_match=WRONG_MATCH[imdb_id])
        if row["en_subtitles"] == 0:
            other = search(cred, imdb_id=numeric(imdb_id)) if kind != "series" else \
                search(cred, parent_imdb_id=numeric(imdb_id))
            row["other_languages"] = sorted({d["attributes"].get("language", "") for d in other.get("data", [])} - {""})
        found[imdb_id] = row
        print(f"[{i}/{len(todo)}] {imdb_id} {kind}: {row['en_subtitles']} en"
              + (f", other: {','.join(row.get('other_languages', [])) or 'none'}" if row["en_subtitles"] == 0 else ""),
              flush=True)
        if i % 25 == 0:
            save_json(AVAILABILITY, found)
    save_json(AVAILABILITY, found)
    return cmd_status(args)


def save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def source_chars(imdb_id: str) -> int:
    manifest = SOURCES_DIR / imdb_id / "manifest.json"
    return sum(m["chars"] for m in json.loads(manifest.read_text())) if manifest.exists() else 0


def downloaded(imdb_id: str) -> bool:
    return (SOURCES_DIR / imdb_id / "dialogue" / "meta.json").exists()


def in_corpus(imdb_id: str) -> bool:
    """Dialogue already taken from the OPUS corpus (scripts/subtitle_corpus.py extract --ours)."""
    return (SOURCES_DIR / imdb_id / "dialogue" / "opus_en.txt").exists()


def queue() -> list[str]:
    """Titles still without dialogue: the API only fills the gaps the OPUS corpus leaves."""
    found = json.loads(AVAILABILITY.read_text())
    ids = [i for i, r in found.items()
           if r["type"] != "series" and r["candidates"] and not downloaded(i) and not in_corpus(i)]
    return sorted(ids, key=lambda i: (found[i]["type"] != "episode", source_chars(i), i))


SRT_TIMING = re.compile(r"^\d{1,2}:\d{2}:\d{2}[,.]\d{3}\s*-->")


def srt_to_text(srt: str) -> str:
    """The dialogue alone: one line per subtitle cue, without numbers, timings, tags or repeats."""
    lines, cue = [], []
    for raw in srt.replace("\r", "").split("\n") + [""]:
        line = raw.strip().lstrip("﻿")
        if not line:
            if cue:
                lines.append(" ".join(cue))
            cue = []
        elif SRT_TIMING.match(line) or (line.isdigit() and not cue):
            continue
        else:
            line = re.sub(r"<[^>]+>|\{[^}]*\}", "", line).strip()
            if line:
                cue.append(line)
    out = []
    for line in lines:
        if not out or out[-1] != line:
            out.append(line)
    return "\n".join(out) + "\n"


def decode(body: bytes) -> str:
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return body.decode(enc)
        except UnicodeDecodeError:
            continue
    return body.decode("utf-8", errors="replace")


def cmd_download(args) -> int:
    cred = credentials()
    login = post_json(f"{API}/login", {"username": cred["OPENSUBTITLES_USERNAME"],
                                       "password": cred["OPENSUBTITLES_PASSWORD"]}, api_headers(cred))
    token = login["token"]
    found = json.loads(AVAILABILITY.read_text())
    ids = args.ids or queue()
    budget = args.max if args.max else 10**6
    done = 0
    for imdb_id in ids:
        if done >= budget:
            break
        if downloaded(imdb_id) and not args.redo:
            continue
        cands = found.get(imdb_id, {}).get("candidates", [])
        if not cands:
            print(f"{imdb_id}: no subtitles found by search", flush=True)
            continue
        rejected = set(found[imdb_id].get("rejected_files", []))
        cands = [c for c in cands if not rejected & set(c["file_ids"])]
        if not cands:
            print(f"{imdb_id}: every candidate was rejected", flush=True)
            continue
        chosen = cands[0]
        parts = []
        for file_id in chosen["file_ids"]:
            try:
                ticket = post_json(f"{API}/download", {"file_id": file_id}, api_headers(cred, token))
            except Exception as exc:  # 406 once the daily quota is spent
                print(f"{imdb_id}: download refused ({exc}); stopping", flush=True)
                return 0
            parts.append(decode(get(ticket["link"])))
            remaining = ticket.get("remaining", 0)
        folder = SOURCES_DIR / imdb_id / "dialogue"
        folder.mkdir(parents=True, exist_ok=True)
        srt = "\n\n".join(parts)
        text = srt_to_text(srt)
        (folder / f"opensubtitles_{LANG}.srt").write_text(srt, encoding="utf-8")
        (folder / f"opensubtitles_{LANG}.txt").write_text(text, encoding="utf-8")
        save_json(folder / "meta.json", {"source": "opensubtitles", "language": LANG, "chosen": chosen,
                                         "words": len(text.split()), "verified": "pending",
                                         "fetched": datetime.now(timezone.utc).isoformat(timespec="seconds")})
        done += 1
        print(f"{imdb_id}: {chosen['release'][:60]} ({len(text.split()):,} words); {remaining} downloads left today",
              flush=True)
        if remaining <= 0:
            print(f"Daily quota spent; it resets at {ticket.get('reset_time_utc', 'the next reset')}", flush=True)
            break
    return 0


def cmd_verify(args) -> int:
    folder = SOURCES_DIR / args.id / "dialogue"
    meta = json.loads((folder / "meta.json").read_text())
    if args.answer == "yes":
        meta["verified"] = "yes"
        save_json(folder / "meta.json", meta)
    else:
        found = json.loads(AVAILABILITY.read_text())
        row = found[args.id]
        row["rejected_files"] = sorted(set(row.get("rejected_files", [])) | set(meta["chosen"]["file_ids"]))
        save_json(AVAILABILITY, found)
        for f in folder.iterdir():
            f.unlink()
        folder.rmdir()
    print(f"{args.id}: {'verified' if args.answer == 'yes' else 'rejected, back in the queue'}")
    return 0


def pending() -> list[str]:
    return sorted(p.parent.parent.name for p in SOURCES_DIR.glob("*/dialogue/meta.json")
                  if json.loads(p.read_text()).get("verified") == "pending")


def cmd_status(args) -> int:
    found = json.loads(AVAILABILITY.read_text()) if AVAILABILITY.exists() else {}
    by_type = {}
    for imdb_id, r in found.items():
        t = by_type.setdefault(r["type"], {"searched": 0, "with_en": 0, "other_only": 0, "none": 0, "downloaded": 0})
        t["searched"] += 1
        if r["en_subtitles"]:
            t["with_en"] += 1
        elif r.get("other_languages"):
            t["other_only"] += 1
        else:
            t["none"] += 1
        t["downloaded"] += downloaded(imdb_id)
    for kind, t in sorted(by_type.items()):
        print(f"{kind:8} " + "  ".join(f"{k} {v}" for k, v in t.items()))
    if found:
        print(f"queue (films and episodes still to download): {len(queue())}")
        print(f"downloaded, not yet verified: {' '.join(pending()) or 'none'}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("ids", nargs="*", help="search again only these titles")
    s.add_argument("--redo", action="store_true", help="search again titles already searched")
    d = sub.add_parser("download")
    d.add_argument("ids", nargs="*", help="these titles instead of the priority queue")
    d.add_argument("--max", type=int, default=0, help="download at most N titles")
    d.add_argument("--redo", action="store_true")
    sub.add_parser("status")
    v = sub.add_parser("verify")
    v.add_argument("id")
    v.add_argument("answer", choices=["yes", "no"])
    args = parser.parse_args()
    return {"search": cmd_search, "download": cmd_download, "status": cmd_status, "verify": cmd_verify}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
