"""First count of the agents' reading of the naturalists' draw: uv run runs/nature/count_reading.py"""

import csv
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent / "shared/run_f/reading"
DRIVING = {"central", "relevant"}
VALUES = {"experiment": {"yes", "no", "not_stated"}, "cost_to_animal": {"none", "disturbance", "injury_or_death", "not_stated", "not_applicable"},
          "studied": {"animals", "plants", "environment", "fossils", "other_planet"}}


def main() -> None:
    reading = json.loads((HERE / "reading.json").read_text(encoding="utf-8"))
    answers = {i: json.loads((RUN / a["name"] / f"{i}.nature.json").read_text(encoding="utf-8")) for r in reading["rounds"] for a in r["agents"] for i in a["works"]}
    local = {a["imdb"]: a["relevance"] for a in map(json.loads, (HERE / "qwen_nature.jsonl").read_text(encoding="utf-8").splitlines())}
    for i, a in answers.items():
        bad = {k: set(a["nature"][k]) - v for k, v in VALUES.items() if set(a["nature"][k]) - v}
        if a["imdb_id"] != i or bad:
            print("wrong value", i, bad)
    print(len(answers), Counter(a["file"] for a in answers.values()), "fiction", Counter(a["is_fiction"] for a in answers.values()))
    with (HERE / "sample.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    good = {i: a for i, a in answers.items() if a["file"] in ("right", "partly") and a["is_fiction"] == "yes"}
    for period in dict.fromkeys(r["period"] for r in rows):
        mine = [good[r["imdb"]] for r in rows if r["period"] == period and r["imdb"] in good]
        c = Counter(a["nature"]["relevance"] for a in mine)
        unsure = Counter(a["nature"]["relevance"] for a in mine if a["sure"] == "no")
        print(period, dict(c), "unsure", dict(unsure))
    tenth = [i for i, w in reading["why"].items() if "tenth" in w]
    print("random tenth", Counter(answers[i]["nature"]["relevance"] for i in tenth), "| local central ->", Counter(answers[i]["nature"]["relevance"] for i in answers if local.get(i) == "central"))
    drive = {i: a for i, a in good.items() if a["nature"]["relevance"] in DRIVING}
    print(len(drive), "driven;", "genetic", sum(a["genetic"] in DRIVING for a in drive.values()), "medical research", sum(a["medical_research"]["relevance"] in DRIVING for a in drive.values()),
          "treating", sum(a["treating"]["relevance"] in DRIVING for a in drive.values()), "defends", sum(a["nature"]["defends_nature"] == "yes" for a in drive.values()))
    for key in ("studied", "experiment", "cost_to_animal"):
        print(key, Counter("+".join(sorted(a["nature"][key])) for a in drive.values()).most_common(12))
    print("experiment x cost", Counter((("yes" if "yes" in a["nature"]["experiment"] else "no"), max((c for c in a["nature"]["cost_to_animal"]), key=["not_applicable", "not_stated", "none", "disturbance", "injury_or_death"].index, default="empty")) for a in drive.values()))
    title = {r["imdb"]: f"{r['title']} ({r['year']})" for r in rows}
    for i in [r["imdb"] for r in rows if r["imdb"] in drive and drive[r["imdb"]]["nature"]["relevance"] == "central"][::9]:
        print("-", title[i], drive[i]["nature"]["experiment"], drive[i]["nature"]["cost_to_animal"], "|", drive[i]["nature"]["content"][:230])


if __name__ == "__main__":
    main()
