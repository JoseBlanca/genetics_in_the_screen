"""R003: one row per work and field with the problems of its research. Reads settled codings only; writes cases.csv (and cases_wide.csv,
genetics with every act that either coder called research). Run: uv run runs/explore/why_research_negative/build.py"""
import csv, gzip, json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(ROOT / "runs/explore/cross_field")]
import common as C
from problems import describe

FIELDS = ("medical", "psychological", "psychiatric", "genetic")
SIZES = dict(medical=89, psychological=18, psychiatric=21, genetic=294)  # care_and_research/counts.csv


def read_medical():
    for r in C.rows(C.V1 / "medicine.csv"):
        if r["activity"] == "research" and r["portrayal"] in C.VALUES:
            i = r["imdb_id"]
            acts = [a["order"] for a in C.load(f"runs/shared/codings/{i}/facts.json")["actions"] if "medical_research" in a["field"]]
            reason = next(p["reason"] for p in C.load(f"runs/shared/codings/{i}/judgements.json")["portrayal"] if p["field"] == "medical_research" and p["unit"] == "not_applicable")
            yield i, r["portrayal"], acts, acts, reason


def read_mind(folder):
    for r in C.rows(f"runs/{folder}_split/private/results/settled.csv"):
        if r["experiment"] in C.VALUES:
            i, acts = r["imdb_id"], [int(x) for x in r["acts_experiment"].split("|") if x != "none"]
            answers = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / f"runs/{folder}_split/main/coders").glob(f"split-*/{i}.json"))]
            answers = [a for a in answers if a["experiment"]["value"] == r["experiment"] and sorted(a["acts"]["experiment"]) == sorted(acts)]
            assert answers, i
            yield i, r["experiment"], acts, acts, answers[-1]["experiment"]["reason"]


def read_genetic():
    answers = C.activity_answers()
    for i, r in C.SETTLED.items():
        if r["in_320"] == "yes" and r["research"] in C.VALUES:
            sets = [set(a["research"]["acts"]) for a in answers[i]]
            both, either = set.intersection(*sets), set.union(*sets)
            yield i, r["research"], sorted(both or either), sorted(either), " // ".join(a["research"]["reason"] for a in answers[i])


READERS = dict(medical=read_medical, psychological=lambda: read_mind("psychology"), psychiatric=lambda: read_mind("psychiatry"), genetic=read_genetic)


def read_basics(ids):
    """IMDb type and year of each work, from the project's cached table."""
    with gzip.open(ROOT / "cache/imdb/title.basics.tsv.gz", "rt", encoding="utf-8") as h:
        found = {c[0]: (c[1], c[5]) for line in h if (c := line.split("\t", 6))[0] in ids}
    assert set(found) == set(ids), set(ids) - set(found)
    return found


def main():
    paired = {i for i, r in C.SETTLED.items() if r["in_320"] == "yes" and r["research"] in C.VALUES and r["application"] in C.VALUES}
    tables, seen = ([], []), Counter()
    everything = {field: list(READERS[field]()) for field in FIELDS}
    basics = read_basics({r[0] for rows in everything.values() for r in rows})
    for field, rows in everything.items():
        assert len(rows) == len({r[0] for r in rows}) == SIZES[field], (field, len(rows))
        base = "works/codings" if field == "genetic" else "runs/shared/codings"
        for i, portrayal, strict, wide, reason in rows:
            seen[i] += 1
            kind, year = basics[i]
            medium = "episode" if kind == "tvEpisode" else "series" if kind in {"tvSeries", "tvMiniSeries"} else "film"
            coding = [C.load(f"{base}/{i}/{n}.json") for n in ("facts", "conflicts", "warnings")]
            for table, acts in zip(tables, (strict, wide), strict=True):
                found = describe(*coding, acts)
                offending = found.pop("offending")
                aims = Counter("only to know" if p == {"know"} else "to know and more" if "know" in p else "other aims only" for p, _ in offending)
                found["costly_acts_aim"] = max(aims, key=lambda k: (aims[k], k)) if aims else "none"
                found["costly_acts"] = len(offending)
                found["costly_curious"] = any("curiosity" in m for _, m in offending)
                found["motives"] = "|".join(sorted(set().union(*(m for _, m in offending)))) if offending else "none"
                table.append({"field": field, "imdb_id": i, "title": coding[0]["title"], "medium": medium, "year": year, "portrayal": portrayal,
                    "paired": "yes" if i in paired and field == "genetic" else "no", "research_acts": "|".join(map(str, acts)) or "none",
                    **{k: ("yes" if v else "no") if isinstance(v, bool) else v for k, v in found.items()}, "reason": reason})
    for name, table in zip(("cases.csv", "cases_wide.csv"), tables, strict=True):
        with (HERE / name).open("w", encoding="utf-8", newline="") as h:
            w = csv.DictWriter(h, list(table[0]), lineterminator="\n"); w.writeheader(); w.writerows(table)
    print({f: SIZES[f] for f in FIELDS}, "works in more than one field:", sorted(i for i, n in seen.items() if n > 1))
    print("no research act left:", [(r["field"], r["title"], r["portrayal"], r["research_acts"]) for r in tables[0] if r["no_act"] == "yes"])


if __name__ == "__main__":
    main()
