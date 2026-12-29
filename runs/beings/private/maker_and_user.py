"""Who uses or confines a made being: its maker (or who ordered the making), somebody else, or both. Settled facts of v1, beings neither plant nor microbe.
Writes maker_and_user.csv. Run: uv run runs/beings/private/maker_and_user.py"""
import json
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = ROOT / "runs/explore/technology_subject_and_fear"
sys.path.insert(0, str(SOURCE))
import prepare  # noqa: E402


def main():
    beings = pd.read_csv(SOURCE / "beings.csv", keep_default_na=False)
    beings = beings[(beings["sample"] == "v1") & ~beings.subject.isin(["plant", "microbe"])]
    decisions, rows = prepare.read_decisions(), []
    for i, group in beings.groupby("imdb_id"):
        facts = json.loads((ROOT / "works/codings" / i / "facts.json").read_text(encoding="utf-8"))
        people = {p["id"]: p for p in facts["participants"]}
        making = prepare.find_making(i, people, facts["actions"], decisions)
        for b in group.itertuples():
            orders = {a["order"] for a, _ in making[b.being]}
            makers = {m for a, _ in making[b.being] for k in ("agents", "instigator") for m in prepare.lst(a[k])} & people.keys() - {b.being}
            users = {m for a in facts["actions"] if a["act"] in {"use", "confine"} and a["order"] not in orders and any(q["id"] == b.being and q["role"] != "topic" for q in a["patients"])
                     for k in ("agents", "instigator") for m in prepare.lst(a[k])} & people.keys() - {b.being}
            by = "nobody" if not users else "maker not told" if not makers else "maker only" if users <= makers else "others only" if not users & makers else "maker and others"
            rows.append({"imdb_id": i, "being": b.being, "name": b.name, "subject": b.subject, "made_for_use": bool(set(b.purposes.split("|")) & {"use", "weapon"}), "purposes": b.purposes, "used_by": by})
    t = pd.DataFrame(rows)
    t.to_csv(HERE.parent / "results/maker_and_user.csv", index=False, lineterminator="\n")
    print(len(t), "beings in", t.imdb_id.nunique(), "works")
    print(t.groupby("used_by").imdb_id.agg(beings="size", works="nunique").to_string())
    used = t[t.used_by != "nobody"]
    print("used, by whether the making had a use or a weapon as a purpose:")
    print(pd.crosstab(used.made_for_use, used.used_by, margins=True).to_string(), "| works:", used.groupby("made_for_use").imdb_id.nunique().to_dict())
    print(t.purposes.str.split("|").explode().value_counts().to_string())


if __name__ == "__main__":
    main()
