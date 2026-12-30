"""What the scripts of the round share: the slots of the facts sheet, the pairing of two coders' treatments, and what a third reader has to see."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PAY = {"nobody", "given", "taken", "unclear"}
RISK = {"deceived", "not_understood", "unknown_to_all", "accepted", "not_told", "not_applicable"}
ONE = {
    "given": {"yes", "refused", "stopped", "not_told"}, "benefit": {"yes", "no", "not_told"},
    "harm": {"yes", "not_shown"}, "harm_from": {"remedy", "carer", "both", "not_applicable"}, "no_harm_sign": {"unharmed", "silent", "not_applicable"},
    "died": {"yes", "no", "not_told"}, "death_meant": {"no", "asked", "not_asked", "not_told"},
    "breach": {"yes", "not_shown"}, "lasts": {"yes", "lost_later", "not_told", "not_applicable"},
    "stance": {"agreed", "guardian_agreed", "against_will", "deceived_or_not_told", "cannot_decide", "not_stated"},
    "familiar": {"ordinary", "disputed", "new", "untested", "not_told"},
    "risk": RISK, "pay_risk": RISK, "pay_supply": PAY, "pay_test": PAY, "pay_crime": PAY, "weight": {"main", "minor"},
}
MANY = {"care": {"genetic", "psychiatric", "psychological", "medical", "other"}, "pay_note": {"implied_donor", "mindless_only"}, "other_end": {"punishment", "discipline", "abuse", "control"}}
VALUE = {"positive", "negative", "mixed", "neutral", "cannot_tell"}
# Slots of a planned comparison or sensitivity analysis (plan.md): a difference in one of them goes to the third reader. The others are only described.
DECIDE = ("given", "benefit", "harm", "harm_from", "pay_supply", "pay_test", "pay_crime", "pay_note", "stance", "care", "weight", "died", "death_meant", "other_end")
DESCRIBE = ("no_harm_sign", "breach", "lasts", "familiar", "risk", "pay_risk")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def same(a, b, slot):
    """`other_end` decides only by being empty or not, and `died` by being yes or not: that is what the sensitivity analyses ask."""
    if slot == "died":
        return (a[slot] == "yes") == (b[slot] == "yes")
    if slot == "other_end":
        return bool(a[slot]) == bool(b[slot])
    return set(a[slot]) == set(b[slot]) if slot in MANY else a[slot] == b[slot]


def worst(values):
    return next((k for k in ("taken", "unclear", "given") if k in values), "nobody")


def others_pay(t, *, crimes=True):
    return worst({t["pay_supply"], t["pay_test"]} | ({t["pay_crime"]} if crimes else set()))


def jaccard(a, b):
    return len(set(a) & set(b)) / len(set(a) | set(b)) if set(a) | set(b) else 0.0


def words(t):
    return set(re.findall(r"\w{3,}", t["remedy"].lower())) - {"the", "and", "for", "with", "from", "his", "her", "their"}


def pair(one, two):
    """(pairs, those left alone, pairs in doubt). One to one, best first: shared acts plus shared recipients; ties go to the remedies with more words in
    common, then to the lower ids. In doubt: a tie that the words do not settle, or a pair without acts whose remedies share no word."""
    def score(a, b):
        shared, who = jaccard(a["orders"], b["orders"]), jaccard(a["recipients"], b["recipients"])
        ok = shared > 0 or not a["orders"] and not b["orders"] and who > 0
        return (round(shared + who, 6), round(jaccard(words(a), words(b)), 6)) if ok else (0.0, 0.0)
    ranked = sorted(((score(a, b), a["id"], b["id"]) for a in one for b in two), key=lambda x: (-x[0][0], -x[0][1], int(x[1][1:]), int(x[2][1:])))
    left, right, got, doubt = {t["id"]: t for t in one}, {t["id"]: t for t in two}, [], []
    for s, a, b in ranked:
        if s[0] == 0 or a not in left or b not in right:
            continue
        rivals = any(r == s and (x, y) != (a, b) and (x == a or y == b) and x in left and y in right for r, x, y in ranked)
        p = (left.pop(a), right.pop(b))
        got.append(p)
        if rivals or not p[0]["orders"] and s[1] == 0:
            doubt.append(p)
    return got, [*left.values(), *right.values()], doubt


def is_listed(t, treatment_acts):
    """The treatment contains an act of the list that brought the work into its field."""
    return bool(set(t["orders"]) & set(treatment_acts))


def find_facts_reasons(one, two, field_acts):
    """Why the facts of a work need a third reader; empty when they do not. field_acts: {field: the acts that brought the work into it}."""
    got, alone, doubt = pair(one, two)
    out = ["list"] * bool(alone) + ["pairing"] * bool(doubt)
    out += [s for s in DECIDE if any(not same(a, b, s) for a, b in got)]
    return out + ["listed act"] * any(is_listed(a, acts) != is_listed(b, acts) for a, b in got for acts in field_acts.values())


def merge_facts(one, two):
    """The treatments of `one`, in its order, when no third reader was needed. A descriptive slot in which the coders differ is `not_settled`."""
    other = {a["id"]: b for a, b in pair(one, two)[0]}
    return [t | {s: "not_settled" for s in DESCRIBE if t[s] != other[t["id"]][s]} for t in one]


def find_coder(run, stage, c, i):
    [path] = Path(run).glob(f"coders/{stage}-b*-c{c}/{i}.json")
    return path
