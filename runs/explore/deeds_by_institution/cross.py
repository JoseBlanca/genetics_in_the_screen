"""Exploration (2026-12-25): the scientists' deeds crossed with who they work for, over the v1 tables.

Shares: one vote per work in each cell. The adjusted difference compares creators with alterers inside each
kind of employer, then averages with the creators' own mix of employers (and the same with cost and aim).
Run: uv run runs/explore/deeds_by_institution/cross.py
"""

from pathlib import Path

import pandas as pd

V1 = Path("results/why_they_fear_us/v1")
KEY = ["imdb_id", "unit", "participant"]
GROUP = {
    "academia": "knowledge", "medical": "knowledge", "independent": "own",
    "corporation": "powerful", "military": "powerful", "government": "powerful",
}


def read_cases() -> pd.DataFrame:
    deeds = pd.read_csv(V1 / "deeds/deed_cases.csv", dtype=str, keep_default_na=False)
    who = pd.read_csv(V1 / "institutions/scientist_cases.csv", dtype=str, keep_default_na=False)
    cases = deeds.merge(who[[*KEY, "affiliation", "position", "framing_end"]], on=KEY, validate="one_to_one")
    if len(cases) != len(deeds):
        msg = f"{len(deeds) - len(cases)} deed cases have no institution case"
        raise ValueError(msg)
    cases["group"] = cases["affiliation"].map(GROUP).fillna("other")
    return cases


def count_shares(cases: pd.DataFrame, by: list[str], verdict: str = "framing") -> pd.DataFrame:
    judged = cases[cases[verdict] != "not_applicable"]
    rows = []
    for key, cell in judged.groupby(by):
        votes = pd.crosstab(cell["imdb_id"], cell[verdict], normalize="index").mean()
        rows.append((*key, len(cell), cell["imdb_id"].nunique(), *(round(100 * votes.get(f, 0)) for f in ("villain", "ambivalent", "neutral", "hero"))))
    return pd.DataFrame(rows, columns=[*by, "cases", "works", "villain", "ambivalent", "neutral", "hero"])


if __name__ == "__main__":
    pd.set_option("display.width", 200, "display.max_rows", 200)
    c = read_cases()
    print(len(c), c["deed"].value_counts().to_dict(), c["aim"].value_counts().to_dict(), c["cost"].value_counts().to_dict())
    for by in (["deed", "group"], ["deed", "affiliation"], ["group", "aim"], ["affiliation", "aim"]):
        print(count_shares(c, by).to_string(index=False))
    print("last verdict"); print(count_shares(c, ["deed", "group"], "framing_end").to_string(index=False))
