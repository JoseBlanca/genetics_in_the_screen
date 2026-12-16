"""Build the adjudication input for the final evaluation pass.

Usage: uv run code/prepare_adjudication.py [--dir runs/archive/eval_v6] [--batches 4]

Compares the Claude ratings (DIR/claude_*.json) with the local model's
(DIR/qwen3.6-27b.json) and selects titles for adjudication:
  - raters disagree on overall portrayal, outcome, or whether there is a villain;
  - Claude's confidence is low;
  - targeted checks for rules added after the raters worked (the defence rule is
    not checked: it only affects a practitioner's aim valence, which no chart uses):
      * cloning/copies rated positive by either rater (deception rule),
      * heroes and villains both present but portrayal not mixed (good vs bad genetics);
  - every title with a curator ruling.
Writes DIR/adjudicate_<k>.json (title material + both ratings + reasons) and
DIR/agreed.json (IDs that keep Claude's rating).
"""

import argparse
import json
import re
from pathlib import Path

from eval_common import derive

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", type=Path, default=ROOT / "runs" / "archive" / "eval_v6")
    parser.add_argument("--batches", type=int, default=4)
    args = parser.parse_args()
    d = args.dir
    claude = {}
    for f in sorted(d.glob("claude_[0-9]*.json")):
        claude.update(json.loads(f.read_text()))
    local = json.loads((d / "qwen3.6-27b.json").read_text())
    inputs = json.loads((d / "input_all.json").read_text())
    rulings = {k for k in json.loads((ROOT / "docs" / "curator_rulings.json").read_text()) if not k.startswith("_")}

    selected, agreed = {}, []
    for i, rec in inputs.items():
        c, l = claude.get(i), local.get(i)
        reasons = []
        if c is None or l is None:
            reasons.append("missing rating from " + ("Claude" if c is None else "local model"))
        else:
            dc, dl = derive(c), derive(l)
            for f, label in (("overall_portrayal", "portrayal"), ("intervention_outcome", "outcome"),
                             ("villain_present", "villain present")):
                if dc[f]["value"] != dl[f]["value"]:
                    reasons.append(f"raters disagree on {label}: Claude {dc[f]['value']}, local {dl[f]['value']}")
            if c.get("confidence") == "low":
                reasons.append("Claude's confidence is low")
            if ("cloning" in c.get("themes", []) or "cloning" in l.get("themes", [])) and \
                    "positive" in (c["overall_portrayal"]["value"], l["overall_portrayal"]["value"]):
                reasons.append("targeted check: deception rule (cloning/copies rated positive)")
            fr = {p["framing"] for p in c["practitioners"]}
            if {"hero", "villain"} <= fr and c["overall_portrayal"]["value"] != "mixed":
                reasons.append("targeted check: good vs bad genetics rule (heroes and villains, portrayal not mixed)")
        if i in rulings:
            reasons.append("curator ruling: apply it")
        if reasons:
            selected[i] = {**rec, "reasons": reasons, "rating_claude": c, "rating_local": l}
        else:
            agreed.append(i)

    ids = list(selected)
    for k in range(args.batches):
        chunk = {i: selected[i] for i in ids[k::args.batches]}
        (d / f"adjudicate_{k + 1}.json").write_text(json.dumps(chunk, ensure_ascii=False, indent=2) + "\n")
    (d / "agreed.json").write_text(json.dumps(sorted(agreed)) + "\n")
    counts = {}
    for s in selected.values():
        for r in s["reasons"]:
            key = re.sub(r":.*", "", r)
            counts[key] = counts.get(key, 0) + 1
    print(f"{len(selected)} titles to adjudicate, {len(agreed)} agreed")
    for k, v in sorted(counts.items(), key=lambda kv: -kv[1]):
        print(f"  {v:4d}  {k}")


if __name__ == "__main__":
    main()
