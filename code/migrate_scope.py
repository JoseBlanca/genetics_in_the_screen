"""One-off migration: add the "scope" field (value "pending") to every entry, after "themes"."""

import json
import sys

from update_entry import TITLES_DIR, entry_lock, write_atomic
from validate import check_entry, make_validator


def main() -> int:
    validator = make_validator()
    failed = 0
    for path in sorted(TITLES_DIR.glob("*.json")):
        with entry_lock(path.stem):
            e = json.loads(path.read_text(encoding="utf-8"))
            if "scope" in e:
                continue
            new = {}
            for k, v in e.items():
                new[k] = v
                if k == "themes":
                    new["scope"] = "pending"
            if errors := check_entry(new, path, validator):
                print(path.stem, errors[:2])
                failed += 1
                continue
            write_atomic(path, new)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
