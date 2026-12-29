"""The second validation of the being sheets: agreement, missing answers, recognition derived from the six signs in six ways fixed beforehand (design.md), and what the settled coding missed.
Written before the second coders' answers were seen. Run: uv run runs/beings/private/agree_v2.py -> results/val2/"""
import json
import random
from collections import Counter
from pathlib import Path

import pandas as pd
from agree import kappa
from check_v2 import EVENT_LISTS, EVENT_SHEET, HAPPENED, NA, NS, SIGNS, STANDING

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "results/val2"
SEED, DRAWS = 20261231, 2000
VERDICT = {"approved": 1, "condemned": 0}


def read(sheet):
    """(coder) -> {(work, being): answers}"""
    out = {}
    for folder in sorted((HERE.parent / "val2/agents").glob(f"{sheet}-*")):
        for path in (folder / "answers").glob(f"*.{sheet}.json"):
            w = json.loads(path.read_text(encoding="utf-8"))
            for b in w["beings"]:
                out.setdefault(folder.name[-2:], {})[w["imdb_id"], b["id"]] = {k: "|".join(sorted(v)) if isinstance(v, list) else v for k, v in b.items()}
    return out


def recognise(b):
    """The six definitions fixed in design.md: yes, no or unknown (R6: a share or unknown)."""
    def any_of(signs):
        said = [b[s] for s in signs]
        return "yes" if "yes" in said else "no" if "no" in said else "unknown"
    n_yes, n_no = (sum(b[s] == x for s in SIGNS) for x in ("yes", "no"))
    return {"R1 any sign": any_of(SIGNS), "R2 two signs": "yes" if n_yes > 1 else "no" if n_no else "unknown", "R3 majority": "yes" if n_yes > n_no else "no" if n_no else "unknown",
            "R4 without loss and welfare": any_of(SIGNS[:4]), "R5 inner life": any_of(("perspective", "suffering")), "R6 score": n_yes / (n_yes + n_no) if n_yes + n_no > 1 else "unknown"}


def compare(name, pairs):
    same, k = kappa(pairs)
    asked = [x for p in pairs for x in p if x != NA]
    return {"question": name, "beings": len(pairs), "same": same, "kappa": k, "not_shown": sum(x in {NS, "unknown"} for x in asked) / max(1, len(asked)), "answers": str(dict(Counter(x for p in pairs for x in p).most_common()))}


