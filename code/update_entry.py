"""The only sanctioned way to modify entries in works/entries/.

Safe for several agents or scripts working in parallel: each entry is
locked, re-read fresh, changed only at the given fields, validated, and
written atomically. Values that belong to the curator (origin "curator") or
that have been reviewed (reviewed "yes") are protected.

Command line:
    uv run code/update_entry.py PATCH.json [--dry-run] [--allow-protected]

PATCH.json maps IMDb IDs to {dotted.field.path: new value}, e.g.
    {
      "tt0119177": {
        "plot.en": {"text": "...", "origin": "ai", "reviewed": "no", "sources": ["https://..."]},
        "genetics_summary.en": {"text": "...", "origin": "ai", "reviewed": "no", "sources": ["https://..."]},
        "title.en": "Gattaca"
      }
    }
Use "-" to read the patch from stdin. Each entry is applied independently:
invalid or forbidden changes to one entry are reported and nothing is
written for that entry; other entries are still applied. Exit status 1 if
any entry failed.

From Python (scripts in this directory):
    from update_entry import update_entry
    update_entry("tt0119177", {"image": {...}})

--allow-protected is for the curator (or Claude acting on the curator's
explicit instruction) only; agents must never use it.
"""

import argparse
import fcntl
import json
import os
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

from validate import check_entry, make_validator

ROOT = Path(__file__).resolve().parent.parent
TITLES_DIR = ROOT / "works" / "entries"
LOCKS_DIR = TITLES_DIR / ".locks"
IMMUTABLE_FIELDS = {"imdb_id"}

_validator = None


class UpdateError(Exception):
    pass


@contextmanager
def entry_lock(imdb_id: str):
    """Exclusive lock on one entry. A sidecar lock file is used because the
    entry file itself is replaced on every write (a lock on it would be lost)."""
    LOCKS_DIR.mkdir(exist_ok=True)
    with open(LOCKS_DIR / f"{imdb_id}.lock", "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def protected_reason(value) -> str | None:
    """Why `value` (or something inside it) must not be overwritten, or None."""
    if isinstance(value, dict):
        if value.get("origin") == "curator":
            return "it has origin 'curator'"
        if value.get("reviewed") == "yes":
            return "it has been reviewed"
        for v in value.values():
            if reason := protected_reason(v):
                return reason
    elif isinstance(value, list):
        for v in value:
            if reason := protected_reason(v):
                return reason
    return None


def apply_change(entry: dict, dotted: str, value, allow_protected: bool) -> None:
    keys = dotted.split(".")
    if keys[0] in IMMUTABLE_FIELDS:
        raise UpdateError(f"{dotted}: field cannot be changed")
    parent = entry
    for key in keys[:-1]:
        if not isinstance(parent, dict) or key not in parent:
            raise UpdateError(f"{dotted}: no such field")
        parent = parent[key]
    last = keys[-1]
    if not isinstance(parent, dict) or last not in parent:
        raise UpdateError(f"{dotted}: no such field")
    if not allow_protected and (reason := protected_reason(parent[last])):
        raise UpdateError(f"{dotted}: refusing to overwrite because {reason}")
    parent[last] = value


def write_atomic(path: Path, entry: dict) -> None:
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.stem}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, ensure_ascii=False, indent=2) + "\n")
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def update_entry(imdb_id: str, changes: dict, *, allow_protected: bool = False, dry_run: bool = False) -> list[str]:
    """Apply {dotted.path: value} to one entry. Returns the changed paths.
    Raises UpdateError (and writes nothing) if any change is invalid."""
    global _validator
    if _validator is None:
        _validator = make_validator()
    path = TITLES_DIR / f"{imdb_id}.json"
    with entry_lock(imdb_id):
        if not path.is_file():
            raise UpdateError(f"no entry {path.name}")
        entry = json.loads(path.read_text(encoding="utf-8"))  # fresh read, under the lock
        changed = []
        for dotted, value in changes.items():
            before = json.dumps(entry, sort_keys=True)
            apply_change(entry, dotted, value, allow_protected)
            if json.dumps(entry, sort_keys=True) != before:
                changed.append(dotted)
        if errors := check_entry(entry, path, _validator):
            raise UpdateError("result would be invalid: " + "; ".join(errors))
        if changed and not dry_run:
            write_atomic(path, entry)
        return changed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("patch", help="patch JSON file, or - for stdin")
    parser.add_argument("--dry-run", action="store_true", help="check the changes without writing")
    parser.add_argument("--allow-protected", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()

    text = sys.stdin.read() if args.patch == "-" else Path(args.patch).read_text(encoding="utf-8")
    patch = json.loads(text)
    if not isinstance(patch, dict) or not all(isinstance(v, dict) for v in patch.values()):
        print("patch must be {imdb_id: {field.path: value}}", file=sys.stderr)
        return 1

    n_failed = 0
    for imdb_id, changes in patch.items():
        try:
            changed = update_entry(imdb_id, changes, allow_protected=args.allow_protected, dry_run=args.dry_run)
        except UpdateError as exc:
            n_failed += 1
            print(f"FAILED {imdb_id}: {exc}")
            continue
        verb = "would update" if args.dry_run else "updated"
        print(f"{verb} {imdb_id}: {', '.join(changed) or 'no changes'}")
    print(f"{len(patch) - n_failed}/{len(patch)} entries ok")
    return 1 if n_failed else 0


if __name__ == "__main__":
    sys.exit(main())
