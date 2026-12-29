"""The readers' votes on every work of both rounds. Used by make_checks.py and applied_list.py.

A vote is the relevance of the practice; a work with the wrong file or that is not fiction has none. The levels are ordered, and the middle
vote decides: with one or two readers that agree there is no doubt, with two that differ a third is asked (the naturalists' rule, which
goes by the majority)."""

import csv
import json
from collections.abc import Mapping
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = ROOT / "runs/shared/run_n"
LEVELS = ("none", "mention", "relevant", "central")
ALIENS = frozenset({"The Arrival", "Juvenile", "Man of Steel"})  # invaders are out (the curator, 2026-12-28); first round, read before the rule
WRONG_FILES = frozenset({"tt7778372"})  # the dialogue read is another episode's (found by the evidence agent, 2026-12-28): skipped, as any work with no right file


def read_sample() -> dict[str, dict[str, str]]:
    rows = {}
    for name in ("sample.tsv", "sample_more.tsv", "sample_last.tsv"):
        with (HERE / name).open(encoding="utf-8", newline="") as f:
            rows |= {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    return rows


def read_answers() -> dict[str, list[dict]]:
    """Each work's answers, in the order of the readers: c1, c2, c3."""
    answers = {}
    for path in sorted((RUN / "reading").glob("*/*.applied.json"), key=lambda p: (p.parent.name[-2:], str(p))):
        a = json.loads(path.read_text(encoding="utf-8"))
        answers.setdefault(a["imdb_id"], []).append(a | {"reader": path.parent.name})
    return answers


def is_usable(answer: Mapping) -> bool:
    return answer["imdb_id"] not in WRONG_FILES and answer["is_fiction"] == "yes" and answer["file"] in ("right", "partly")


def get_level(answer: Mapping) -> int:
    return LEVELS.index(answer["practice"]["relevance"])


def calc_middle(levels: list[int]) -> int:
    return sorted(levels)[len(levels) // 2]