def make_link(regard, events):
    """Breaking away approved, of approved or condemned, in the recognised less in the not recognised; each work one vote; an interval that redraws works."""
    rows = []
    for (cs, s) in regard.items():
        for (ce, e) in events.items():
            rows += [(k[0], s[k], VERDICT[e[k]["judge_breaking_away"]]) for k in s if k in e and e[k]["applies"] == "yes" and s[k] in {"yes", "no"} and e[k]["judge_breaking_away"] in VERDICT]
    if not rows:
        return {}
    t = pd.DataFrame(rows, columns=["work", "regard", "approved"])

    def gap(frame):
        shares = frame.groupby(["regard", "work"]).approved.mean().groupby("regard").mean()
        return shares.get("yes", float("nan")) - shares.get("no", float("nan"))
    by_work, rng = {w: g for w, g in t.groupby("work")}, random.Random(SEED)
    works = sorted(by_work)
    drawn = pd.Series([gap(pd.concat([by_work[w] for w in rng.choices(works, k=len(works))])) for _ in range(DRAWS)]).dropna()
    n = t.groupby("regard").size() / len(regard) / len(events)
    return {"beings_recognised": n.get("yes", 0), "beings_not": n.get("no", 0), "works": len(works), "difference": gap(t), "low": drawn.quantile(0.025), "high": drawn.quantile(0.975), "draws_with_both": len(drawn) / DRAWS}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    works = json.loads((HERE / "val2_works.json").read_text(encoding="utf-8"))
    said = {sheet: read(sheet) for sheet in ("standing", "events")}
    rows, differ = [], []
    for sheet, fields in (("standing", [*STANDING, "appears_as"]), ("events", [*EVENT_SHEET, *EVENT_LISTS])):
        a, b = said[sheet]["c1"], said[sheet]["c2"]
        both = [k for k in a if a[k]["applies"] == b[k]["applies"] == "yes"]
        print(sheet, len(a), "beings; not made or changed:", [k for k in a if k not in both])
        for part, of_part in (("all", both), ("old", [k for k in both if works[k[0]]["why"] == "old"]), ("new", [k for k in both if works[k[0]]["why"] != "old"])):
            for f in fields:
                rows.append({"sheet": sheet, "works": part} | compare(f, [(a[k][f], b[k][f]) for k in of_part]))
        differ += [{"sheet": sheet, "imdb_id": k[0], "being": k[1], "question": f, "first": a[k][f], "second": b[k][f]} for k in both for f in fields if a[k][f] != b[k][f]]
    pd.DataFrame(rows).to_csv(OUT / "agreement.csv", index=False, lineterminator="\n", float_format="%.3f")
    pd.DataFrame(differ).to_csv(OUT / "disagreements.csv", index=False, lineterminator="\n")
    with pd.option_context("display.width", 250, "display.max_colwidth", 110, "display.max_rows", 200):
        print(pd.DataFrame(rows).query("works == 'all'").round(2).to_string(index=False))
    # recognition from the signs
    st = said["standing"]
    marks = {c: {k: recognise(b) for k, b in x.items() if b["applies"] == "yes"} for c, x in st.items()}
    both = [k for k in marks["c1"] if k in marks["c2"]]
    table, against = [], []
    for name in marks["c1"][both[0]]:
        pairs = [(marks["c1"][k][name], marks["c2"][k][name]) for k in both]
        if name == "R6 score":
            known = pd.DataFrame([p for p in pairs if "unknown" not in p], columns=["a", "b"]).astype(float)
            table.append({"definition": name, "beings_known_twice": len(known), "correlation": known.a.corr(known.b), "mean": known.stack().mean()})
            continue
        regard = {c: {k: m[name] for k, m in x.items()} for c, x in marks.items()}
        table.append({"definition": name} | {k: v for k, v in compare(name, pairs).items() if k in {"same", "kappa", "answers"}} | make_link(regard, said["events"]))
        for c in marks:
            against += [{"definition": name, "derived": marks[c][k][name], "by_the_work": st[c][k]["by_the_work"], "told": st[c][k]["told"]} for k in marks[c]]
    words = {c: {k: {"somebody": "yes", "something": "no"}.get(b["by_the_work"], "unknown") for k, b in x.items() if b["applies"] == "yes"} for c, x in st.items()}
    table.append({"definition": "the coder's overall judgement", **{k: v for k, v in compare("", [(words["c1"][k], words["c2"][k]) for k in both]).items() if k in {"same", "kappa", "answers"}}} | make_link(words, said["events"]))
    not_danger = {c: {k: "unknown" if v == "no" and st[c][k]["appears_as"] == "danger" else v for k, v in x.items()} for c, x in words.items()}
    table.append({"definition": "overall, without those that appear only as a danger"} | make_link(not_danger, said["events"]))
    pd.DataFrame(table).to_csv(OUT / "recognition.csv", index=False, lineterminator="\n", float_format="%.3f")
    print(pd.DataFrame(table).round(2).to_string(index=False))
    t = pd.DataFrame(against)
    t.groupby(["definition", "derived", "by_the_work"]).size().unstack(fill_value=0).to_csv(OUT / "recognition_against_judgement.csv", lineterminator="\n")
    print(t[t.definition == "R1 any sign"].groupby(["derived", "by_the_work"]).size().unstack(fill_value=0), t[t.definition == "R1 any sign"].groupby(["told", "by_the_work"]).size().unstack(fill_value=0), sep="\n")
    signs = pd.DataFrame([{s: b[s] for s in SIGNS} | {"by_the_work": b["by_the_work"]} for x in st.values() for b in x.values() if b["applies"] == "yes"])
    print(pd.DataFrame({s: signs[s].value_counts() for s in SIGNS}).fillna(0).astype(int).T)
    signs.to_csv(OUT / "signs.csv", index=False, lineterminator="\n")
    # what the settled coding has and the new one, for breaking free and for harm to the maker
    old = pd.read_csv(HERE.parents[1] / "explore/technology_subject_and_fear/beings.csv", keep_default_na=False).query("sample == 'v1'").set_index(["imdb_id", "being"])
    ev = said["events"]
    for new, settled in ((("escapes", "rebels"), "breaks_free"), (("harms_controller",), "harms_maker")):
        cells = Counter()
        for k in ev["c1"]:
            n = sum(ev[c][k]["applies"] == "yes" and any(ev[c][k].get(f) in HAPPENED for f in new) for c in ("c1", "c2"))
            cells[bool(old.loc[k, settled]), n] += 1
        print(new, "settled", settled, {f"settled {a}, {n} of 2 new coders": v for (a, n), v in sorted(cells.items())})


if __name__ == "__main__":
    main()
