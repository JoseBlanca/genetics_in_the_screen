"""Validate every title JSON file against the schema.

Usage: uv run code/validate.py [FILE ...]
With no arguments, validates every file in works/entries/.
Exits with status 1 if any file is invalid.
"""

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "works" / "schema" / "title.schema.json"
TITLES_DIR = ROOT / "works" / "entries"


def make_validator() -> Draft202012Validator:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def check_file(path: Path, validator: Draft202012Validator) -> list[str]:
    try:
        entry = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"]
    return check_entry(entry, path, validator)


def check_entry(entry, path: Path, validator: Draft202012Validator) -> list[str]:
    """Errors for an entry that is (or will be) stored at `path`."""
    errors = [
        f"{'/'.join(map(str, err.absolute_path)) or '<root>'}: {err.message}"
        for err in sorted(validator.iter_errors(entry), key=lambda e: list(map(str, e.absolute_path)))
    ]

    # Checks JSON Schema cannot express.
    if isinstance(entry, dict):
        imdb_id = entry.get("imdb_id")
        if path.stem != imdb_id:
            errors.append(f"file name {path.name!r} does not match imdb_id {imdb_id!r}")
        imdb_url = entry.get("links", {}).get("imdb")
        if imdb_id and imdb_url and imdb_url != f"https://www.imdb.com/title/{imdb_id}/":
            errors.append(f"links/imdb {imdb_url!r} does not match imdb_id {imdb_id!r}")
        image = entry.get("image")
        if isinstance(image, dict) and isinstance(image.get("file"), str):
            if image["file"] != f"images/{imdb_id}.webp":
                errors.append(f"image/file {image['file']!r} does not match imdb_id {imdb_id!r}")
            elif not (ROOT / "works" / image["file"]).is_file():
                errors.append(f"image/file {image['file']!r} does not exist")
        scope = entry.get("scope")
        if isinstance(scope, dict) and isinstance(scope.get("groups"), list):
            if ("genetics" in scope["groups"]) == (scope.get("prominence") == "not_applicable"):
                errors.append("scope/prominence must be plot_theme or mention exactly when groups include genetics")
            if ("nature_nurture" in scope["groups"]) == (scope.get("nature_nurture") == "not_applicable"):
                errors.append("scope/nature_nurture must be set exactly when groups include nature_nurture")
            if "relevance" in scope and (
                    bool({"genetics", "eugenics"} & set(scope["groups"])) == (scope["relevance"] == "not_applicable")):
                errors.append("scope/relevance must be not_applicable exactly when groups include neither genetics nor eugenics")
            if scope.get("relevance") == "mention" and scope.get("prominence") == "plot_theme":
                errors.append("scope/relevance mention contradicts prominence plot_theme")
            if scope.get("relevance") in ("central", "relevant") and scope.get("prominence") == "mention":
                errors.append("scope/relevance central or relevant contradicts prominence mention")
        rated = isinstance(scope, dict) and (
            ("genetics" in scope.get("groups", []) and scope.get("prominence") == "plot_theme")
            or "eugenics" in scope.get("groups", []))
        ev = entry.get("evaluation")
        if isinstance(ev, dict) and rated and "not_evaluated" in ev.values():
            errors.append("evaluation is not_evaluated but scope says genetics plot theme or eugenics")
    return errors


def main(argv: list[str]) -> int:
    validator = make_validator()

    paths = [Path(p) for p in argv] if argv else sorted(TITLES_DIR.glob("*.json"))
    n_bad = 0
    for path in paths:
        errors = check_file(path, validator)
        if errors:
            n_bad += 1
            print(f"{path}:")
            for err in errors:
                print(f"  - {err}")
    print(f"{len(paths) - n_bad}/{len(paths)} files valid")
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
