"""Checks that the works already coded keep their values: each genetics-only coding, given the slots of
the shared sheets (`widen_coding.py`), is validated and derived with these copies and compared with
what is stored. Reads only.

    uv run runs/shared/code/check_old_codings.py runs/codification/batch5/main
        every work of `works/codings/` settled by that run and coded in full; exits 1 on any difference
"""

import argparse
import json
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import validate_coding
import widen_coding

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CODINGS = ROOT / "works" / "codings"
FULL_TRACK = "full"


def _read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _drop_new_keys(derived: Mapping[str, Any]) -> dict[str, Any]:
    """The derived values without what the shared sheets added to their shape."""
    kept = {key: value for key, value in derived.items() if key != "by_field"}
    kept["practitioners"] = [
        {key: value for key, value in row.items() if key != "field"} for row in derived["practitioners"]
    ]
    kept["scientist_ethics"] = [
        {key: value for key, value in row.items() if key != "fields"} for row in derived["scientist_ethics"]
    ]
    if "by_unit" in derived:
        kept["by_unit"] = [_drop_new_keys(row) for row in derived["by_unit"]]
    return kept


def list_differences(stored: Mapping[str, Any], derived: Mapping[str, Any]) -> tuple[str, ...]:
    """The keys of the stored derivation whose value the new one changes, loses or adds."""
    new = _drop_new_keys(derived)
    return tuple(
        key
        for key in sorted(stored.keys() | new.keys())
        if key not in stored or key not in new or stored[key] != new[key]
    )


def _check_facts(facts: dict[str, Any], imdb_id: str) -> tuple[str, ...]:
    report = validate_coding.Report(imdb_id)
    validate_coding.validate_facts(facts, report, imdb_id)
    return tuple(str(error) for error in report.errors)


def check_work(folder: Path) -> tuple[str, ...]:
    """Every difference and every error of one settled work, as lines."""
    # derive_portrayal is imported by name from its own folder, as the driver does
    import derive_common
    import derive_portrayal

    imdb_id = folder.name
    facts = widen_coding.widen_facts(_read_json(folder / "facts.json"))
    judgements = widen_coding.widen_judgements(_read_json(folder / "judgements.json"))
    derived, report = derive_portrayal.derive(
        judgements,
        imdb_id,
        derive_common.Facts(facts),
        derive_common.Conflicts(_read_json(folder / "conflicts.json")),
        _read_json(folder / "scope.json")["groups"],
    )
    differences = list_differences(_read_json(folder / "derived.json"), derived)
    return (
        *(f"{imdb_id}: differs in {key}" for key in differences),
        *(f"{imdb_id}: judgements: {error}" for error in report.errors),
        *(f"{imdb_id}: facts: {error}" for error in _check_facts(facts, imdb_id)),
    )


def list_works(codings: Path, run: str) -> tuple[Path, ...]:
    """The folders of the works a run settled in full."""
    folders = []
    for path in sorted(codings.glob("*/meta.json")):
        meta = _read_json(path)
        if meta["run"] == run and meta["track"] == FULL_TRACK:
            folders.append(path.parent)
    return tuple(folders)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("run", help="the run as meta.json names it")
    args = parser.parse_args()
    sys.path.append(str(HERE / "codification"))
    folders = list_works(CODINGS, args.run)
    if not folders:
        msg = f"{args.run}: no work of {CODINGS} was settled in full by this run"
        raise ValueError(msg)
    lines = [line for folder in folders for line in check_work(folder)]
    print("\n".join(lines) if lines else "no differences and no errors")
    print(f"{len(folders)} works, {len({line.split(':')[0] for line in lines})} with differences or errors")
    if lines:
        sys.exit(1)


if __name__ == "__main__":
    main()
