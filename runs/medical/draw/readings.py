"""The blind readings of the drawn works, and what they decide. Used by make_next_round.py and select_works.py."""

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DRAW, READING = ROOT / "runs/medical/draw", ROOT / "runs/shared/run_d/reading"
LEVELS = ("none", "mention", "relevant", "central")
DRIVING = {"central", "relevant"}
FIELDS = {"genetic", "reproductive", "medical", "psychiatric", "psychological", "mind_not_stated", "veterinary"}
MAX_READERS = 5
VALUES = {"is_fiction": {"yes", "no"}, "file": {"right", "wrong", "partly", "unreadable"}, "sure": {"yes", "no"}}


def get_relevance(answer: dict, field: str) -> str:
    return next((f["relevance"] for f in answer["fields"] if f["field"] == field), "none")


def load_reading() -> dict:
    return json.loads((DRAW / "reading.json").read_text(encoding="utf-8"))


def load_sample() -> list[dict[str, str]]:
    with (DRAW / "local/sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def get_agents(reading: dict) -> list[dict]:
    later = [a for r in [*reading.get("more", []), *reading.get("rounds", [])] for a in r["agents"]]
    return [*reading["agents"], *reading["second"], *reading["third"], *later]


def load_answers(reading: dict) -> dict[str, list[dict]]:
    """Every answer read from the work's own dialogue; a wrong file's answer is left out. Stops at a missing or wrong answer."""
    answers: dict[str, list[dict]] = {}
    for agent in get_agents(reading):
        for imdb_id in agent["works"]:
            answer = json.loads((READING / agent["name"] / f"{imdb_id}.reading.json").read_text(encoding="utf-8"))
            names = [f["field"] for f in answer["fields"]]
            if (answer["imdb_id"] != imdb_id or any(answer[k] not in v for k, v in VALUES.items()) or set(names) - FIELDS
                    or len(names) != len(set(names)) or {f["relevance"] for f in answer["fields"]} - set(LEVELS[1:])):
                raise ValueError(f"{agent['name']}: {imdb_id} has a wrong value")
            answers.setdefault(imdb_id, [])
            if answer["file"] not in ("wrong", "unreadable"):
                answers[imdb_id].append(answer)
    return answers


def is_not_fiction(given: list[dict]) -> bool:
    return bool(given) and all(a["is_fiction"] == "no" for a in given)


def needs_reader(given: list[dict]) -> bool:
    """One reader who was not sure, or a tie: on whether medicine drives the story, or between central and relevant."""
    if not given or is_not_fiction(given) or len(given) >= MAX_READERS:
        return False
    if len(given) == 1:
        return given[0]["sure"] == "no"
    relevances = [get_relevance(a, "medical") for a in given]
    drives = sum(r in DRIVING for r in relevances)
    if 2 * drives == len(relevances):
        return True
    return 2 * drives > len(relevances) and relevances.count("central") == relevances.count("relevant")


def decide(given: list[dict]) -> str:
    """The majority on whether medicine drives; then the value most readers on that side gave, the lower one on a tie."""
    relevances = [get_relevance(a, "medical") for a in given]
    drives = sum(r in DRIVING for r in relevances)
    if 2 * drives == len(relevances):
        raise ValueError(f"no majority: {relevances}")
    counts = Counter(r for r in relevances if (r in DRIVING) == (2 * drives > len(relevances)))
    return min(counts, key=lambda r: (-counts[r], LEVELS.index(r)))
