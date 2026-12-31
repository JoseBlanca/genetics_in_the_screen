"""R013: put the settled verdicts beside the frozen readings, only where they judge the same act in the same conflict.

COMPARABLE is typed by hand after reading the acts of each work: party -> order of the coded act that is this party's
own move in the conflict that was read, or None and the reason. Verdicts are read from the codings, never typed.
Writes verdict_links.csv and prints the counts. Run after readings.py.
"""

import hashlib
import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
ROOT = HERE.parents[2]

COMPARABLE = {
    (1, "scientist"): (63, "raises Bloom shut away, to be controlled"),
    (1, "being"): (67, "Bloom leaves her makers"),
    (3, "scientist"): (13, "Rasmus used as the source of the cure; coded with Apollon and the doctor as agents too"),
    (3, "being"): (None, "his escape is coded as an act of his friends"),
    (5, "scientist"): (2, "exposes the swimmers"),
    (5, "being"): (None, "the attack on Marin and the swim to the sea come after, and are coded as instinct"),
    (6, "scientist"): (2, "keeps and uses him for the experiment; coded with the institute as agent too"),
    (6, "being"): (10, "says that she should not have made him"),
    (9, "scientist"): (5, "uses the controlled apes"),
    (9, "being"): (None, "they are freed by others"),
    (11, "scientist"): (None, "the order to stay in bed is not coded"),
    (11, "being"): (None, "the plea is not coded"),
    (12, "scientist"): (None, "what is judged is that he made the clone, not that he wants him undone"),
    (12, "being"): (14, "raises the army that his maker wants to stop"),
    (13, "scientist"): (11, "holds Teddy and Molly for the ark"),
    (13, "being"): (15, "arrests Kane"),
    (14, "scientist"): (4, "tries to remove the duplicate; coded with George as agent too"),
    (14, "being"): (None, "his giving way is towards George, not Orwell"),
    (17, "scientist"): (None, "what is judged is the making; the hunt for the escaped subject is not coded"),
    (17, "being"): (None, "what is judged is his claim to be human, made to Weiss"),
    (20, "scientist"): (14, "kills the Daleks sent against him"),
    (20, "being"): (None, "the order to kill Davros is not coded as an act of its own"),
    (21, "scientist"): (94, "shoots Jones to cut his hold on Max"),
    (21, "being"): (91, "holds Liz and Heath to work for him"),
    (22, "scientist"): (2, "raises the children at the Creche"),
    (22, "being"): (None, "the children do no coded act against him"),
}
SIGNS = ["perspective", "suffering", "R1", "breaks", "escaped"]


def main() -> None:
    for line in (HERE / "frozen_readings.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split()
        if hashlib.sha256((HERE / name).read_bytes()).hexdigest() != digest:
            raise SystemExit(f"{name} changed after it was frozen")
    readings = pd.read_csv(HERE / "readings.csv")
    beings = pd.read_csv(ROOT / "runs/beings/results/main/beings_first_coding.csv", keep_default_na=False)
    if set(COMPARABLE) != set(zip(readings["n"], readings["party"], strict=True)):
        raise SystemExit("the links do not match the readings")

    rows = []
    for reading in readings.itertuples():
        folder = ROOT / "works/codings" / reading.imdb_id
        facts = json.loads((folder / "facts.json").read_text(encoding="utf-8"))
        judged = json.loads((folder / "judgements.json").read_text(encoding="utf-8"))["judgements"]
        order, why = COMPARABLE[reading.n, reading.party]
        verdict = "missing"
        if order is not None:
            act = next(a for a in facts["actions"] if a["order"] == order)
            if reading.code not in act["agents"]:
                raise SystemExit(f"{reading.imdb_id} act {order}: {reading.code} is not an agent")
            verdicts = {j["value"] for j in judged if j["element"] == "action" and j["ref"] == order}
            if len(verdicts) != 1:
                raise SystemExit(f"{reading.imdb_id} act {order}: verdicts {verdicts}")
            verdict = verdicts.pop()
        signs = [""] * len(SIGNS)
        if reading.party == "being":
            match = beings[(beings["imdb_id"] == reading.imdb_id) & (beings["being"] == reading.code)]
            if len(match) != 1:
                raise SystemExit(f"{reading.imdb_id} {reading.code}: {len(match)} rows of the being coding")
            signs = [match.iloc[0][sign] for sign in SIGNS]
        rows.append([reading.n, reading.imdb_id, reading.party, reading.name, reading.overall, reading.strength,
                     "" if order is None else order, why, verdict, *signs])
    links = pd.DataFrame(rows, columns=["n", "imdb_id", "party", "name", "sympathy", "strength", "act", "act_or_reason",
                                        "verdict_on_the_act", *SIGNS])
    links.to_csv(HERE / "verdict_links.csv", index=False, lineterminator="\n")

    pairs = pd.read_csv(HERE / "eligibility.csv")
    print("Pairs examined by answer:", pairs["conflict"].value_counts().to_dict())
    works = pairs.groupby("n")["conflict"].agg(set)
    print("Works without a conflict:", works[~works.map(lambda s: "yes" in s)].map(lambda s: " + ".join(sorted(s))).value_counts().to_dict())
    drawn = pairs.merge(beings[["imdb_id", "being", *SIGNS]], on=["imdb_id", "being"], how="left", validate="many_to_one")
    for name, group in (("first pair drawn, 24 works", drawn.groupby("n").head(1)), ("with a conflict", drawn[drawn["conflict"] == "yes"])):
        print(f"Mix, {name}:", {sign: group[sign].value_counts(dropna=False).to_dict() for sign in ("breaks", "escaped", "R1")})
    print("Orders:", pairs["orders"].value_counts().to_dict())
    for party, group in links.groupby("party", sort=False):
        print(f"\n{party}, n={len(group)}\n", pd.crosstab(group["sympathy"], group["verdict_on_the_act"]))
        print("strength", pd.crosstab(group["sympathy"], group["strength"]).to_dict("index"))
    print("viewing", readings.groupby("party")["viewing"].value_counts().to_dict())
    print("no rival", readings[readings["rival"].isna() | (readings["rival"] == "none")]["party"].value_counts().to_dict())
    for sign in SIGNS:
        print(pd.crosstab(links.loc[links.party == "being", sign], links["sympathy"]))


if __name__ == "__main__":
    main()
