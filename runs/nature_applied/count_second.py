"""Count the agents' reading (run_n): uv run runs/nature_applied/count_second.py [--list]"""

import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
KINDS = {"pest_control", "farming_forestry", "species_introduction", "wildlife_ecosystem_management", "conservation", "making_habitable", "one_animal"}
LEVELS = ("central", "relevant", "mention", "none")
PERIODS = ("before 1960", "1960-1989", "1990-2009", "2010 on")


def main() -> None:
    with (HERE / "sample.tsv").open(encoding="utf-8", newline="") as f:
        sample = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    why = json.loads((HERE / "reading.json").read_text(encoding="utf-8"))["why"]
    answers = {}
    for path in sorted((ROOT / "runs/shared/run_n/reading").glob("*-c1/*.applied.json")):
        a = json.loads(path.read_text(encoding="utf-8"))
        p = a["practice"]
        bad = p["relevance"] not in LEVELS or not set(p["kinds"]) <= KINDS or (p["relevance"] == "none") != (p["main_kind"] == "none")
        if bad or a["imdb_id"] in answers or a["imdb_id"] != path.name.split(".")[0]:
            print("check:", path, p["relevance"], p["kinds"], p["main_kind"])
        answers[a["imdb_id"]] = a
    print(f"{len(why)} to read, {len(answers)} read, missing {sorted(why.keys() - answers.keys())}, extra {sorted(answers.keys() - why.keys())}")
    usable = {i: a for i, a in answers.items() if a["is_fiction"] == "yes" and a["file"] in ("right", "partly")}
    print("left out, not fiction or wrong file:", len(answers) - len(usable))
    for reason in sorted(set(why.values())):
        print(f"  {reason}: {dict(Counter(a['practice']['relevance'] for i, a in usable.items() if why[i] == reason))}")
    kept = {i: a for i, a in usable.items() if a["practice"]["relevance"] in ("central", "relevant")}
    print("kept:", len(kept), "not sure:", sum(a["sure"] == "no" for a in kept.values()), "genetic drives too:", sum(a["genetic"] in ("central", "relevant") for a in kept.values()),
          "study drives too:", sum(a["study"]["relevance"] in ("central", "relevant") for a in kept.values()))
    for period in PERIODS:
        c = Counter(a["practice"]["relevance"] for i, a in kept.items() if sample[i]["period"] == period)
        print(f"  {period}: central {c['central']}, relevant {c['relevant']}, looked at {sum(r['period'] == period for r in sample.values())}")
    for kind, n in Counter(a["practice"]["main_kind"] for a in kept.values()).most_common():
        print(f"  {kind}: {n}, central {sum(a['practice']['main_kind'] == kind and a['practice']['relevance'] == 'central' for a in kept.values())}")
    print("by score group:", {g: f"{sum(sample[i]['score_group'] == g for i in kept)}/{sum(r['score_group'] == g for r in sample.values())}" for g in "123456"})
    if "--list" in sys.argv:
        for i, a in sorted(kept.items(), key=lambda x: (x[1]["practice"]["main_kind"], x[1]["practice"]["relevance"])):
            print(f"{a['practice']['main_kind'][:9]} {a['practice']['relevance'][:4]} {'?' if a['sure'] == 'no' else ' '} {sample[i]['title'][:36]} {sample[i]['year']} | {a['practice']['content'][:150]}")


if __name__ == "__main__":
    main()
