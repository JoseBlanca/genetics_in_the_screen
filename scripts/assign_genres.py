"""Map Wikidata genres onto the project's short genre list and store them in tags.genre.

Usage:
    uv run scripts/wikidata_genres.py      # first: fetch raw genres (cached)
    uv run scripts/assign_genres.py [--dry-run]

Each raw Wikidata label is matched against RULES (first matching keywords win
for that rule; a label can map to several genres). Documentaries are also
tagged from the entry's own `documentary` field. Unmapped labels are listed so
the rules can be extended. Titles with no mapped genre stay "pending".
Writes go through update_entry (origin "wikidata", reviewed "no").
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from update_entry import TITLES_DIR, UpdateError, update_entry

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "cache" / "wikidata_genres.json"

# genre -> keywords; a Wikidata label maps to a genre if it contains any keyword.
RULES = {
    "science_fiction": ["science fiction", "sci-fi", "biopunk", "cyberpunk", "dystopia", "post-apocalyptic",
                        "space opera", "speculative fiction", "tech noir", "steampunk", "mecha", "techno-thriller",
                        "space western", "apocalyptic", "alien invasion", "time-travel"],
    "horror": ["horror", "splatter", "zombie", "vampire", "werewolf", "monster film", "kaiju", "exploitation", "ghost film"],
    "thriller": ["thriller", "suspense", "spy film", "rape and revenge"],
    "crime_mystery": ["crime", "mystery", "detective", "noir", "police procedural", "buddy cop"],
    "action": ["action", "martial arts", "kung fu", "ninja", "girls with guns", "bruceploitation", "survival film",
               "disaster film", "military science fiction", "buddy cop", "western"],
    "adventure": ["adventure", "epic film", "pirate"],
    "drama": ["drama", "telenovela", "romance", "romantic drama", "coming-of-age", "biographical", "docudrama", "anti-war",
              "historical"],
    "comedy": ["comedy", "sitcom", "satire", "satirical", "parody", "buddy film", "mockumentary", "humour"],
    "fantasy": ["fantasy", "supernatural", "paranormal"],
    "animation": ["animated", "animation", "anime"],
    "documentary": ["documentary", "docudrama", "factual television"],
    "superhero": ["superhero"],
    "family": ["children's", "family film", "christmas film"],
}
ORDER = list(RULES)


def map_labels(labels: list[str]) -> tuple[list[str], list[str]]:
    genres, unmapped = set(), []
    for label in labels:
        low = label.lower()
        hit = {g for g, kws in RULES.items() if any(k in low for k in kws)}
        genres |= hit
        if not hit:
            unmapped.append(label)
    return [g for g in ORDER if g in genres], unmapped


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    raw = json.loads(RAW.read_text())
    counts, unmapped_all, pending, failed = Counter(), Counter(), [], 0
    for path in sorted(TITLES_DIR.glob("*.json")):
        e = json.loads(path.read_text())
        genres, unmapped = map_labels(raw.get(e["imdb_id"], []))
        if e["documentary"] == "yes" and "documentary" not in genres:
            genres.append("documentary")
        unmapped_all.update(unmapped)
        if not genres:
            pending.append(f"{e['imdb_id']} {e['title']['en']}")
            continue
        counts.update(genres)
        try:
            update_entry(e["imdb_id"], {"tags.genre": {"values": genres, "origin": "wikidata", "reviewed": "no"}},
                         dry_run=args.dry_run)
        except UpdateError as exc:
            failed += 1
            print(f"FAILED {e['imdb_id']}: {exc}")
    print("Genre counts:", ", ".join(f"{g} {counts[g]}" for g in ORDER))
    print(f"Unmapped Wikidata labels ({len(unmapped_all)}):", ", ".join(f"{l} ({n})" for l, n in unmapped_all.most_common()))
    print(f"No genre ({len(pending)}):", "; ".join(pending))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
