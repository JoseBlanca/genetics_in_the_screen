"""R003: the counts. Reads cases.csv and cases_wide.csv; writes prevalence.csv (a row per field, sample and problem), cross.csv
(harm x violation) and prints them. 95% intervals: Wilson for a share, Newcombe for a difference. Unweighted, one work one vote.
Run: uv run runs/explore/why_research_negative/tables.py"""
import csv
from math import sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIELDS = ("medical", "psychological", "psychiatric", "genetic")
VALUES = ("negative", "mixed", "neutral", "positive")
PROBLEMS = ("harm_subject", "harm_death", "harm_unforeseen", "harm_sought", "harm_later", "harm_wide", "harm_researcher", "harm_made", "harm_animal", "failed",
    "violated", "forced", "misled", "nobody_asked", "liberty", "used_as_tool", "concealed", "knowledge_at_cost", "wrong_by_story",
    "w_any", "w_shown", "w_only_voiced", "w_rejected", "w_used", "w_flawed", "w_out_of_hand", "w_power", "w_tools", "w_hidden", "w_order", "w_animals", "w_care_denied", "w_other",
    "harm_any", "no_valid_consent", "harm_or_violation", "harm_and_violation", "benefit", "self_experiment", "know")
NOT_ASKED = {("genetic", "w_animals"), ("genetic", "w_care_denied")}  # warnings E and F came after the genetics works were coded


def read(name):
    with (HERE / name).open(encoding="utf-8") as h:
        rows = [r for r in csv.DictReader(h) if r["no_act"] == "no"]
    yes = lambda b: "yes" if b else "no"
    for r in rows:
        r["harm_any"] = yes("yes" in (r["harm_subject"], r["harm_later"], r["harm_made"], r["harm_researcher"]))
        r["no_valid_consent"] = yes("yes" in (r["violated"], r["nobody_asked"]))
        r["harm_or_violation"] = yes("yes" in (r["harm_any"], r["violated"]))
        r["harm_and_violation"] = yes(r["harm_any"] == r["violated"] == "yes")
    return rows


def wilson(k, n, z=1.96):
    if not n:
        return "-", "-", "-"
    p, d = k / n, 1 + z * z / n
    m, h = (p + z * z / (2 * n)) / d, z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, m - h, m + h


def newcombe(a, n, b, m):
    if not (n and m):
        return "-", "-", "-"
    (p, pl, pu), (q, ql, qu) = wilson(a, n), wilson(b, m)
    return p - q, p - q - sqrt((p - pl) ** 2 + (qu - q) ** 2), p - q + sqrt((pu - p) ** 2 + (q - ql) ** 2)


def pct(x):
    return x if x == "-" else round(100 * x)


def summarise(rows, problem):
    neg = lambda rs: sum(r["portrayal"] == "negative" for r in rs)
    has, lacks = [r for r in rows if r[problem] == "yes"], [r for r in rows if r[problem] != "yes"]
    n_neg = neg(rows)
    return {"works": len(rows), "with": len(has), **dict(zip(("pct", "low", "high"), map(pct, wilson(len(has), len(rows))), strict=True)),
        "negative_works": n_neg, "negative_with": neg(has), **dict(zip(("pct_of_negative", "low_neg", "high_neg"), map(pct, wilson(neg(has), n_neg)), strict=True)),
        "pct_negative_with": pct(wilson(neg(has), len(has))[0]), "without": len(lacks), "negative_without": neg(lacks), "pct_negative_without": pct(wilson(neg(lacks), len(lacks))[0]),
        **dict(zip(("difference", "diff_low", "diff_high"), map(pct, newcombe(neg(has), len(has), neg(lacks), len(lacks))), strict=True))}


def write(name, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)


def main():
    main_rows, wide = read("cases.csv"), read("cases_wide.csv")
    samples = {"all": main_rows, "films_only": [r for r in main_rows if r["medium"] == "film"], "single_field": [r for r in main_rows if sum(x["imdb_id"] == r["imdb_id"] for x in main_rows) == 1],
        "paired_285": [r for r in main_rows if r["paired"] == "yes"], "either_coder_acts": [r for r in wide if r["field"] == "genetic"]}
    out = []
    for sample, rows in samples.items():
        for f in FIELDS:
            here = [r for r in rows if r["field"] == f]
            if here:
                out += [{"sample": sample, "field": f, "problem": p, **(summarise(here, p) if (f, p) not in NOT_ASKED else dict.fromkeys(summarise(here, p), "not_asked"))} for p in PROBLEMS]
    write("prevalence.csv", out)
    for sample in samples:
        print(f"\n== {sample}: with/works (%) | among negative | negative with vs without, difference (95%)")
        for r in (r for r in out if r["sample"] == sample):
            if sample == "all" or r["problem"] in ("harm_subject", "harm_later", "violated", "used_as_tool", "concealed", "knowledge_at_cost", "harm_or_violation"):
                print(f'{r["field"][:7]:8}{r["problem"]:19}{r["with"]}/{r["works"]} ({r["pct"]}%, {r["low"]}-{r["high"]}) | {r["negative_with"]}/{r["negative_works"]} ({r["pct_of_negative"]}%) | {r["pct_negative_with"]}% vs {r["pct_negative_without"]}% ({r["negative_without"]}/{r["without"]}) {r["difference"]} ({r["diff_low"]} to {r["diff_high"]})')
    cross = []
    for f in FIELDS:
        here = [r for r in main_rows if r["field"] == f]
        for title, a, b in (("harm to subjects x violation", "harm_subject", "violated"), ("any harm x violation", "harm_any", "violated"), ("any harm x wrong by the story", "harm_any", "wrong_by_story")):
            for x in ("yes", "no"):
                for y in ("yes", "no"):
                    c = [r["portrayal"] for r in here if (r[a], r[b]) == (x, y)]
                    cross.append({"field": f, "table": title, a.split("_")[0]: x, "second": y, "works": len(c), **{v: c.count(v) for v in VALUES}})
        for k in ("harm_status", "consent_status", "costly_acts_aim"):
            for v in sorted({r[k] for r in here}):
                c = [r["portrayal"] for r in here if r[k] == v]
                cross.append({"field": f, "table": k, "harm": v, "second": "-", "works": len(c), **{p: c.count(p) for p in VALUES}})
    write("cross.csv", cross)
    print()
    for r in cross: print(*r.values(), sep=" | ")


if __name__ == "__main__":
    main()
