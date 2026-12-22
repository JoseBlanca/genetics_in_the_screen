"""Exploration check: does keeping only the violations with a human among the violators change the pie?
A violator is human when its participant `kind` includes `human` (hybrids such as `animal|human` too).
Compares, for every slice of code/analysis/violation_pie.py, the legend share (storylines over storylines
with a violation) and the angle share (storylines over the sum of the slices). Reads the v1 inputs.
Run: uv run runs/explore/violations/human_check.py"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
CODINGS = ROOT / "results/why_they_fear_us/v1/inputs/codings"
sys.path.insert(0, str(ROOT / "code/analysis"))
import violation_pie as V  # noqa: E402

conflicts = pd.read_csv(CODINGS / "conflicts.csv", dtype=str, keep_default_na=False)
participants = pd.read_csv(CODINGS / "participants.csv", dtype=str, keep_default_na=False)
kind = dict(zip(zip(participants.imdb_id, participants.id, strict=True), participants.kind, strict=True))
mv = conflicts[conflicts.code.str.startswith("MV-")]
human = [any("human" in kind[(i, v)].split("|") for v in vs.split("|")) for i, vs in zip(mv.imdb_id, mv.violator, strict=True)]


def shares(entries: pd.DataFrame) -> tuple[int, pd.Series, pd.Series]:
    goods = entries.assign(good=entries.code.str.removeprefix("MV-"))[["imdb_id", "unit", "good"]].drop_duplicates()
    slices = goods.assign(slice=goods.good.map(V.SLICE_OF))[["imdb_id", "unit", "slice"]].drop_duplicates()
    n_with = len(goods[["imdb_id", "unit"]].drop_duplicates())
    per = slices.groupby("slice").size()
    return n_with, per / n_with * 100, per / per.sum() * 100


n_all, legend_all, angle_all = shares(mv)
n_human, legend_human, angle_human = shares(mv[human])
print(f"storylines with a violation: every MV {n_all}, a human among the violators {n_human}")
print(pd.DataFrame({"legend_all": legend_all, "legend_human": legend_human, "legend_shift": legend_human - legend_all,
                    "angle_shift": angle_human - angle_all}).round(1).to_string())
