"""One mechanical rule for the four therapeutic samples (R006). Reads settled codings only.

The set    acts of treatment, whoever carries them out: genetics, the acts the therapy coders listed; psychology and psychiatry, those sorted as care or
           imposed care (medicine and genetics never left imposed care out); medicine, as in R004.
Recipient  affected, consent coded, and among those the act is meant to benefit (`beneficiary`). When no beneficiary is named, every affected patient.
           When the one named is not among those affected (a firm, mankind, the group they belong to), as decided act by act in patients_by_hand.csv.
           R004 took every affected patient, so a donor coded as affected counted as a patient.
Outcome    benefit or harm coded for a recipient in life, body or mind (genome: harm only). An act that was stopped has none.
Payer      anybody else in those acts who is harmed, or whose body, freedom or trust is used without agreement, and who gets no health benefit in them."""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.append(str(HERE.parent / "treatment_outcomes"))  # Last: that folder has an analyse.py too, which rewrites its tables when imported.
import acts as r004  # noqa: E402

FIELDS = ("medicine", "psychology", "psychiatry", "genetics")
VALUES = r004.VALUES
VERDICTS = ("condemned", "contested", "unmarked", "endorsed")
AGAINST = {"overridden", "deceived", "unaware", "coerced", "proxy_deceived", "no_one"}
COSTS = {"life", "body", "mind", "genome", "liberty", "reproduction"}
NOBODY = {"non_sentient", "not_applicable"}
DONE_TO = ("affected", "source", "carrier")
UNNAMED = {"none", "not_stated"}


def rows(path):
    with (ROOT / path).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def write(name, header, data):
    with (HERE / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)


def recipients(a):
    if "by_hand" in a:
        return [x for x in r004.patients(a) if x["id"] in a["by_hand"]]
    named = set(a["beneficiary"]) - UNNAMED
    return [x for x in r004.patients(a) if not named or x["id"] in named]


def outcomes(a):
    """(recipient, valence) in health."""
    if a["success"] == "stopped":
        return set()
    return {(x["id"], y["valence"]) for x in recipients(a) for y in x["outcomes"]
            if y["valence"] in ("harm", "benefit") and (y["domain"] in r004.HEALTH or y["domain"] == "genome" and y["valence"] == "harm")}


def outcome(acts):
    v = {x for a in acts for _, x in outcomes(a)}
    return "both" if len(v) == 2 else "helps" if v == {"benefit"} else "harms" if v == {"harm"} else "none_coded"


def somebody(w):
    """The participants that can bear a cost: persons, beings that may be persons, and animals that feel; not germs, plants, lifeless parts or organisations,
    nor the abstract participants (what is told or hidden), which have no `mind`."""
    return {p["id"] for p in w["participants"] if "mind" in p and p["mind"] not in NOBODY}


def bears(x):
    """What somebody who is not treated bears in an act: used without agreement, hurt, or the source of what is given."""
    hurt = any(y["valence"] == "harm" and y["domain"] in COSTS for y in x["outcomes"])
    if x["consent"] in AGAINST:
        return "taken"
    if x["role"] in ("source", "carrier") or hurt:
        return "given" if x["consent"] in ("agreed", "proxy") else "unclear"
    return "nothing"


def one_each(seen):
    return {k: "taken" if "taken" in v else "unclear" if "unclear" in v else "given" for k, v in seen.items()}


def payers(acts, some):
    """{id: 'taken' | 'given' | 'unclear'} for those of `some` who bear a cost and get no health benefit from the same acts."""
    acts = [a for a in acts if a["success"] != "stopped"]
    treated = {x["id"] for a in acts for x in recipients(a)}
    better = {x["id"] for a in acts for x in a["patients"] for y in x["outcomes"] if y["valence"] == "benefit" and y["domain"] in r004.HEALTH}
    seen = defaultdict(set)
    for a in acts:
        for x in a["patients"]:
            if x["id"] in some - treated - better and x["role"] in DONE_TO and (b := bears(x)) != "nothing":
                seen[x["id"]].add(b)
    return one_each(seen)


def worst(found):
    """One value for the work: taken before unclear before given."""
    v = set(found.values())
    return next((k for k in ("taken", "unclear", "given") if k in v), "nobody_coded")


def payer(w):
    return worst(payers(w["acts"], w["some"]))


def subjects(acts, some):
    """The same for research: those it is done to, or whose body or cells it uses, and who do not do it themselves. Nobody is treated, so nobody is left out for being helped."""
    seen = defaultdict(set)
    for a in acts:
        for x in a["patients"]:
            if a["success"] != "stopped" and x["id"] in some and x["id"] not in a["agents"] and x["role"] in DONE_TO and (b := bears(x)) != "nothing":
                seen[x["id"]].add(b)
    return one_each(seen)


def load(field, i):
    home = ROOT / ("works/codings" if field == "genetics" else "runs/shared/codings") / i
    f = json.loads((home / "facts.json").read_text(encoding="utf-8"))
    return f, r004.judged(home)


def works():
    """{(field, id): {"title", "acts", "kinds", "coded", "J", "care", "whole"}}; a work of the mind joins its care and its imposed care."""
    hand = {(r["imdb_id"], int(r["order"])): set() if r["patients"] == "none" else set(r["patients"].split("|")) for r in rows("runs/explore/comparable_care/patients_by_hand.csv")}
    used = set()
    out = {}
    for field, kind, i, value, whole, mine, result in r004.units():
        f, J = load(field, i)
        w = out.setdefault((field, i), {"title": f["title"], "orders": {}, "coded": result, "J": J, "values": {}, "whole": whole, "facts": f})
        w["values"][kind] = value
        for o in mine:
            w["orders"].setdefault(o, set()).add(kind)
    for w in out.values():
        by = {a["order"]: a for a in w["facts"]["actions"]}
        w["acts"] = [by[o] for o in sorted(w["orders"])]
        w["some"] = somebody(w["facts"])
        i = w["facts"]["imdb_id"]
        for a in w["acts"]:
            lost = a["success"] != "stopped" and r004.patients(a) and not recipients(a)
            if (i, a["order"]) in hand:
                a["by_hand"] = hand[i, a["order"]]
                used.add((i, a["order"]))
                if not a["by_hand"] <= {x["id"] for x in r004.patients(a)}:
                    msg = f"patients_by_hand.csv, {i} act {a['order']}: not a patient of the act"
                    raise ValueError(msg)
            elif lost:
                msg = f"{i} act {a['order']}: none of those affected is the beneficiary; decide in patients_by_hand.csv"
                raise ValueError(msg)
    if used != set(hand):
        msg = f"patients_by_hand.csv has acts that no work has: {sorted(set(hand) - used)}"
        raise ValueError(msg)
    return out
