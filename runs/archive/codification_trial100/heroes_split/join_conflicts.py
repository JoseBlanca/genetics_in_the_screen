"""Concatenate the three storyline groups' adjudicated conflicts into conflicts/joined/.

uv run runs/codification/trial100/heroes_split/join_conflicts.py
"""
import json
from pathlib import Path

T = Path(__file__).resolve().parent
out = {"imdb_id": "tt0813715", "entries": [], "doubts": [], "adjudication": []}
for g in "ABC":
    d = json.loads((T / f"conflicts/heroes-conf-{g}-adj/tt0813715.conflicts.json").read_text())
    out["entries"] += d["entries"]
    out["doubts"] += [f"part {g}: {x}" for x in d.get("doubts", [])]
    out["adjudication"] += [dict(r, part=g) for r in d.get("adjudication", [])]
units = {e["unit"] for e in out["entries"]}
(T / "conflicts/joined").mkdir(parents=True, exist_ok=True)
(T / "conflicts/joined/tt0813715.conflicts.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(len(out["entries"]), "entries;", "units:", sorted(units), ";", len(out["adjudication"]), "adjudications")
