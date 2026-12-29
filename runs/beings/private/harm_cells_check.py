"""Do the manuscript's harm figures (results/why_they_fear_us/v1/harm_problems) depend on counting as changed everybody "affected" by an act of changing? Runs
code/harm_cells.py as it is and with the corrected reading of the exploration (prepare.is_changed and change_decisions.csv), on the kept inputs. Reads results/, writes only
runs/beings/results/. Those experimented on stay as they are. Run: PYTHONPATH=code uv run runs/beings/private/harm_cells_check.py"""
import json
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "code"), str(ROOT / "runs/explore/technology_subject_and_fear")]
import harm_cells as H  # noqa: E402
import prepare  # noqa: E402

INPUTS = ROOT / "results/why_they_fear_us/v1/inputs"
OUT = HERE.parent / "results"
KEEP = {"unforeseen", "accepted"}


def make_rule(undecided_as, log):
    decisions, cache, original = prepare.read_decisions(), {}, H._is_made

    def changed_in(story, act, patient):
        if story.imdb_id not in cache:
            folder = next(f for f in (H.R.CODINGS / story.imdb_id, H.R.MEDICAL_CODINGS / story.imdb_id) if (f / "facts.json").exists()) if story.cell in H._GENETIC_CELLS else H.R.MEDICAL_CODINGS / story.imdb_id
            facts = json.loads((folder / "facts.json").read_text(encoding="utf-8"))
            cache[story.imdb_id] = ({p["id"]: p for p in facts["participants"]}, facts["actions"])
        people, acts = cache[story.imdb_id]
        who = patient.participant
        given = decisions.get((story.imdb_id, who, str(act.order)), decisions.get((story.imdb_id, who, "all")))
        if given is not None:
            return given == "yes"
        how = [(a, q) for a in acts if a["act"] == "modify" for q in a["patients"] if q["id"] == who]
        if who in people and prepare.is_changed(people[who], how):
            return True
        log.add((story.cell.value, story.imdb_id, who))
        return undecided_as

    def find_beings(story, start):
        H._is_made = lambda act, patient, changed: original(act, patient, changed) and not (
            patient.role == "affected" and patient.participant not in changed and act.kind == "modify" and not act.experimental and not changed_in(story, act, patient))
        try:
            return FIND(story, start)
        finally:
            H._is_made = original

    return find_beings


FIND = H._find_beings


def run(name):
    path = OUT / f"harm_cells_{name}.csv"
    H.run(H.Sources(tables=INPUTS / "codings", medicine=INPUTS / "medicine.csv", nature=INPUTS / "nature.csv", codings=H.R.CODINGS, medical_codings=H.R.MEDICAL_CODINGS), path)
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def shares(table):
    t = table[table.counted == "yes"]
    kinds = t.harm.str.split("|").map(set)
    return pd.DataFrame({"cell": t.cell, "not_sought": kinds.map(lambda k: bool(k & KEEP)), "sought": kinds.map(lambda k: "sought" in k), "n": 1}).groupby("cell").sum()


def main():
    now = run("as_it_is")
    kept = pd.read_csv(INPUTS / "harm_cells.csv", dtype=str, keep_default_na=False)
    print("same as the kept table:", now.equals(kept), "| rows that differ:", int((now != kept).any(axis=1).sum()) if now.shape == kept.shape else "another shape")
    out = [shares(now).add_suffix("_now")]
    for name, value in (("undecided_not_changed", False), ("undecided_changed", True)):
        log = set()
        H._find_beings = make_rule(value, log)
        new = run(name)
        H._find_beings = FIND
        diff = (new != now).any(axis=1)
        print(name, "| undecided:", len(log), sorted(log)[:12], "| rows that change:", int(diff.sum()))
        for i in new[diff].index[:20]:
            print("  ", now.cell[i], now.imdb_id[i], now.title[i], {c: (now[c][i], new[c][i]) for c in new.columns if now[c][i] != new[c][i]})
        out.append(shares(new).add_suffix(f"_{name}"))
    print(pd.concat(out, axis=1).to_string())


if __name__ == "__main__":
    main()
