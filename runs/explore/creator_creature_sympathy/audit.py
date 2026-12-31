"""Phase 1, step 1 of R013: which scientist-being pairs exist, where each comes from, and why records do not match.
Reads chain_cases.csv, beings_first_coding.csv, main_works.json, act_parts.csv, storylines and the fact codings; writes candidates_all.csv
and coverage.csv. Prints no verdicts, framings or recognition. Run: uv run runs/explore/creator_creature_sympathy/audit.py"""
import json
from collections import Counter
from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
RESULTS = ROOT / "runs/beings/results"
MAKING = {("product", "create"), ("affected", "modify")}
POWER = {"use", "confine", "damage"}
DONE = {"achieved", "partial", "unintended"}


def lst(x):
    return x if isinstance(x, list) else [] if x is None else [x]


def read(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def units_of(act):
    return set(lst(act.get("units") or act.get("unit"))) or {"not_applicable"}


def main():
    chain = read(RESULTS / "chain_cases.csv")
    coded = read(RESULTS / "main/beings_first_coding.csv").set_index(["imdb_id", "being"])
    asked = json.loads((ROOT / "runs/beings/private/main_works.json").read_text(encoding="utf-8"))
    parts = read(ROOT / "results/why_they_fear_us/v1/inputs/act_parts.csv").set_index(["imdb_id", "order", "being"]).part
    works = read(ROOT / "results/why_they_fear_us/v1/inputs/codings/works.csv").set_index("imdb_id")
    facts = {i: json.loads((ROOT / f"works/codings/{i}/facts.json").read_text(encoding="utf-8")) for i in chain.imdb_id.unique()}
    rows = []
    for r in chain.itertuples():
        f = facts[r.imdb_id]
        people = {p["id"]: p for p in f["participants"]}
        own = [a for a in f["actions"] if r.scientist in lst(a["agents"])]
        makes = [a for a in own if any(q["id"] == r.being and (q["role"], a["act"]) in MAKING for q in a["patients"])]
        real = [a for a in makes if a["act"] == "create" or parts.get((r.imdb_id, str(a["order"]), r.being), "not_listed") == "changed"]
        holds = [a for a in own if a["act"] in POWER and any(q["id"] == r.being and q["role"] != "source" for q in a["patients"])]
        key = (r.imdb_id, r.being)
        listed = {b["id"] for b in asked.get(r.imdb_id, {"beings": []})["beings"]}
        why = ("matched" if key in coded.index else "work not in the being coding" if r.imdb_id not in asked
               else "over the four-beings cap" if r.being not in listed else "asked, but a coder says it was never made or changed")
        role = "not a maker" if r.made_it != "True" else "makes or changes it" if real else "tried only, or reached but did not change it"
        rows.append({
            "imdb_id": r.imdb_id, "title": works.title[r.imdb_id], "year": works.year[r.imdb_id], "type": works.type[r.imdb_id], "unit": r.unit,
            "scientist": r.scientist, "scientist_name": r.scientist_name, "being": r.being, "being_name": r.being_name, "subject": r.subject,
            "mode": "created" if any(a["act"] == "create" for a in real) else "changed" if real else "none",
            "scientist_is": people[r.scientist].get("collectivity", "not_stated"), "being_is": people[r.being].get("collectivity", "not_stated"),
            "role": role, "keeps_or_uses_it": bool(holds), "position": r.position, "match": why,
            "making_acts": "|".join(str(a["order"]) for a in real), "making_units": "|".join(sorted(set().union(*map(units_of, real)))) if real else "none",
            "acts_have_units": bool(real) and any("unit" in a or "units" in a for a in real),
            "success": "|".join(sorted({str(a.get("success")) for a in real})) or "none", "agency": "|".join(sorted({str(a.get("agency")) for a in real})) or "none",
            "instigated_by_another": any(set(lst(a.get("instigator"))) - {r.scientist, "none", "not_applicable", "not_stated"} for a in real),
        })
    t = pd.DataFrame(rows)
    t["same_unit"] = [u == "not_applicable" or u in m.split("|") for u, m in zip(t.unit, t.making_units, strict=True)]
    t.to_csv(OUT / "candidates_all.csv", index=False, lineterminator="\n")
    pair = ["imdb_id", "scientist", "being"]

    def size(x):
        return {"rows": len(x), "pairs": len(x.drop_duplicates(pair)), "beings": len(x.drop_duplicates(["imdb_id", "being"])), "works": x.imdb_id.nunique()}
    maker = t[t.role != "not a maker"]
    cover = [{"step": k} | size(v) for k, v in {
        "all of chain_cases": t, "made_it is True": maker, "... matched": maker[maker.match == "matched"],
        **{f"... not matched: {w}": maker[maker.match == w] for w in sorted(set(maker.match) - {"matched"})},
        "... matched and really changed it": maker[(maker.match == "matched") & (maker.role == "makes or changes it")],
        "... and in the storyline of the making": maker[(maker.match == "matched") & (maker.role == "makes or changes it") & maker.same_unit]}.items()]
    print(pd.DataFrame(cover).to_string())
    pd.DataFrame(cover).to_csv(OUT / "coverage.csv", index=False, lineterminator="\n")
    g = maker[(maker.match == "matched") & (maker.role == "makes or changes it") & maker.same_unit]
    for c in ("scientist_is", "being_is", "subject", "mode", "type", "keeps_or_uses_it", "position", "success", "agency", "acts_have_units", "instigated_by_another"):
        print(c, dict(Counter(g.drop_duplicates(pair)[c])))
    print("made_it but not really changed:", maker[maker.role != "makes or changes it"][["imdb_id", "title", "scientist_name", "being_name", "match"]].drop_duplicates().to_string())
    print("not in same unit:", len(maker[~maker.same_unit]))


if __name__ == "__main__":
    main()
