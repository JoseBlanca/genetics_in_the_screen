"""The settings of a coding run, kept in its `works.json` beside its works: the folders of the sheets
and prompts, of the dossiers and of the settled codings.

    {"settings": {"sheets", "prompts", "dossiers", "codings",       (paths from the project root)
                  "first_stage": "scope" | "enrich"},
     "works": [{"imdb_id", "title", "type", "year", "stories", "leads", "double_coded"}]}

`first_stage` is `enrich` when the evidence has to be gathered before anyone can judge the scope (works
with no dossier). `stories` is `all`, or, for a series coded only for its stories on one field, the field.
`leads` are episodes, as texts, where the enrichment agent may start looking; no other agent sees them.

The works need no entry in the database. Only the seven keys above are kept from the list given to a
new run, so that nothing else said there (why a work was chosen) can reach the coders."""

import json
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from story_fields import FIELDS

SHARED = Path(__file__).resolve().parents[1]
ROOT = SHARED.parents[1]
FOLDERS = ("sheets", "prompts", "dossiers", "codings")
FIRST_STAGES = ("scope", "enrich")
WORK_KEYS = ("imdb_id", "title", "type", "year", "stories", "leads", "double_coded")
TYPES = ("film", "episode", "series")
ALL_STORIES = "all"


@dataclass(frozen=True, slots=True, kw_only=True)
class Settings:
    sheets: Path
    prompts: Path
    dossiers: Path
    codings: Path
    first_stage: str


def make_settings(run: Path, first_stage: str) -> dict[str, str]:
    """The settings of a new run, as its `works.json` holds them."""
    folders = {
        "sheets": SHARED / "sheets",
        "prompts": SHARED / "prompts",
        "dossiers": run / "dossiers",
        "codings": SHARED / "codings",
    }
    return {
        name: str(folder.relative_to(ROOT) if folder.is_relative_to(ROOT) else folder)
        for name, folder in folders.items()
    } | {"first_stage": first_stage}


def read_settings(run: Path) -> Settings:
    path = run / "works.json"
    raw = json.loads(path.read_text(encoding="utf-8"))["settings"]
    missing = [name for name in (*FOLDERS, "first_stage") if name not in raw]
    if missing:
        msg = f"{path}: no setting {', '.join(missing)}"
        raise ValueError(msg)
    folders = {name: (ROOT / raw[name]).resolve() for name in FOLDERS}
    if folders["codings"].is_relative_to(ROOT / "works"):
        msg = f"{path}: codings {raw['codings']!r} is inside works/, which holds the codings of other sheets"
        raise ValueError(msg)
    if raw["first_stage"] not in FIRST_STAGES:
        msg = f"{path}: first_stage {raw['first_stage']!r} is not scope or enrich"
        raise ValueError(msg)
    return Settings(**folders, first_stage=raw["first_stage"])


def _check_work(work: Mapping[str, Any]) -> str:
    """The first error in a work that has all its keys, or an empty text."""
    leads = work["leads"]
    checks = (
        (work["type"] in TYPES, f"type {work['type']!r} is not film, episode or series"),
        (work["stories"] in (ALL_STORIES, *FIELDS), f"stories {work['stories']!r} is not all or a field"),
        (
            work["stories"] == ALL_STORIES or work["type"] == "series",
            "only a series is coded for some of its stories",
        ),
        (
            isinstance(leads, list) and all(isinstance(lead, str) for lead in leads),
            "leads must be a list of texts",
        ),
        (isinstance(work["double_coded"], bool), "double_coded must be true or false"),
    )
    return next((error for holds, error in checks if not holds), "")


def parse_works(items: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The works of a new run, with the keys the driver uses and no other."""
    works: list[dict[str, Any]] = []
    for number, item in enumerate(items, start=1):
        missing = [key for key in WORK_KEYS if key not in item]
        if missing:
            msg = f"work {number}: missing {', '.join(missing)}"
            raise ValueError(msg)
        error = _check_work(item)
        if error:
            msg = f"{item['imdb_id']}: {error}"
            raise ValueError(msg)
        if any(work["imdb_id"] == item["imdb_id"] for work in works):
            msg = f"{item['imdb_id']} twice"
            raise ValueError(msg)
        works.append({key: item[key] for key in WORK_KEYS})
    return works
