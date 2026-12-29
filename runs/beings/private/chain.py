"""Institution -> scientist -> made being: scientists of v1 with where they stand to the institution they serve (results/why_they_fear_us/v1) and the made beings they have power over
(settled facts: they made or changed it, or use, confine or damage it). Writes results/chain_cases.csv. Run: uv run runs/beings/private/chain.py"""
import json
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
RUNS, ROOT = HERE.parents[1], HERE.parents[2]
SOURCE = RUNS / "explore/technology_subject_and_fear"
sys.path.insert(0, str(SOURCE))
import prepare  # noqa: E402

POWER = {"use", "confine", "damage"}


def main():
    people = pd.read_csv(ROOT / "results/why_they_fear_us/v1/institutions/scientist_cases.csv", keep_default_na=False)
    beings = pd.read_csv(SOURCE / "beings.csv", keep_default_na=False)
    beings = beings[(beings["sample"] == "v1") & ~beings.subject.isin(["plant", "microbe"])]
    decisions = prepare.read_decisions()
    rows = []
    for i, group in beings.groupby("imdb_id"):
        facts = json.loads((ROOT / "works/codings" / i / "facts.json").read_text(encoding="utf-8"))
        acts = sorted(facts["actions"], key=lambda a: a["order"])
        making = prepare.find_making(i, {p["id"]: p for p in facts["participants"]}, acts, decisions)
        for b in group.itertuples():
            makers = {m for a, _ in making[b.being] for m in prepare.lst(a["agents"])}
            holders = {m for a in acts if a["act"] in POWER and any(q["id"] == b.being and q["role"] != "source" for q in a["patients"]) for m in prepare.lst(a["agents"])}
            for s in people[(people.imdb_id == i) & people.participant.isin((makers | holders) - {b.being})].itertuples():
                rows.append({"imdb_id": i, "unit": s.unit, "scientist": s.participant, "scientist_name": s.name, "affiliation": s.affiliation, "position": s.position, "framing": s.framing, "framing_end": s.framing_end,
                             "being": b.being, "being_name": b.name, "subject": b.subject, "mind": b.mind, "made_it": s.participant in makers, "uses_or_confines_it": s.participant in holders})
    table = pd.DataFrame(rows)
    table.to_csv(HERE.parent / "results/chain_cases.csv", index=False, lineterminator="\n")
    t = table.drop_duplicates(["imdb_id", "unit", "scientist"])
    # a case is a scientist in a storyline: a series counts the same person once per storyline
    print(len(table), "rows;", len(t), "scientist-storyline cases;", len(t.drop_duplicates(["imdb_id", "scientist"])), "scientists in", t.imdb_id.nunique(), "works")
    print(pd.crosstab(t.position, t.affiliation).to_string())
    print(pd.crosstab(t.position, [t.framing, t.framing_end]).to_string())


if __name__ == "__main__":
    main()
