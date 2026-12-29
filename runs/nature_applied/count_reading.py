"""Count what the local model's first reading lets in: uv run runs/nature_applied/count_reading.py. An upper limit (rules_draft.md)."""

import csv
import json
from collections import Counter
from pathlib import Path

from judge_applied import is_applied

HERE = Path(__file__).resolve().parent


def main() -> None:
    with (HERE / "sample.tsv").open(encoding="utf-8", newline="") as f:
        sample = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    answers = {a["imdb"]: a for a in map(json.loads, (HERE / "qwen_applied.jsonl").read_text(encoding="utf-8").splitlines())}
    print(f"{len(sample)} drawn, {len(answers)} read; not read: {[sample[i]['title'] for i in sample if i not in answers]}")
    why = Counter()
    kept = []
    for i, a in answers.items():
        reason = ("not fiction" if not a["is_fiction"] else "not readable" if a["readable"] == "no" else "other work's file" if a["file_matches_title"] == "no"
                  else "genetic" if a["genetic"] == "yes" else "mention" if is_applied(a) and a["relevance"] == "mention" else "in" if is_applied(a) else "no such work")
        why[reason] += 1
        if reason == "in":
            kept.append(a)
    print(dict(why))
    print("genetic partly:", sum(a["genetic"] == "partly" for a in kept), "borderline:", sum(a["borderline"] for a in kept))
    print("relevance:", dict(Counter(a["relevance"] for a in kept)))
    print("period:", dict(Counter(sample[a["imdb"]]["period"] for a in kept)))
    print("score group, in / read:", {g: f"{sum(sample[a['imdb']]['score_group'] == g for a in kept)}/{sum(sample[i]['score_group'] == g for i in answers)}" for g in "123456"})
    print("main kind:", Counter(a["main_kind"] for a in kept).most_common())
    print("any kind:", Counter(k for a in kept for k in set(a["kinds"])).most_common())
    for a in kept:
        r = sample[a["imdb"]]
        print(f"{a['main_kind'][:14]:15}{a['relevance'][:4]} {r['title'][:34]} {r['year']} | {a['what_they_do'][:125]}")


if __name__ == "__main__":
    main()
