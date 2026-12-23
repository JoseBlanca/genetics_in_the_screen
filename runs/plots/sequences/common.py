"""Shared by the scratch scripts of the pilot: read the codings and derive the three levels."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
with (HERE / "levels.csv").open(encoding="utf-8", newline="") as _file:
    TERMS = {r["fine"]: r for r in csv.DictReader(_file)}
LEVELS = ("fine", "medium", "coarse")


def read(*folders, base=HERE):
    out = {}
    for folder in folders:
        for path in sorted((base / folder).glob("tt*.json")):
            assert path.stem not in out, path
            out[path.stem] = json.loads(path.read_text(encoding="utf-8"))
    return out


def events(story, level, key=False):
    up = lambda t: "-" if t == "-" else TERMS[t][level]
    return [(up(e["agent"]), up(e["verb"]), up(e["patient"])) for e in story["events"] if e["key"] or not key]
