"""Check the plot sequences in a coder's folder. Run: uv run runs/plots/sequences/check.py FOLDER"""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAKING = {"makes", "copies", "alters", "breeds"}
WHY = {"love", "cure", "knowledge", "power", "profit", "better_people", "accident", "other", "not_stated"}
NO_PATIENT = {"dies", "transforms", "decays", "escapes"}
FIELDS = {"imdb_id", "title", "retelling", "cast", "whose_story", "events", "missing", "notes"}
EVENT = {"agent", "verb", "patient", "tried", "why", "key", "what"}


def find_problems(story, name, roles, verbs):
    if set(story) != FIELDS:
        return [f"fields differ: {set(story) ^ FIELDS}"]
    found = []
    if story["imdb_id"] != name:
        found.append("imdb_id is not the file name")
    cast = {c["role"] for c in story["cast"]}
    found += [f"unknown role in cast: {r}" for r in cast - roles]
    for c in story["cast"]:
        if set(c) != {"role", "who", "from_event"} or c["from_event"] not in range(1, len(story["events"]) + 1):
            found.append(f"cast entry {c}: needs role, who and a from_event that exists")
    if story["whose_story"] not in cast:
        found.append("whose_story is not in the cast")
    n_events = len(story["events"])
    if n_events > 15:
        found.append(f"{n_events} events, more than 15")
    if n_events < 5 and not story["notes"]:
        found.append(f"{n_events} events and no note")
    for n, e in enumerate(story["events"], 1):
        if set(e) != EVENT:
            found.append(f"event {n}: fields differ: {set(e) ^ EVENT}")
            continue
        if e["verb"] not in verbs:
            found.append(f"event {n}: unknown verb {e['verb']}")
        for r in (e["agent"], e["patient"]):
            if r == "-" and r == e["patient"] and e["agent"] != "-" and e["verb"] in NO_PATIENT:
                continue
            if r not in cast and r != "CHANCE":
                found.append(f"event {n}: {r} is not in the cast")
        if (e["why"] in WHY) != (e["verb"] in MAKING) or e["why"] not in WHY | {"not_applicable"}:
            found.append(f"event {n}: why is {e['why']} for {e['verb']}")
        if not isinstance(e["tried"], bool) or not isinstance(e["key"], bool):
            found.append(f"event {n}: tried and key must be true or false")
    n_key = sum(e.get("key") is True for e in story["events"])
    if not 3 <= n_key <= 5:
        found.append(f"{n_key} key events, not 3 to 5")
    found += [f"missing: no event {m['event']}" for m in story["missing"] if not 1 <= m["event"] <= n_events]
    return found


def main():
    with (HERE / "levels.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    roles = {r["fine"] for r in rows if r["kind"] == "role"}
    verbs = {r["fine"] for r in rows if r["kind"] == "verb"}
    paths = sorted(Path(sys.argv[1]).glob("tt*.json"))
    n_bad = 0
    for path in paths:
        problems = find_problems(json.loads(path.read_text(encoding="utf-8")), path.stem, roles, verbs)
        n_bad += bool(problems)
        print(path.stem, "; ".join(problems) or "ok")
    print(f"{len(paths)} files, {n_bad} with problems")


if __name__ == "__main__":
    main()
