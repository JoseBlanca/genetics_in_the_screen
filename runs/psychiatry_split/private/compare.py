"""Further cuts of the psychiatry split, and its comparison with the common-rule round (48 of the same works).
Reads results/settled.csv, runs/portrayals/private/results/psych_units.csv and field_works.csv (clinical medicine, medical research).
Prints everything and writes results/compare48.csv. Run after results.py:
uv run runs/psychiatry_split/private/compare.py > runs/psychiatry_split/private/results/compare.txt"""

import csv
import re
from collections import Counter

from results import OUT, RANK, ROOT, VALUES, describe, write
from check import KINDS  # results.py puts its folder on the path

# Works whose only acts for other ends hold, assess or judge a patient shown or held to be dangerous. Read by the session
# from the acts, one reader who had already seen the portrayals. tt9249086 and tt0684908 were added after the code review
# (an innocent woman held as dangerous, as the hero of tt11405300 is). Red Dragon and The Inventor are left out: the first
# also questions the prisoner under a drug; in the second a village gets rid of a man on a mere "might".
GUARDING = {"tt0056428", "tt0067601", "tt0095689", "tt0143826", "tt8806104", "tt13279628", "tt2069189", "tt11405300", "tt11833724", "tt9249086", "tt0684908"}


def read_rows(path):
    with path.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main():
    split = {r["imdb_id"]: r for r in read_rows(OUT / "settled.csv")}
    assert not any(r[k] == "cannot_tell" for r in split.values() for k in KINDS), "decide first how cannot_tell is counted here"
    ends = [i for i in split if split[i]["other_ends"] != "not_shown"]
    assert GUARDING <= set(ends)
    print(*describe("other ends, only guarding the dangerous", [split[i]["other_ends"] for i in ends if i in GUARDING]), sep=" | ")
    print(*describe("other ends, the rest", [split[i]["other_ends"] for i in ends if i not in GUARDING]), sep=" | ")
    fields = read_rows(ROOT / "runs/explore/cross_field/field_works.csv")
    for field in ("medical", "medical_research"):
        print(*describe(field, [r["portrayal"] for r in fields if r["field"] == field and r["drawn"] == "yes"]), sep=" | ")
    whole = [i for i in split if split[i]["psychiatry_before"] == "negative"]
    with_care = [i for i in whole if split[i]["care"] != "not_shown"]
    power = [i for i in with_care if split[i]["care"] != "negative" and any(split[i][k] == "negative" for k in KINDS[1:])]
    print("negative as a whole:", len(whole), "| show care:", len(with_care), "| care negative:", sum(split[i]["care"] == "negative" for i in with_care), "| care not negative and another kind negative:", len(power), "| no care:", len(whole) - len(with_care))
    common = {r["unit"].split("-")[0]: r for r in read_rows(ROOT / "runs/portrayals/private/results/psych_units.csv")}
    assert len(common) == 48 and set(common) <= set(split)
    rows = []
    for i in sorted(common):
        kinds = [split[i][k] for k in KINDS if split[i][k] != "not_shown"]
        value = common[i]["common"]
        inside = min(RANK[k] for k in kinds) <= RANK[value] <= max(RANK[k] for k in kinds)
        rows.append((i, split[i]["title"], split[i]["psychiatry_before"], value, common[i]["against_will"], *(split[i][k] for k in KINDS), len(kinds), "yes" if inside else "no"))
    write("compare48.csv", ("imdb_id", "title", "before", "common_rule", "against_will", *KINDS, "n_kinds", "common_within_kinds"), rows)
    exact = sum(r[3] in r[5:9] for r in rows)
    print("48 works, mixed and neutral as one level: common value within the range of the kinds:", sum(r[-1] == "yes" for r in rows), "| of those with one kind:", sum(r[-1] == "yes" for r in rows if r[-2] == 1), "of", sum(r[-2] == 1 for r in rows), "| common value exactly that of some kind:", exact)
    for value in VALUES:
        ids = [i for i in common if common[i]["common"] == value]
        print(f"common rule {value}: {len(ids)};", "; ".join(f"{k} {dict(Counter(split[i][k] for i in ids if split[i][k] != 'not_shown'))}" for k in KINDS))
    form = set(re.findall(r"tt\d+", (ROOT / "runs/portrayals/private/human_key.json").read_text(encoding="utf-8")))
    print("changed by the common rule (works of the human form not named):")
    for i in sorted(common):
        if common[i]["common"] != split[i]["psychiatry_before"]:
            print("  ", "(a work of the form)" if i in form else f"{split[i]['title']} ({split[i]['year']}, {i})", split[i]["psychiatry_before"], "->", common[i]["common"], common[i]["against_will"], [split[i][k] for k in KINDS])
    for a, b in (("care", "imposed_care"), ("care", "other_ends")):
        worse = [i for i in split if "not_shown" not in (split[i][a], split[i][b]) and RANK[split[i][a]] < RANK[split[i][b]]]
        print(f"{a} worse than {b}: {len(worse)}, works of the form not named: {sum(i in form for i in worse)};", [split[i]["title"] for i in worse if i not in form])


if __name__ == "__main__":
    main()
