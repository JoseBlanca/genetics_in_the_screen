"""R005: does it matter whether research only finds something out, or also makes, changes or uses something? One row per work and field of R003,
by the kinds of its research acts (facts.json). Also: which research acts the charge of breaking an order (MV-received_order, MT-A1) cites.
Writes act_kinds.csv; prints tables. Run: uv run runs/explore/knowledge_itself/act_kinds.py"""
import csv, json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "runs/explore/why_research_negative"))
from tables import wilson

VALUES = ("negative", "mixed", "neutral", "positive")
MAKING = {"create", "modify"}


def group(kinds):
    """only_finding: every research act is `discover`. making: some act creates or changes something. other: uses, tests or treats, nothing made."""
    return "only_finding" if kinds == {"discover"} else "making" if kinds & MAKING else "other"


def show(title, rows):
    c = Counter(r["portrayal"] for r in rows)
    p, lo, hi = wilson(c["negative"], len(rows))
    print(f"{title:46}{len(rows):4}", *(f"{v} {c[v]}" for v in VALUES), f"| {100 * p:.0f}% ({100 * lo:.0f}-{100 * hi:.0f})" if rows else "")


def main():
    with (ROOT / "runs/explore/why_research_negative/cases.csv").open(encoding="utf-8") as h:
        cases = [r for r in csv.DictReader(h) if r["no_act"] == "no"]
    out, cited, all_acts = [], Counter(), Counter()
    for r in cases:
        base = ROOT / ("works/codings" if r["field"] == "genetic" else "runs/shared/codings") / r["imdb_id"]
        facts, conflicts = (json.loads((base / f"{n}.json").read_text(encoding="utf-8")) for n in ("facts", "conflicts"))
        acts = {a["order"]: a for a in facts["actions"]}
        own = {int(x) for x in r["research_acts"].split("|")}
        own = {o for o in own if acts[o]["success"] != "stopped"}
        kinds = {acts[o]["act"] for o in own}
        order = set()
        for e in conflicts["entries"]:
            if e["code"] in {"MV-received_order", "MT-A1"}:
                order |= (set(e["acts"]) | {x for p in e["poles"] for x in p["acts"]}) & own
        for o in own: all_acts[r["field"], acts[o]["act"]] += 1
        for o in order: cited[r["field"], acts[o]["act"]] += 1
        clean = r["harm_subject"] == r["harm_later"] == r["harm_made"] == r["harm_researcher"] == r["violated"] == r["nobody_asked"] == "no"
        out.append({"field": r["field"], "imdb_id": r["imdb_id"], "title": r["title"], "medium": r["medium"], "portrayal": r["portrayal"], "group": group(kinds), "kinds": "|".join(sorted(kinds)),
            "nothing_found": "yes" if clean else "no", "order_acts": "|".join(sorted(acts[o]["act"] for o in order)) or "none"})
    with (HERE / "act_kinds.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, list(out[0]), lineterminator="\n"); w.writeheader(); w.writerows(out)
    for f in ("medical", "psychological", "psychiatric", "genetic"):
        here = [r for r in out if r["field"] == f]
        for g in ("only_finding", "other", "making"):
            show(f"{f} {g}", [r for r in here if r["group"] == g])
        show(f"{f} only_finding, not series", [r for r in here if r["group"] == "only_finding" and r["medium"] != "series"])
        for clean in ("yes", "no"):
            show(f"{f} only_finding, nothing found: {clean}", [r for r in here if r["group"] == "only_finding" and r["nothing_found"] == clean])
            show(f"{f} the rest, nothing found: {clean}", [r for r in here if r["group"] != "only_finding" and r["nothing_found"] == clean])
        print("  acts cited as breaking an order / all research acts:", {k: f"{cited[f, k]}/{all_acts[f, k]}" for k in sorted({k for g, k in all_acts if g == f})})
        print("  works with such a charge on a research act:", sum(r["order_acts"] != "none" for r in here), "of", len(here), "| citing a discover act:", [(r["title"], r["portrayal"]) for r in here if "discover" in r["order_acts"]])


if __name__ == "__main__":
    main()
