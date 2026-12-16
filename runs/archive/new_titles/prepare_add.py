"""Build the add_entry.py input for accepted candidates, with titles from Wikidata.

Usage (from the project root):
    uv run agents/new_titles/prepare_add.py ACCEPTED.json CANDIDATES.json OUT.json

ACCEPTED.json: list of {"id": imdb_id, ...} for the titles to add (unverified IDs are skipped and listed).
CANDIDATES.json: the discovery candidates (title, original_title, year, type, episode fields).
Titles: English and Spanish labels and the original title (P1476) from Wikidata, falling back to the
candidate's own titles. FilmAffinity (P480) when Wikidata has it.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from fetch_posters import api, claim_values  # noqa: E402

SEARCH_BATCH = 40


def wikidata_titles(imdb_ids: list[str]) -> dict[str, dict]:
    out = {}
    for i in range(0, len(imdb_ids), SEARCH_BATCH):
        chunk = imdb_ids[i:i + SEARCH_BATCH]
        search = api("wikidata", {"action": "query", "list": "search", "srlimit": "max", "srprop": "",
                                  "srnamespace": "0",
                                  "srsearch": "haswbstatement:" + "|".join(f"P345={x}" for x in chunk)})
        qids = [h["title"] for h in search.get("query", {}).get("search", [])]
        for j in range(0, len(qids), 50):
            data = api("wikidata", {"action": "wbgetentities", "props": "labels|claims", "languages": "en|es",
                                    "ids": "|".join(qids[j:j + 50])})
            for ent in data.get("entities", {}).values():
                labels = {k: v["value"] for k, v in ent.get("labels", {}).items()}
                original = [v.get("text") for v in claim_values(ent, "P1476") if isinstance(v, dict)]
                fa = claim_values(ent, "P480")
                for imdb in claim_values(ent, "P345"):
                    if imdb in chunk:
                        out[imdb] = {"en": labels.get("en"), "es": labels.get("es"),
                                     "original": original[0] if original else None,
                                     "filmaffinity": fa[0] if fa else None}
    return out


def main() -> int:
    accepted, candidates, out_path = (Path(a) for a in sys.argv[1:4])
    acc = json.loads(accepted.read_text())
    cands = {c["imdb_id"]: c for c in json.loads(candidates.read_text())}
    ids = [a["id"] for a in acc if a["id"].startswith("tt")]
    skipped = [a["id"] for a in acc if not a["id"].startswith("tt")]
    wd = wikidata_titles(ids)
    specs = []
    for i in ids:
        c, w = cands[i], wd.get(i, {})
        en = w.get("en") or c["title"]
        original = w.get("original") or c.get("original_title") or en
        spec = {"imdb_id": i, "type": c["type"], "documentary": "no", "year": c["year"],
                "title": {"original": original, "es": w.get("es") or en, "en": en},
                "episode": ({"series_imdb_id": c["series_imdb_id"], "series_title": c["series_title"],
                             "season": c["season"], "number": c["episode"]}
                            if c["type"] == "episode" else "not_applicable")}
        if w.get("filmaffinity"):
            spec["filmaffinity"] = f"https://www.filmaffinity.com/es/film{w['filmaffinity']}.html"
        specs.append(spec)
    out_path.write_text(json.dumps(specs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(specs)} specs ({sum(i in wd for i in ids)} found on Wikidata); skipped unverified: {skipped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
