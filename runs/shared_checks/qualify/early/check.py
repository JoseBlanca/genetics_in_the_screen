"""Check that early_out.json has one well-formed record per work of early_in.json."""

import json
from collections import Counter
from pathlib import Path

FOLDER = Path("runs/shared_checks/qualify")
KEYS = [
    "n", "work", "title", "year", "qualifies", "group", "techniques", "reason",
    "rule", "sources_read", "certainty", "other_titles",
]  # fmt: skip

works = json.loads((FOLDER / "early_in.json").read_text())
records = json.loads((FOLDER / "early_out.json").read_text())
problems = []
if [(w["n"], w["work"]) for w in works] != [(r["n"], r["work"]) for r in records]:
    problems.append("the works or their order differ")
for work, record in zip(works, records, strict=True):
    n = record["n"]
    first = work["titles"][0]
    if list(record) != KEYS:
        problems.append(f"{n}: keys")
    if (record["title"], record["year"]) != (first["title"], first["year"]):
        problems.append(f"{n}: title or year")
    if any(value is None or value == "" for value in record.values()):
        problems.append(f"{n}: empty value")
    if record["qualifies"] not in {"yes", "no", "not_enough_known"}:
        problems.append(f"{n}: qualifies")
    if record["group"] not in {"A", "B", "A and B", "not_applicable"}:
        problems.append(f"{n}: group")
    if record["certainty"] not in {"high", "medium", "low"}:
        problems.append(f"{n}: certainty")
    if (record["qualifies"] == "yes") != (record["group"] != "not_applicable"):
        problems.append(f"{n}: group against verdict")
    if (record["qualifies"] == "no") != (record["rule"] != "not_applicable"):
        problems.append(f"{n}: rule against verdict")
    if not record["sources_read"]:
        problems.append(f"{n}: no sources")
print(len(works), len(records), len({r["work"] for r in records}), problems)
print(Counter(r["qualifies"] for r in records), Counter(r["group"] for r in records))
print(Counter((r["qualifies"], r["certainty"]) for r in records))
