"""Agreement of the works coded twice in the main run, question by question. It prints no link between the two sheets.
Run: uv run runs/beings/private/agree_main.py first|all -> results/main/agreement_<which>.csv, disagreements_<which>.csv"""
import sys

import pandas as pd
from agree import kappa
from check_v2 import HAPPENED, NA, NS
from main_data import BREAKS, FIELDS, OUT, read, recognise

which = sys.argv[1]
OUT.mkdir(parents=True, exist_ok=True)
rows, differ = [], []
for sheet, fields in FIELDS.items():
    a, b = read(sheet, "c1"), read(sheet, "c2")
    if which == "first":
        a, b = a[a.batch.isin(["b01", "b02"])], b[b.batch.isin(["b01", "b02"])]
    both = a.index.intersection(b.index)
    a, b = a.loc[both], b.loc[both]
    print(sheet, len(both), "beings twice; applies differs:", [k for k in both if a.applies[k] != b.applies[k]], "no in both:", [k for k in both if a.applies[k] == b.applies[k] == "no"])
    ok = (a.applies == "yes") & (b.applies == "yes")
    a, b = a[ok].copy(), b[ok].copy()
    if sheet == "standing":
        for t in (a, b):
            for k in ("R1", "R2", "R3", "R4", "R5"):
                t[k] = [recognise(x)[k] for _, x in t.iterrows()]
        fields = [*fields, "R1", "R2", "R3", "R4", "R5"]
    else:
        for t in (a, b):
            t["breaks away"] = t[list(BREAKS)].isin(HAPPENED).any(axis=1).map({True: "yes", False: "no"})
        fields = [*fields, "breaks away"]
    for f in fields:
        pairs = list(zip(a[f], b[f], strict=True))
        same, k = kappa(pairs)
        said = [x for p in pairs for x in p if x != NA]
        rows.append({"sheet": sheet, "question": f, "beings": len(pairs), "same": same, "kappa": k, "not_shown": sum(x in {NS, "unknown"} for x in said) / max(1, len(said)), "answers": str(dict(pd.Series([x for p in pairs for x in p]).value_counts()))})
        differ += [{"sheet": sheet, "imdb_id": i[0], "being": i[1], "question": f, "first": x, "second": y} for i, (x, y) in zip(a.index, pairs, strict=True) if x != y]
pd.DataFrame(rows).to_csv(OUT / f"agreement_{which}.csv", index=False, lineterminator="\n", float_format="%.3f")
pd.DataFrame(differ).to_csv(OUT / f"disagreements_{which}.csv", index=False, lineterminator="\n")
with pd.option_context("display.width", 250, "display.max_colwidth", 120, "display.max_rows", 200):
    print(pd.DataFrame(rows).round(2).to_string(index=False))
