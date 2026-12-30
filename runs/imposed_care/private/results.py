"""The pilot on imposed care, as fixed in plan.md: agreement on the facts, effect of the definition, view by stance. Run: uv run runs/imposed_care/private/results.py"""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent / "pilot"
BASE = {"refused", "pressed", "tricked_in", "not_told"}
DEFS = {"psychiatry narrow": (BASE, False), "psychiatry wide": (BASE | {"deceived_within"}, False), "psychology": (BASE | {"deceived_within"}, True), "common": (BASE | {"deceived_within"}, False)}
SLOTS = ("stance", "imposed_by", "serves", "confined", "by_whom", "patient_outcome", "others_harmed")


def read(kind, c):
    return {(p.stem, a["order"]): a for p in RUN.glob(f"coders/{kind}-b*-c{c}/tt*.json") for a in json.loads(p.read_text(encoding="utf-8"))["acts"]}


def imposed(a, name):
    stances, impostor = DEFS[name]
    return bool(stances & set(a["stance"])) or impostor and a["by_whom"] == "impostor_means_to_help"


def main():
    with (HERE / "pilot_works.csv").open(encoding="utf-8") as h:
        work = {r["imdb_id"]: r for r in csv.DictReader(h)}
    f, v = [read("facts", c) for c in "12"], [read("view", c) for c in "12"]
    assert f[0].keys() == f[1].keys() == v[0].keys() == v[1].keys() and {i for i, _ in f[0]} == set(work)
    keys = sorted(f[0])
    of = {"both": keys} | {x: [k for k in keys if work[k[0]]["field"] == x] for x in ("psychiatry", "psychology")}
    print("AGREEMENT, acts")
    for name, ks in of.items():
        print(" ", name, len(ks), "main stance", sum(f[0][k]["stance"][0] == f[1][k]["stance"][0] for k in ks), {s: sum((set(f[0][k][s]) if isinstance(f[0][k][s], list) else f[0][k][s]) == (set(f[1][k][s]) if isinstance(f[1][k][s], list) else f[1][k][s]) for k in ks) for s in SLOTS}, "| view", sum(v[0][k]["value"] == v[1][k]["value"] for k in ks))
    print("  stance confusions", Counter(tuple(sorted((f[0][k]["stance"][0], f[1][k]["stance"][0]))) for k in keys if f[0][k]["stance"][0] != f[1][k]["stance"][0]).most_common())
    print("DEFINITIONS, acts that serve the patient")
    for c in (0, 1):
        for name, ks in of.items():
            s = [k for k in ks if "patient" in f[c][k]["serves"]]
            n = {d: sum(imposed(f[c][k], d) for k in s) for d in DEFS}
            moved = sum(len({imposed(f[c][k], d) for d in DEFS}) > 1 for k in s)
            print(f"  coder {c + 1}", name, len(s), n, "definitions differ in", moved)
    for d in DEFS:
        s = [k for k in keys if "patient" in f[0][k]["serves"] and "patient" in f[1][k]["serves"]]
        print("  both coders alike on imposed,", d, sum(imposed(f[0][k], d) == imposed(f[1][k], d) for k in s), "of", len(s))
    print("OLD SORTING against the new facts, common definition; acts sorted before as care or imposed care that serve the patient")
    old = defaultdict(set)
    for field in ("psychiatry", "psychology"):
        with (HERE.parents[1] / f"{field}_split/private/results/settled.csv").open(encoding="utf-8") as h:
            for r in csv.DictReader(h):
                if r["imdb_id"] in work and work[r["imdb_id"]]["field"] == field:
                    for kind in ("care", "imposed_care"):
                        for o in [] if r[f"acts_{kind}"] == "none" else r[f"acts_{kind}"].split("|"):
                            old[r["imdb_id"], int(o)].add(kind)
    moved = []
    for c in (0, 1):
        s = [k for k in keys if k in old and "patient" in f[c][k]["serves"]]
        moved.append({k for k in s if ("imposed_care" in old[k]) != imposed(f[c][k], "common")})
        print(f"  coder {c + 1}", len(moved[c]), "of", len(s), "change:", sum("imposed_care" in old[k] for k in moved[c]), "no longer imposed,", sum("imposed_care" not in old[k] for k in moved[c]), "newly imposed")
    print("  the same for both coders", len(moved[0] & moved[1]))
    print("VIEW BY MAIN STANCE (number of works, then ACTS by view, where both coders give the stance and the view; not one vote per work)")
    g = defaultdict(lambda: defaultdict(list))
    for k in keys:
        if f[0][k]["stance"][0] == f[1][k]["stance"][0] and v[0][k]["value"] == v[1][k]["value"]:
            g[f[0][k]["stance"][0]][work[k[0]]["field"]].append((k[0], v[0][k]["value"]))
    for s, x in sorted(g.items()):
        print(" ", s, {fl: (len({i for i, _ in z}), dict(Counter(q for _, q in z))) for fl, z in x.items()})
    print("DIFFERENCES IN STANCE")
    for k in keys:
        if f[0][k]["stance"] != f[1][k]["stance"]:
            print(" ", work[k[0]]["title"], k[1], f[0][k]["stance"], f[1][k]["stance"], "|", f[0][k]["evidence"][:140], "||", f[1][k]["evidence"][:140])


if __name__ == "__main__":
    main()
