"""The trial's results, as fixed in plan.md. Run: uv run runs/treatments/trial2/private/results.py. Writes treatments.csv beside it.

as_run/ keeps the version frozen before the trial. This one was changed after it: the run stopped at its token limit before the third reader of the portrayal, so where the
two coders differ in it the value is `not_settled`; and the third reader's first answer is compared slot by slot, not word by word."""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
sys.path.append(str(HERE.parents[1] / "round"))
from answers import DECIDE, DESCRIBE, is_listed, others_pay, pair, read_json, same  # noqa: E402
from build import find_two, read_works  # noqa: E402

BAR = 0.8
MAIN_WORKS = {"psychiatry": 85, "the other three": 234}  # 319 works; the one of two fields is counted in psychiatry.
CARE = {"medicine": "medical", "psychology": "psychological", "psychiatry": "psychiatric", "genetics": "genetic"}
KINDS = ("facts", "settlefacts", "view", "settleview")


def share(k, n):
    return f"{k} of {n} ({100 * k / n:.0f}%)" if n else "none"


def pays_alike(a, b):
    return others_pay(a) == others_pay(b)


def summarise_agreement(ids, facts, views):
    """{measure: (agreeing, all)}; the first five are the plan's criteria."""
    found = [pair(*facts[i]) for i in ids]
    pairs, alone = [p for f in found for p in f[0]], sum(len(f[1]) for f in found)
    both = [(a, next(b for b in views[i][1] if b["id"] == a["id"])) for i in ids if i in views for a in views[i][0]]
    n = len(pairs)
    out = {"listed by both": (n, n + alone)} | {s: (sum(same(a, b, s) for a, b in pairs), n) for s in ("benefit", "harm")}
    out |= {"others pay": (sum(pays_alike(a, b) for a, b in pairs), n), "portrayal": (sum(a["value"] == b["value"] for a, b in both), len(both))}
    out |= {s: (sum(same(a, b, s) for a, b in pairs), n) for s in (*DECIDE, *DESCRIBE) if s not in out}
    out |= {s: (sum(set(a[s]) == set(b[s]) for a, b in pairs), n) for s in ("orders", "recipients")}
    return out | {"without cost to others": (sum(a["without_cost_to_others"] == b["without_cost_to_others"] for a, b in both), len(both))}


def classify(t, field, acts):
    """listed: holds an act that brought the work into the field; new: of the field by its care, and missing from that list; outside: neither."""
    return "listed" if is_listed(t, acts) else "new" if CARE[field] in t["care"] else "outside"


def find_obstacles(t):
    """Why a treatment is not in comparable circumstances; empty when it is."""
    return [f"given: {t['given']}"] * (t["given"] != "yes") + [f"benefit: {t['benefit']}"] * (t["benefit"] != "yes") + ["harm"] * (t["harm"] == "yes") + [f"others pay: {others_pay(t)}"] * (others_pay(t) != "nobody")


def add_views(ts, two):
    """The settled treatments with the portrayal that both coders give, else `not_settled`."""
    a, b = ({t["id"]: t for t in v} for v in two)
    return [t | {k: a[t["id"]][k] if a[t["id"]][k] == b[t["id"]][k] else "not_settled" for k in ("value", "without_cost_to_others")} for t in ts]


def compare_first(first, final, coders):
    """What the third reader changed after seeing the coders: treatments added or dropped, and each deciding slot changed, with how many coders give the final value."""
    got, alone, _ = pair(first, final)
    out = [f"{'dropped' if any(t is x for x in first) else 'added'} {t['remedy']!r}" for t in alone]
    for a, b in got:
        for k in (k for k in DECIDE if not same(a, b, k)):
            backing = sum(any(y["id"] == b["id"] and same(x, b, k) for x, y in pair(c, final)[0]) for c in coders)
            out.append(f"{b['id']} {k}: {a[k]} -> {b[k]} (given by {backing} of the 2 coders)")
    return out


