"""R005: the remaining counts of the README. Reads R003's cases.csv, act_kinds.csv (run act_kinds.py first), runs/activity/main/settled.csv, the
settled conflicts of both stores, and R002's sample (only to say how many works are left to draw). Writes veiled_knowledge.csv; prints the rest.
Run: uv run runs/explore/knowledge_itself/checks.py"""
import csv, json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "runs/explore/why_research_negative"))
from tables import newcombe

RANK = {"negative": 0, "mixed": 1, "positive": 2}  # neutral is compared with nothing


def rows(p):
    with (ROOT / p).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def main():
    cases = [r for r in rows("runs/explore/why_research_negative/cases.csv") if r["no_act"] == "no"]
    kinds = {(r["field"], r["imdb_id"]): r for r in rows("runs/explore/knowledge_itself/act_kinds.csv")}
    settled = {r["imdb_id"]: r for r in rows("runs/activity/main/settled.csv")}
    print("A. Same work, research against application (genetics, both judged)")
    for g in ("only_finding", "other", "making"):
        pairs = [(r["portrayal"], settled[i]["application"]) for (f, i), r in kinds.items() if f == "genetic" and r["group"] == g and settled[i]["application"] in (*RANK, "neutral")]
        ranked = [(RANK[a], RANK[b]) for a, b in pairs if a in RANK and b in RANK]
        print(f"  {g:13} works {len(pairs)} | research negative {sum(a == 'negative' for a, _ in pairs)}, application negative {sum(b == 'negative' for _, b in pairs)} | without neutral {len(ranked)}: research better {sum(a > b for a, b in ranked)}, worse {sum(a < b for a, b in ranked)}")
    gen = [r for (f, _), r in kinds.items() if f == "genetic"]
    for name, pool in (("all", gen), ("with a harm or violation found", [r for r in gen if r["nothing_found"] == "no"])):
        find, rest = ([r["portrayal"] == "negative" for r in pool if (r["group"] == "only_finding") == x] for x in (True, False))
        print(f"  {name}: only finding {sum(find)}/{len(find)}, the rest {sum(rest)}/{len(rest)}, difference", [round(100 * x) for x in newcombe(sum(rest), len(rest), sum(find), len(find))])
    print("B. Agreed, and nothing found:", Counter(r["portrayal"] for r in cases if r["consent_status"] == "agreed" and kinds[r["field"], r["imdb_id"]]["nothing_found"] == "yes"))
    out = []
    for store in ("works/codings", "runs/shared/codings"):
        files = sorted((ROOT / store).glob("*/conflicts.json"))
        for p in files:
            title = json.loads((p.parent / "facts.json").read_text(encoding="utf-8"))["title"]
            for e in json.loads(p.read_text(encoding="utf-8"))["entries"]:
                if e["code"] == "MT-A2":
                    veil, known = e["poles"]
                    kind = "science_or_mankind" if known["whose"] in {"science", "humankind"} else "a_people" if known["whose"] == "a_people" else "one's own or a person's"
                    out.append({"store": store, "imdb_id": p.parent.name, "title": title, "knowledge_for": kind, "veil": veil["value"], "answer": {"pole_1": "veil", "pole_2": "knowing"}.get(e["answer"], e["answer"]), "conflict": e["conflict"]})
        print("C.", store, len(files), "works;", Counter((o["knowledge_for"], o["answer"]) for o in out if o["store"] == store))
    with (HERE / "veiled_knowledge.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, list(out[0]), lineterminator="\n"); w.writeheader(); w.writerows(out)
    for o in out:
        if o["knowledge_for"] == "science_or_mankind": print("  ", o["title"], "|", o["veil"], "|", o["answer"])
    held = {r["imdb_id"] for r in rows("runs/portrayals/private/sample.csv")}
    print("D. Works left to draw, without R002's sample:", Counter(r["field"] for r in cases if r["imdb_id"] not in held), len({r["imdb_id"] for r in cases if r["imdb_id"] not in held}))
    psych = [p.name for p in (ROOT / "runs/portrayals/private").glob("*psych*")]
    print("   R002 psychiatry files to exclude as well:", psych)


if __name__ == "__main__":
    main()
