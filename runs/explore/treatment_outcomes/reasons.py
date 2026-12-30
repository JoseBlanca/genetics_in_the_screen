"""The coders' reason for every value in works.csv, beside it. Writes reasons.csv. Run after acts.py."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
rows = lambda p: list(csv.DictReader((ROOT / p).open(encoding="utf-8")))
works = rows("runs/explore/treatment_outcomes/works.csv")
gen = {r["imdb_id"]: r["reason_therapy"] for r in rows("runs/explore/genetic_therapy/settled.csv")}


def split_reason(field, i, kind, value):
    main = ROOT / f"runs/{field}_split/main/coders"
    t = [p for p in main.glob(f"split-t*/{i}.json")]
    c = t or sorted(p for p in main.glob(f"split-b*-c1/{i}.json"))
    assert len(c) == 1, (field, i, kind, len(c))
    d = json.loads(c[0].read_text(encoding="utf-8"))[kind]
    assert d["value"] == value, (field, i, kind, d["value"], value)
    return d["reason"]


out = []
for w in works:
    f, k, i = w["field"], w["kind"], w["imdb_id"]
    if f == "genetics":
        r = gen[i]
    elif f == "medicine":
        d = json.loads((ROOT / f"runs/shared/codings/{i}/judgements.json").read_text(encoding="utf-8"))
        r = next(p["reason"] for p in d["portrayal"] if p["field"] == "medical")
    else:
        r = split_reason(f, i, k, w["value"])
    out.append((f, k, i, w["title"], w["value"], w["derived_result"], w["coded_result"], r))
with (HERE / "reasons.csv").open("w", encoding="utf-8", newline="") as h:
    q = csv.writer(h, lineterminator="\n")
    q.writerow(("field", "kind", "imdb_id", "title", "value", "derived_result", "coded_result", "reason"))
    q.writerows(out)
print(len(out))
