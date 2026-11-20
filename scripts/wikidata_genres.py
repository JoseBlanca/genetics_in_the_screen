"""Collect Wikidata genres (P136) for every title, with English labels.

Usage: uv run scripts/wikidata_genres.py
Writes data/cache/wikidata_genres.json: {imdb_id: [genre label, ...]}.
Episodes use their series' genres. All requests go through the cached
downloader, so re-running is cheap.
"""

import json
from collections import Counter
from pathlib import Path

from fetch_posters import TITLES_DIR, api, wikidata

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "cache" / "wikidata_genres.json"


def labels(qids: list[str]) -> dict[str, str]:
    out = {}
    for i in range(0, len(qids), 50):
        data = api("wikidata", {"action": "wbgetentities", "props": "labels", "languages": "en",
                                "ids": "|".join(qids[i:i + 50])})
        for q, ent in data["entities"].items():
            out[q] = ent.get("labels", {}).get("en", {}).get("value", q)
    return out


def main() -> None:
    entries = [json.loads(p.read_text()) for p in sorted(TITLES_DIR.glob("*.json"))]
    src = {e["imdb_id"]: (e["episode"]["series_imdb_id"] if isinstance(e["episode"], dict) else e["imdb_id"]) for e in entries}
    wd = wikidata(set(src.values()))
    qids = sorted({g for v in wd.values() for g in v.get("genres", [])})
    names = labels(qids)
    result = {i: [names[g] for g in wd.get(s, {}).get("genres", [])] for i, s in src.items()}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n")
    counts = Counter(g for v in result.values() for g in v)
    print(f"{sum(bool(v) for v in result.values())}/{len(result)} titles with genres; {len(counts)} distinct")
    for g, n in counts.most_common():
        print(f"{n:4d}  {g}")


if __name__ == "__main__":
    main()
