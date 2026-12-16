"""Compare two independent evaluations (and the curator's archived ratings).

Usage:
    uv run code/eval_agreement.py [--dir runs/archive/eval_pilot] [--out review/eval_pilot.md]

Reads rater_A.json and rater_B.json (format in docs/agent_docs/evaluate_titles.md),
prints per-field agreement and Cohen's kappa, and writes a Markdown review
with every disagreement side by side, plus where the raters differ from the
curator's original ratings (approximate mapping, see CURATOR_MAP).
"""

import argparse
import json
from collections import Counter
from pathlib import Path

from eval_common import derive_all

ROOT = Path(__file__).resolve().parent.parent
SINGLE = ["overall_portrayal", "intervention_outcome", "framing_category", "has_villain", "has_hero"]
SETS = ["framing_set", "valence_set", "purpose_set", "affiliation_set", "themes"]


def kappa(a: list[str], b: list[str]) -> float:
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in ca.keys() | cb.keys()) / n**2
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def as_set(rating: dict, field: str) -> set[str]:
    v = rating[field]
    return set(v["value"] if isinstance(v, dict) else v)


def jaccard(x: set, y: set) -> float:
    return 1.0 if not x | y else len(x & y) / len(x | y)


def curator_view(entry: dict) -> dict[str, str]:
    """Curator's archived ratings, translated approximately to the new fields."""
    c = entry.get("classification") or entry.get("curator_rating") or {}
    val = lambda k: c.get(k, {}).get("value") if isinstance(c.get(k), dict) else None
    view = {}
    if (v := val("geneticist_intent")) in ("harmful", "beneficial"):
        # the curator's "intentions" read as the purpose of the research
        view["valence_set"] = {"harmful": "negative", "beneficial": "positive"}[v]
    if val("consequences_clearly_positive") == "yes":
        view["intervention_outcome"] = "positive"
    elif val("action_causes_harm") == "yes":
        view["intervention_outcome"] = "negative (or mixed)"
    if val("nazi_geneticist") == "yes":
        view["nazi"] = "yes"
    return view


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", type=Path, default=ROOT / "runs" / "archive" / "eval_pilot")
    parser.add_argument("--out", type=Path, default=ROOT / "runs" / "archive" / "review" / "eval_pilot.md")
    args = parser.parse_args()

    A = derive_all(json.loads((args.dir / "rater_A.json").read_text()))
    B = derive_all(json.loads((args.dir / "rater_B.json").read_text()))
    meta = json.loads((args.dir / "input.json").read_text())
    ids = [i for i in meta if i in A and i in B]

    lines = [f"# Evaluation pilot: agreement between two independent raters ({len(ids)} titles)", "",
             "| Field | Agreement | Cohen's κ |", "|---|---|---|"]
    summary = []
    for f in SINGLE:
        a = [A[i][f]["value"] for i in ids]
        b = [B[i][f]["value"] for i in ids]
        agree = sum(x == y for x, y in zip(a, b)) / len(ids)
        k = kappa(a, b)
        lines.append(f"| {f} | {agree:.0%} | {k:.2f} |")
        summary.append(f"{f:24s} agreement {agree:4.0%}  kappa {k:5.2f}")
    for f in SETS:
        j = sum(jaccard(as_set(A[i], f), as_set(B[i], f)) for i in ids) / len(ids)
        exact = sum(as_set(A[i], f) == as_set(B[i], f) for i in ids) / len(ids)
        lines.append(f"| {f} | {exact:.0%} identical sets, mean Jaccard {j:.2f} | |")
        summary.append(f"{f:24s} identical {exact:4.0%}  mean Jaccard {j:.2f}")
    lines += ["", "κ guide: < 0.4 poor, 0.4–0.6 moderate, 0.6–0.8 substantial, > 0.8 almost perfect.", ""]

    lines += ["## Disagreements", ""]
    for i in ids:
        title = f"{meta[i]['title']} ({meta[i]['year']})"
        diffs = []
        for f in SINGLE:
            if A[i][f]["value"] != B[i][f]["value"]:
                diffs.append((f, A[i][f]["value"], A[i][f]["rationale"], B[i][f]["value"], B[i][f]["rationale"]))
        for f in SETS:
            sa, sb = as_set(A[i], f), as_set(B[i], f)
            if sa != sb:
                ra = A[i][f].get("rationale", "") if isinstance(A[i][f], dict) else ""
                rb = B[i][f].get("rationale", "") if isinstance(B[i][f], dict) else ""
                diffs.append((f, ", ".join(sorted(sa)), ra, ", ".join(sorted(sb)), rb))
        if diffs:
            lines += [f"### {title} `{i}`", ""]
            for f, va, ra, vb, rb in diffs:
                lines += [f"**{f}**", "", f"- A: **{va}**: {ra}", f"- B: **{vb}**: {rb}", ""]

    lines += ["## Compared with the curator's original ratings", "",
              "Approximate mapping: dañinas→some practitioner's valence negative, beneficiosas→positive; 'consecuencias claramente positivas'→positive outcome; "
              "'la acción causa daño'→negative outcome; 'genetista nazi'→keyword nazi.", ""]
    for i in ids:
        entry = json.loads((ROOT / "works" / "entries" / f"{i}.json").read_text())
        cur = curator_view(entry)
        rows = []
        for f in ("valence_set", "intervention_outcome"):
            if f in cur:
                va, vb = A[i][f]["value"], B[i][f]["value"]
                hit = (lambda v: cur[f] in v) if f == "valence_set" else (lambda v: cur[f].startswith(v))
                if not (hit(va) and hit(vb)):
                    rows.append(f"- {f}: curator **{cur[f]}**, A **{va}**, B **{vb}**")
        nazi_a, nazi_b = ("yes" if "nazi" in A[i]["themes"] else "no"), ("yes" if "nazi" in B[i]["themes"] else "no")
        if cur.get("nazi", "no") != nazi_a or cur.get("nazi", "no") != nazi_b:
            rows.append(f"- nazi: curator **{cur.get('nazi', 'no')}**, A **{nazi_a}**, B **{nazi_b}**")
        if rows:
            lines += [f"**{meta[i]['title']} ({meta[i]['year']})**", ""] + rows + [""]

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(summary))
    print(f"Review written to {args.out}")


if __name__ == "__main__":
    main()
