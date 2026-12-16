"""Import the final evaluation into works/entries (through update_entry).

Usage: uv run code/import_evaluation.py [--dir runs/archive/eval_v6] [--dry-run]

For every title in DIR/input_all.json:
  - adjudicated (DIR/final_*.json): process "adjudicated";
  - otherwise Claude's rating (DIR/claude_*.json), on which both raters agreed: process "agreed";
  - titles with a curator ruling: portrayal and outcome get origin "curator",
    reviewed "yes", process "curator" (the adjudicator already made the rest consistent).
Writes evaluation.overall_portrayal, evaluation.intervention_outcome,
evaluation.practitioners and themes. Theme keywords outside the schema vocabulary
are dropped and reported.
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from update_entry import UpdateError, update_entry

ROOT = Path(__file__).resolve().parent.parent
PRACTITIONER_KEYS = ["name", "role", "research_purpose", "purpose_valence", "framing", "affiliation", "rationale"]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", type=Path, default=ROOT / "runs" / "archive" / "eval_v6")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    d = args.dir

    schema = json.loads((ROOT / "works" / "schema" / "title.schema.json").read_text())
    vocab = set(schema["properties"]["themes"]["oneOf"][1]["properties"]["values"]["items"]["enum"])
    rulings = {k: v for k, v in json.loads((ROOT / "docs" / "curator_rulings.json").read_text()).items()
               if not k.startswith("_")}
    claude, final = {}, {}
    for f in sorted(d.glob("claude_[0-9]*.json")):
        claude.update(json.loads(f.read_text()))
    for f in sorted(d.glob("final_[0-9]*.json")):
        final.update(json.loads(f.read_text()))
    ids = list(json.loads((d / "input_all.json").read_text()))

    dropped, stats, failed = Counter(), Counter(), 0
    for i in ids:
        rec, process = (final[i], "adjudicated") if i in final else (claude.get(i), "agreed")
        if rec is None:
            print(f"MISSING {i}")
            failed += 1
            continue

        def rated(field: str) -> dict:
            v = {"value": rec[field]["value"], "rationale": rec[field]["rationale"], "origin": "ai", "reviewed": "no",
                 "process": process}
            ruled = rulings.get(i, {}).get(field)
            if ruled:
                v.update({"value": ruled, "origin": "curator", "reviewed": "yes", "process": "curator"})
            return v

        practitioners = [{k: p[k] for k in PRACTITIONER_KEYS} for p in rec.get("practitioners", [])]
        for p in practitioners:  # standardise: Starfleet counts as military (raters disagreed on other/military)
            if "starfleet" in (p["name"] + " " + p["rationale"]).lower() and "other" in p["affiliation"]:
                p["affiliation"] = ["military"] + [a for a in p["affiliation"] if a not in ("other", "military")]
        themes = []
        for t in rec.get("themes", []):
            (themes.append(t) if t in vocab else dropped.update([t]))
        changes = {
            "evaluation.overall_portrayal": rated("overall_portrayal"),
            "evaluation.intervention_outcome": rated("intervention_outcome"),
            "evaluation.practitioners": {"value": practitioners, "origin": "ai", "reviewed": "no", "process": process},
            "themes": {"values": sorted(set(themes), key=themes.index), "origin": "ai", "reviewed": "no", "process": process},
        }
        try:
            update_entry(i, changes, dry_run=args.dry_run)
            stats["curator" if i in rulings else process] += 1
        except UpdateError as exc:
            failed += 1
            print(f"FAILED {i}: {exc}")
    print(f"{'would import' if args.dry_run else 'imported'}: {dict(stats)}; failed {failed}")
    if dropped:
        print("theme keywords outside the vocabulary (dropped):", dict(dropped))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
