"""R005: what the settled coding already says for or against knowing, in the works of R003 (cases.csv). Reads conflicts.json and facts.json.
Three sources: MT-A2 (veiled against known), MV-received_order (an order said to be broken) and MV-knowledge (truth hidden, research suppressed).
Each is tied to the research when it cites a research act. Writes codes.csv; prints counts. Run: uv run runs/explore/knowledge_itself/existing_codes.py"""
import csv, json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FIELDS = ("medical", "psychological", "psychiatric", "genetic")
VALUES = ("negative", "mixed", "neutral", "positive")
CODES = ("MT-A2", "MV-received_order", "MV-knowledge")


def main():
    with (ROOT / "runs/explore/why_research_negative/cases.csv").open(encoding="utf-8") as h:
        cases = [r for r in csv.DictReader(h) if r["no_act"] == "no"]
    out = []
    for r in cases:
        base = ROOT / ("works/codings" if r["field"] == "genetic" else "runs/shared/codings") / r["imdb_id"]
        facts, conflicts = (json.loads((base / f"{n}.json").read_text(encoding="utf-8")) for n in ("facts", "conflicts"))
        research = {int(x) for x in r["research_acts"].split("|")}
        acts = {a["order"]: a for a in facts["actions"]}
        for e in conflicts["entries"]:
            if e["code"] in CODES:
                cited = set(e["acts"]) | {x for p in e["poles"] for x in p["acts"]}
                veil = [p for p in e["poles"] if p["value"] == "knowledge"]
                out.append({"field": r["field"], "imdb_id": r["imdb_id"], "title": r["title"], "portrayal": r["portrayal"], "code": e["code"], "centrality": e["centrality"],
                    "on_research": "yes" if cited & research else "no", "act_kinds": "|".join(sorted({acts[x]["act"] for x in cited & research if x in acts})) or "none",
                    "whose_knowledge": veil[0]["whose"] if veil else "not_applicable", "answer": e["answer"], "claimed_good": e["other"].get("claimed_good", "not_applicable"), "vice": e["other"].get("vice", "not_applicable"), "conflict": e["conflict"]})
    with (HERE / "codes.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, list(out[0]), lineterminator="\n"); w.writeheader(); w.writerows(out)
    for f in FIELDS:
        rows = {r["imdb_id"]: r["portrayal"] for r in cases if r["field"] == f}
        print("\n", f, len(rows), dict(Counter(rows.values())))
        for name, test in {"MT-A2": lambda o: o["code"] == "MT-A2", "MT-A2 on research": lambda o: o["code"] == "MT-A2" and o["on_research"] == "yes",
                "order broken": lambda o: o["code"] == "MV-received_order", "order broken, on research": lambda o: o["code"] == "MV-received_order" and o["on_research"] == "yes",
                "order broken for knowledge": lambda o: o["code"] == "MV-received_order" and "knowledge" in o["claimed_good"],
                "truth hidden or research suppressed": lambda o: o["code"] == "MV-knowledge"}.items():
            ids = {o["imdb_id"] for o in out if o["field"] == f and test(o)}
            print(f"  {name:36}", len(ids), {v: sum(rows[i] == v for i in ids) for v in VALUES})
    kinds = Counter(k for o in out if o["code"] == "MV-received_order" and o["on_research"] == "yes" for k in o["act_kinds"].split("|"))
    print("\nresearch acts said to break an order, by kind of act:", kinds)


if __name__ == "__main__":
    main()
