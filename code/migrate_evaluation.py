"""One-off migration (schema v2): archive 'classification' as 'curator_rating',
add an all-pending 'evaluation' block. Each entry is locked, validated and written atomically."""

import json
import sys

from update_entry import TITLES_DIR, entry_lock, write_atomic
from validate import check_entry, make_validator

ORDER = ["imdb_id", "type", "documentary", "year", "title", "episode", "links", "image", "curator_note", "plot",
         "genetics_summary", "evaluation", "themes", "curator_rating"]


def main() -> int:
    validator = make_validator()
    bad = 0
    for path in sorted(TITLES_DIR.glob("*.json")):
        with entry_lock(path.stem):
            e = json.loads(path.read_text(encoding="utf-8"))
            if "classification" in e:
                e["curator_rating"] = e.pop("classification")
            e.setdefault("evaluation", {k: "pending" for k in
                                        ["overall_portrayal", "intervention_outcome", "geneticist_intent", "geneticist_affiliation"]})
            e = {k: e[k] for k in ORDER}
            if errors := check_entry(e, path, validator):
                bad += 1
                print(f"{path.name}: {errors}")
                continue
            write_atomic(path, e)
    print(f"migrated; {bad} invalid")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
