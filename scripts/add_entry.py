"""Create new entries in data/titles/, safely and with the standard defaults.

Usage:
    uv run scripts/add_entry.py NEW.json [--dry-run]

NEW.json is a list of objects with only the basic facts:
    [
      {
        "imdb_id": "tt0120738",
        "type": "film",                 # film | series | episode
        "documentary": "no",            # yes | no
        "year": 1998,
        "title": {"original": "...", "es": "...", "en": "..."},
        "episode": "not_applicable",    # or {"series_imdb_id", "series_title", "season", "number"}
        "filmaffinity": "https://www.filmaffinity.com/es/film123456.html"   # optional; default "pending"
      }
    ]
Everything else gets the defaults for an AI-added entry: texts and evaluation "pending",
curator ratings "not_classified", no curator note, image "pending".
An entry whose IMDb ID already exists is refused (never overwritten). Each
entry is validated before it is written. Exit status 1 if any entry failed.
"""

import argparse
import json
import sys
from pathlib import Path

from update_entry import TITLES_DIR, entry_lock, write_atomic
from validate import check_entry, make_validator

REQUIRED = {"imdb_id", "type", "documentary", "year", "title", "episode"}
OPTIONAL = {"filmaffinity"}


def build_entry(spec: dict) -> dict:
    missing = REQUIRED - spec.keys()
    unknown = spec.keys() - REQUIRED - OPTIONAL
    if missing or unknown:
        raise ValueError(f"missing keys {sorted(missing)}, unknown keys {sorted(unknown)}")
    imdb_id = spec["imdb_id"]
    return {
        "imdb_id": imdb_id,
        "type": spec["type"],
        "documentary": spec["documentary"],
        "year": spec["year"],
        "title": spec["title"],
        "episode": spec["episode"],
        "links": {
            "imdb": f"https://www.imdb.com/title/{imdb_id}/",
            "filmaffinity": spec.get("filmaffinity", "pending"),
        },
        "image": "pending",
        "site_exclusion": "not_applicable",
        "curator_note": {"es": "not_applicable", "en": "not_applicable"},
        "plot": {"en": "pending", "es": "pending"},
        "genetics_summary": {"en": "pending", "es": "pending"},
        "evaluation": {"overall_portrayal": "pending", "intervention_outcome": "pending", "practitioners": "pending"},
        "scope": "pending",
        "themes": "pending",
        "tags": {"genre": "pending", "content": "pending", "audience": "pending"},
        "curator_rating": {
            "geneticist_intent": "not_classified",
            "action_causes_harm": "not_classified",
            "geneticist_serves_establishment": "not_classified",
            "consequences_clearly_positive": "not_classified",
            "nazi_geneticist": "not_classified",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("new", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    specs = json.loads(args.new.read_text(encoding="utf-8"))
    validator = make_validator()
    n_failed = 0
    for spec in specs:
        imdb_id = spec.get("imdb_id", "?")
        try:
            entry = build_entry(spec)
            path = TITLES_DIR / f"{imdb_id}.json"
            with entry_lock(imdb_id):
                if path.exists():
                    raise ValueError("already exists")
                if errors := check_entry(entry, path, validator):
                    raise ValueError("invalid: " + "; ".join(errors))
                if not args.dry_run:
                    write_atomic(path, entry)
        except ValueError as exc:
            n_failed += 1
            print(f"FAILED {imdb_id}: {exc}")
            continue
        print(f"{'would add' if args.dry_run else 'added'} {imdb_id} {spec['title']['original']} ({spec['year']})")
    print(f"{len(specs) - n_failed}/{len(specs)} entries ok")
    return 1 if n_failed else 0


if __name__ == "__main__":
    sys.exit(main())
