"""What the agents' reading of the drawn works found: uv run runs/medical/draw/read_results.py
Checks every answer, compares the 40 works read twice, and lists the works by period in the order of the draw
(results.tsv). A work qualifies when medicine is central or relevant."""

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DRAW, RUN = ROOT / "runs/medical/draw", ROOT / "runs/shared/run_d"
FIELDS = {"genetic", "reproductive", "medical", "psychiatric", "psychological", "mind_not_stated", "veterinary"}
DRIVING = {"central", "relevant"}


def get_relevance(answer: dict, field: str) -> str:
    return next((f["relevance"] for f in answer["fields"] if f["field"] == field), "none")


def main() -> None:
    reading = json.loads((DRAW / "reading.json").read_text(encoding="utf-8"))
    answers: dict[str, dict[str, dict]] = {"c1": {}, "c2": {}}
    problems = []
    for agent in reading["agents"]:
        for imdb_id in agent["works"]:
            path = RUN / "reading" / agent["name"] / f"{imdb_id}.reading.json"
            if not path.exists():
                problems.append(f"{path.name} missing ({agent['name']})")
                continue
            a = json.loads(path.read_text(encoding="utf-8"))
            names = [f["field"] for f in a["fields"]]
            if a["imdb_id"] != imdb_id or set(names) - FIELDS or len(names) != len(set(names)) \
                    or {f["relevance"] for f in a["fields"]} - {*DRIVING, "mention"} \
                    or a["is_fiction"] not in ("yes", "no") or a["file"] not in ("right", "wrong", "partly", "unreadable") \
                    or a["sure"] not in ("yes", "no"):
                problems.append(f"{path.name}: a wrong value ({agent['name']})")
                continue
            answers[agent["name"][-2:]][imdb_id] = a
    print("problems:", problems or "none")
    pairs = [(i, answers["c1"][i], answers["c2"][i]) for i in reading["twice"] if i in answers["c1"] and i in answers["c2"]]
    same = sum((get_relevance(a, "medical") in DRIVING) == (get_relevance(b, "medical") in DRIVING) for _, a, b in pairs)
    exact = sum(get_relevance(a, "medical") == get_relevance(b, "medical") for _, a, b in pairs)
    print(f"read twice: {len(pairs)}; same on whether medicine drives {same}; same relevance {exact}")
    with (DRAW / "local/sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    for i, a, b in pairs:
        if (get_relevance(a, "medical") in DRIVING) != (get_relevance(b, "medical") in DRIVING):
            title = next(r["title"] for r in rows if r["imdb"] == i)
            print("  differ:", title, get_relevance(a, "medical"), "/", get_relevance(b, "medical"), "|", a["doubt"][:200], "|", b["doubt"][:200])
    counts, by_why = Counter(), Counter()
    with (DRAW / "results.tsv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(("period", "number", "imdb", "title", "year", "kind", "why_read", "fiction", "file", "medical", "genetic", "others", "sure", "place", "story"))
        for r in rows:
            i, why = r["imdb"], reading["why"].get(r["imdb"], "not read")
            a = answers["c1"].get(i)
            if a is None:
                counts[r["period"], "not read by an agent"] += 1
                continue
            medical = get_relevance(a, "medical")
            state = "not fiction" if a["is_fiction"] == "no" else f"{a['file']} file" if a["file"] in ("wrong", "unreadable") else medical
            counts[r["period"], state] += 1
            by_why[why, state in DRIVING] += 1
            others = " ".join(f"{x['field']}:{x['relevance']}" for x in a["fields"] if x["field"] not in ("medical", "genetic"))
            w.writerow((r["period"], r["number"], i, r["title"], r["year"], r["kind"], why, a["is_fiction"], a["file"], medical,
                        get_relevance(a, "genetic"), others or "none", a["sure"], r["place"], a["story"]))
    for period in ("before 1960", "1960-1989", "1990-2009", "2010 on"):
        found = {s: n for (p, s), n in sorted(counts.items()) if p == period}
        print(period, "| qualify:", found.get("central", 0) + found.get("relevant", 0), "|", found)
    print(dict(by_why))


if __name__ == "__main__":
    main()
