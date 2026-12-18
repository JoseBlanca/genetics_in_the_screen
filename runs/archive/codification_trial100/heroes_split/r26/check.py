import sys
"""Derivation check of the r26 Heroes judgements (uv run python runs/codification/trial100/heroes_split/r26/check.py)."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
ROOT = H.parents[4]
sys.path.insert(0, str(ROOT / "runs/codification/trials/judgements"))
sys.path.insert(0, next(str(p / "code/codification") for p in Path(__file__).resolve().parents if (p / "code/codification").is_dir()))
import derive_common as C, derive_portrayal as B
w = H / "check/works.json"
w.write_text(json.dumps({"works": {"tt0813715": {"imdb_id": "tt0813715", "title": "Heroes",
    "facts": "runs/codification/trial100/heroes_split/r26/facts/tt0813715.facts.json"}}}))
C.CONFLICTS_DIR = H / "check/c"
C.WORKS_JSON = w
B.main([str(H / "check/j")])