def read_costs():
    """{stage: tokens}, every attempt counted."""
    out = Counter()
    rows = re.findall(r"^\| (\S+-\S+) \|[^|]*\|[^|]*\|[^|]*\| (\S+)", (RUN / "launch.md").read_text(encoding="utf-8"), re.M)
    for agent, tokens in rows:
        if not tokens.isdigit():
            sys.exit(f"launch.md: the cost of {agent} is {tokens}")
        out[agent.split("-")[0]] += int(tokens)
    return out


def main():
    field = {r["imdb_id"]: r["field"] for r in read_works(RUN)}
    title = {r["imdb_id"]: r["title"] for r in read_works(RUN)}
    acts = read_json(HERE / "field_acts.json")
    settled = {i: read_json(RUN / f"settled/{i}.json") for i in field}
    facts = {i: find_two(RUN, "facts", i) for i in field}
    views = {i: find_two(RUN, "view", i) for i in field if settled[i]["treatments"]}
    if list(RUN.glob("coders/settleview-*/tt*.json")) or any("value" in t for d in settled.values() for t in d["treatments"]):
        sys.exit("the third reader of the portrayal has run: read their answers instead of the coders'")
    for i in views:
        settled[i]["treatments"] = add_views(settled[i]["treatments"], views[i])
    reasons = {s: read_json(HERE / f"reasons_{s}.json") for s in ("facts", "view")}
    groups = {"psychiatry": [i for i in field if field[i] == "psychiatry"], "the other three": [i for i in field if field[i] != "psychiatry"], "all": list(field)}
    print("AGREEMENT before settling. Unit: the treatment.")
    for name, ids in groups.items():
        got = summarise_agreement(ids, facts, views)
        low = [m for m, (k, n) in list(got.items())[:5] if k < BAR * n or not n]
        print(f"{name}, {len(ids)} works: below the bar in {', '.join(low) or 'nothing'}")
        print("    criteria:", " | ".join(f"{m} {share(*x)}" for m, x in list(got.items())[:5]))
        pairs = [p for i in ids for p in pair(*facts[i])[0]]
        print("    how often there was something to find:", " | ".join(f"{m}: {sum(f(a) or f(b) for a, b in pairs)} pairs, both coders in {sum(f(a) and f(b) for a, b in pairs)}"
              for m, f in (("harm", lambda t: t["harm"] == "yes"), ("somebody else pays", lambda t: others_pay(t) != "nobody"))))
        print("    others:", " | ".join(f"{m} {share(*x)}" for m, x in list(got.items())[5:]))
    print("DIFFERENCES")
    for i in field:
        got, alone, doubt = pair(*facts[i])
        for a, b in got:
            print(*[f"    {title[i]} {a['id']}/{b['id']} {s}: {a[s]} / {b[s]}" for s in (*DECIDE, *DESCRIBE) if not same(a, b, s)], sep="\n", end="\n" if any(not same(a, b, s) for s in (*DECIDE, *DESCRIBE)) else "")
        for t in alone:
            print(f"    {title[i]}: only one coder lists {t['remedy']!r} (listed act: {is_listed(t, acts[i][field[i]])})")
        for a, b in doubt:
            print(f"    {title[i]}: pairing in doubt, {a['remedy']!r} / {b['remedy']!r}")
        if i in views:
            b = {t["id"]: t for t in views[i][1]}
            for t in views[i][0]:
                if t["value"] != b[t["id"]]["value"]:
                    print(f"    {title[i]} {t['id']} portrayal: {t['value']} / {b[t['id']]['value']}")
    print("THIRD READER")
    for s, r in reasons.items():
        print(f"  {s}: {len(r)} works", {title[i]: v for i, v in r.items()})
        if s == "view":
            print("    not run: the token limit was reached")
            continue
        for i in r:
            [path] = RUN.glob(f"coders/settle{s}-b*/{i}.json")
            d, first = read_json(path), read_json(path.with_name(f"{i}.first.json"))
            print(f"    {title[i]}: {len(d['adjudication'])} records, {sum(x['sheet_settles_it'] == 'no' for x in d['adjudication'])} not settled by the sheet")
            changes = compare_first(first["treatments"], d["treatments"], facts[i])
            print(*[f"      changed after seeing the coders: {x}" for x in changes] or ["      first answer kept in every deciding slot"], sep="\n")
            print(*[f"      open: {x['what']} -> {x['decision']}: {x['reason']}" for x in d["adjudication"] if x["sheet_settles_it"] == "no"], sep="\n")
    rows = [(field[i], i, title[i], t["id"], t["remedy"], classify(t, field[i], acts[i][field[i]]), others_pay(t), others_pay(t, crimes=False), "; ".join(find_obstacles(t)) or "none", t)
            for i in sorted(field) for t in settled[i]["treatments"]]
    print("SETTLED:", len(rows), "treatments in", len(field), "works;", dict(Counter(r[5] for r in rows)), "| refused:", sum(r[9]["given"] == "refused" for r in rows))
    print("  of the field but not in the earlier list:", [(r[2], r[4]) for r in rows if r[5] == "new"])
    print("  listed ones, what keeps them out of the comparison:", dict(Counter(r[8] for r in rows if r[5] == "listed")))
    for name, keep in (("listed", lambda r: r[5] == "listed"), ("comparable", lambda r: r[5] == "listed" and r[8] == "none")):
        print(f"  portrayal, {name}:", dict(Counter(r[9]["value"] for r in rows if keep(r))), "in", len({r[1] for r in rows if keep(r)}), "works")
    print("  no harm shown, listed:", dict(Counter(r[9]["no_harm_sign"] for r in rows if r[5] == "listed" and r[9]["harm"] == "not_shown")))
    cost, needed = read_costs(), {"facts": 2 * len(field), "view": 2 * len(views), "settlefacts": len(reasons["facts"]), "settleview": len(reasons["view"])}
    needed["settleview"] = 0
    each = {s: cost[s] / needed[s] if needed[s] else 0 for s in KINDS}
    print("COST:", dict(cost), "total", sum(cost.values()), "| per work and reader:", {s: round(x) for s, x in each.items()})
    third = {g: [sum(i in reasons[s] for i in groups[g]) / len(groups[g]) for s in ("facts", "view")] for g in MAIN_WORKS}
    whole = [len(reasons[s]) / len(field) for s in ("facts", "view")]
    base = sum(MAIN_WORKS.values()) * 2 * (each["facts"] + each["view"])
    print("  main round, 319 works: coders", round(base / 1e6, 1), "million; with third readers at the trial's shares over all", round((base + sum(MAIN_WORKS.values()) * sum(whole) * each["settlefacts"]) / 1e6, 1),
          "| at the shares of each group", round((base + sum(n * sum(third[g]) for g, n in MAIN_WORKS.items()) * each["settlefacts"]) / 1e6, 1), "| shares, facts and portrayal:", third)
    out = {i: sorted(set(acts[i][field[i]]) - {o for t in settled[i]["treatments"] for o in t["orders"]}) for i in field}
    print("LISTED ACTS in no settled treatment:", sum(map(len, out.values())), "of", sum(len(acts[i][field[i]]) for i in field), {title[i]: o for i, o in out.items() if o})
    with (HERE / "treatments.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        slots = ("given", "benefit", "harm", "harm_from", "no_harm_sign", "breach", "lasts", "stance", "familiar", "pay_supply", "pay_test", "pay_crime", "weight", "value", "without_cost_to_others")
        w.writerow(("field", "imdb_id", "title", "id", "remedy", "of_the_field", "others_pay", "others_pay_without_crimes", "obstacles", "care", "pay_note", *slots))
        w.writerows((*r[:9], "|".join(r[9]["care"]), "|".join(r[9]["pay_note"]) or "none", *(r[9][s] for s in slots)) for r in rows)


if __name__ == "__main__":
    main()
