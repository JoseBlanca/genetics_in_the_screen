"""The table of how each listed work about the study of nature portrays it: the naturalists' list.

A work is judged by its study of nature (`nature_study`), whatever other field drives it too, as the medical
works are by the activity they were listed for (`code/medical_portrayals.py`, whose reading this uses; the
curator, 2026-12-25, `runs/medical/decisions.md`, decision 10). Every
listed work has its row: one whose settled coding does not have the study of nature driving the story is
`not_driving`, one never coded, because no field drives it, is `not_coded`.

Reads the list (`runs/nature/lists.json`) and the settled codings (`runs/shared/codings/<id>/`: `derived.json`,
`meta.json`). Writes one CSV with the columns of the medical works' table and one more: activity (always
`nature`), imdb_id, title, portrayal, other_activity (whether treating or medical research drives the story too),
run, rules_version, genetics (how the work portrays genetics, `not_driving` when it does not drive the story).

Run: uv run code/nature_portrayals.py --out FILE [--list FILE] [--codings DIR]
"""

import argparse
import csv
import json
from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import astuple, fields
from pathlib import Path
from typing import cast

import medical_portrayals as M

LIST = M.ROOT / "runs" / "nature" / "lists.json"
_ACTIVITY, _FIELD, _GENETICS = "nature", "nature_study", "genetic"


def read_list(path: Path) -> tuple[M.Listed, ...]:
    """The naturalists' list. A work twice in it raises."""
    with path.open(encoding="utf-8") as handle:
        lists = cast("Mapping[str, Sequence[Mapping[str, str]]]", json.load(handle))  # the list's format
    works = lists["naturalists"]
    twice = sorted(i for i, n in Counter(work["imdb_id"] for work in works).items() if n > 1)
    if twice:
        msg = f"{path}: works listed twice: {twice}"
        raise ValueError(msg)
    return tuple(
        M.Listed(activity=_ACTIVITY, field=_FIELD, imdb_id=work["imdb_id"], title=work["title"])
        for work in works
    )


def write_table(rows: Sequence[M.Row], codings: Mapping[str, M.Coding], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow([*(field.name for field in fields(M.Row)), "genetics"])
        for row in rows:
            genetics = M.NOT_CODED
            if row.imdb_id in codings:
                genetics = codings[row.imdb_id].portrayals.get(_GENETICS, M.NOT_DRIVING)
            writer.writerow([*astuple(row), genetics])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--list", type=Path, default=LIST)
    parser.add_argument("--codings", type=Path, default=M.CODINGS)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    listed = read_list(args.list)
    codings = M.read_codings(listed, args.codings)
    rows = M.make_rows(listed, codings)
    write_table(rows, codings, args.out)
    print(f"{len(rows)} rows: {dict(sorted(Counter(row.portrayal for row in rows).items()))}")


if __name__ == "__main__":
    main()
