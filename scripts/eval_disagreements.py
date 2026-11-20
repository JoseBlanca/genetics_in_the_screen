"""Extract the disagreements between two raters as input for the adjudicator.

Usage:
    uv run scripts/eval_disagreements.py DIR

Reads DIR/rater_A.json, DIR/rater_B.json and DIR/input.json; writes
DIR/disagreements.json: a list of {imdb_id, title, year, field, A, B}, where
A and B hold each rater's value, rationale and sources.
"""

import json
import sys
from pathlib import Path

from eval_common import derive_all

FIELDS = ["overall_portrayal", "intervention_outcome", "framing_category", "valence_set", "purpose_set", "affiliation_set", "themes"]


def norm(value):
    return sorted(value) if isinstance(value, list) else value


def main(directory: str) -> None:
    d = Path(directory)
    A = derive_all(json.loads((d / "rater_A.json").read_text()))
    B = derive_all(json.loads((d / "rater_B.json").read_text()))
    meta = json.loads((d / "input.json").read_text())
    out = []
    for i in meta:
        if i not in A or i not in B:
            continue
        for f in FIELDS:
            a, b = A[i][f], B[i][f]
            va = a["value"] if isinstance(a, dict) else a
            vb = b["value"] if isinstance(b, dict) else b
            if norm(va) == norm(vb):
                continue
            side = lambda r, v: {"value": v, "rationale": r[f].get("rationale", "") if isinstance(r[f], dict) else "",
                                 "sources": r.get("sources", [])}
            out.append({"imdb_id": i, "title": meta[i]["title"], "year": meta[i]["year"], "field": f,
                        "A": side(A[i], va), "B": side(B[i], vb)})
    (d / "disagreements.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(out)} disagreements written to {d / 'disagreements.json'}")


if __name__ == "__main__":
    main(sys.argv[1])
