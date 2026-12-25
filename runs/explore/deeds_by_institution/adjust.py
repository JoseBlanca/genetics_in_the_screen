"""How much of the gap between creators and the rest is left inside the same employer, cost and aim.

Each case weighs 1 / its work's cases with the same deed. Direct standardisation: the other deed's shares inside
each stratum, averaged with the creators' own mix of strata; strata with no case of the other deed are left out
of both sides, and their weight is printed.
Run: uv run runs/explore/deeds_by_institution/adjust.py
"""

import pandas as pd

from cross import count_shares, read_cases


def compare(cases: pd.DataFrame, other: str, by: list[str], verdict: str) -> dict[str, object]:
    d = cases[cases["deed"].isin(["create", other]) & (cases[verdict] != "not_applicable")].copy()
    d["w"] = 1 / d.groupby(["imdb_id", "deed"])["participant"].transform("size")
    d["s"] = d[by].agg("|".join, axis=1) if by else "all"
    w = d.pivot_table(index="s", columns="deed", values="w", aggfunc="sum").fillna(0)
    ok = w[(w["create"] > 0) & (w[other] > 0)]
    mix = ok["create"] / ok["create"].sum()
    out: dict[str, object] = {"same": "+".join(by) or "nothing", "strata": len(ok), "creators covered %": round(100 * ok["create"].sum() / w["create"].sum())}
    for f in ("villain", "hero"):
        d["y"] = d["w"] * (d[verdict] == f)
        rate = d.pivot_table(index="s", columns="deed", values="y", aggfunc="sum").reindex(ok.index).fillna(0) / ok
        a, b = 100 * (mix * rate["create"]).sum(), 100 * (mix * rate[other]).sum()
        out |= {f"create {f}": round(a, 1), f"{other} {f}": round(b, 1), f"gap {f}": round(a - b, 1)}
    return out


if __name__ == "__main__":
    pd.set_option("display.width", 220, "display.max_columns", 20, "display.max_colwidth", 60, "display.max_rows", 99)
    c = read_cases()
    judged = c[c.framing != "not_applicable"]
    print("mix of employers by deed, one vote per work")
    print((100 * pd.crosstab([judged.deed, judged.imdb_id], judged.group, normalize="index").groupby("deed").mean()).round())
    for verdict in ("framing", "framing_end"):
        for other in ("alter", "observe"):
            rows = [compare(c, other, by, verdict) for by in ([], ["group"], ["affiliation"], ["cost"], ["aim"], ["cost", "aim"], ["group", "cost"], ["group", "aim"], ["group", "cost", "aim"])]
            print(verdict, other); print(pd.DataFrame(rows).to_string(index=False))
    print("no cost:"); print(count_shares(c[c.cost == "nothing"], ["deed", "group"]).to_string(index=False))
    print("university, creators by cost and by aim")
    a = c[c.group == "knowledge"]
    for by in (["affiliation", "deed", "cost"], ["group", "deed", "aim"]):
        print(count_shares(a[a.deed == "create"], by).to_string(index=False))
    h = c[(c.aim == "heal_or_protect")]
    for by in (["group", "cost"], ["group", "deed"]):
        print(count_shares(h, by).to_string(index=False))
    corp = h[h.affiliation == "corporation"]
    for by in (["affiliation", "cost"], ["affiliation", "deed"], ["affiliation", "position"]):
        print(count_shares(corp, by).to_string(index=False))
    print("healers in firms, last verdict"); print(count_shares(h, ["affiliation"], "framing_end").to_string(index=False))
    titles = pd.read_csv("results/why_they_fear_us/v1/inputs/codings/works.csv", dtype=str, keep_default_na=False).set_index("imdb_id").title
    show = ["title", "name", "deed", "cost", "position", "purposes", "framing", "framing_end"]
    print(corp.assign(title=corp.imdb_id.map(titles)).sort_values("framing")[show].to_string(index=False))
    uni = a[(a.affiliation == "academia") & (a.deed == "create")]
    print(uni.assign(title=uni.imdb_id.map(titles)).sort_values("framing")[show].to_string(index=False))
