"""One row per treatment act and one per work and field, for R004. Uses settled codings only; changes none.

Treatment acts:
  genetics    the acts the therapy coders listed as therapy (runs/therapy); value: the therapy's own
  psychology, psychiatry   the acts sorted as care (and, apart, imposed care) in the splits; value: that kind's own
  medicine    acts of field `medical` that treat somebody (act in TREATS, purpose in AIMS); value: the whole field's, NOT the treatment's
Patient outcome: from the outcomes coded for the patients of those acts (see patients()), in health (life, body, mind; genome for harm only).
Run: uv run python runs/explore/treatment_outcomes/acts.py"""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
VALUES = ("negative", "mixed", "neutral", "positive")
HEALTH = {"life", "body", "mind"}
TREATS = {"care", "use", "modify", "substitute", "prevent", "damage", "free", "create", "confine"}
AIMS = {"heal", "relieve", "protect", "spare_parts"}  # Not enhancement (cosmetic surgery): the curator, 2026-12-30, as in genetic therapy.


def rows(path):
    with (ROOT / path).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def write(name, header, data):
    with (HERE / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)


def orders(text):
    return [] if text == "none" else [int(x) for x in text.split("|")]


def therapy_acts():
    """The therapy coders' answer that counts for each work, with its acts by kind (same choice as runs/therapy/results.py)."""
    out = {}
    for run in ("pilot", "round2", "main"):
        d = ROOT / "runs/therapy" / run
        adj = {p.stem: p for p in d.glob("coders/therapy-adj*/tt*.json") if ".coder" not in p.name}
        for r in rows(f"runs/therapy/{run}/compare.csv"):
            i = r["imdb_id"]
            if r["differ"] != "none":
                p = adj.get(i)
                if p is None:
                    out.pop(i, None)
                    continue
            else:
                p = d / f"coders/therapy-{r['batch']}-c1/{i}.json"
            out[i] = json.loads(p.read_text(encoding="utf-8"))
    return out


def judged(settled):
    d = json.loads((settled / "judgements.json").read_text(encoding="utf-8"))
    return {int(x["ref"]): x["value"] for x in d["judgements"] if x["element"] == "action"}


def units():
    """(field, kind, id, value, whole-field value, act orders, coded result)."""
    coded = therapy_acts()
    for r in rows("runs/explore/genetic_therapy/settled.csv"):
        if r["therapy"] in VALUES and r["drawn_as_control"] == "no":
            c = coded[r["imdb_id"]]["therapy"]
            assert c["value"] == r["therapy"]
            yield "genetics", "care", r["imdb_id"], r["therapy"], r["genetics_as_a_whole"], c["acts"], r["result"]
    for f in ("psychology", "psychiatry"):
        for r in rows(f"runs/{f}_split/private/results/settled.csv"):
            for k in ("care", "imposed_care"):
                if r[k] in VALUES:
                    yield f, k, r["imdb_id"], r[k], r[f"{f}_before"], orders(r[f"acts_{k}"]), "not_coded"
    for r in rows("runs/explore/cross_field/field_works.csv"):
        if r["field"] == "medical" and r["drawn"] == "yes":
            f = load(f"runs/shared/codings/{r['imdb_id']}/facts.json")
            mine = [a["order"] for a in f["actions"] if "medical" in a["field"] and a["act"] in TREATS and AIMS & set(a["purpose"])]
            yield "medicine", "care", r["imdb_id"], r["portrayal"], r["portrayal"], mine, "not_coded"


def patients(a):
    """Those treated: affected, with consent coded (the sheet codes it only for those whose body or mind the act takes or changes). Leaves out carers, relatives and bystanders."""
    return [x for x in a["patients"] if x["role"] == "affected" and x["consent"] != "not_applicable"]


def health(a, wide=False):
    """(patient, valence) in health. A treatment that was stopped has no outcome of its own. Wide: also a treatment said to have worked."""
    if a["success"] == "stopped":
        return set()
    h = {(x["id"], y["valence"]) for x in patients(a) for y in x["outcomes"] if (y["domain"] in HEALTH or y["domain"] == "genome" and y["valence"] == "harm") and y["valence"] in ("harm", "benefit")}
    if wide and not h and a["success"] in ("achieved", "partly") and {"heal", "relieve"} & set(a["purpose"]):
        h = {(x["id"], "benefit") for x in patients(a)}
    return h


def outcome(acts, wide=False):
    """helps / harms / both; with no outcome in health: blocked, failed or not told."""
    if not acts:
        return "no_treatment_act"
    h = {v for a in acts for _, v in health(a, wide)}
    if h:
        return "both" if len(h) == 2 else "helps" if "benefit" in h else "harms"
    s = {a["success"] for a in acts}
    if s <= {"stopped"}:
        return "blocked"
    return "failed" if "failed" in s and not s & {"achieved", "partly"} else "not_told"


def who_both(acts):
    """In works with benefit and harm: is it the same patient, different ones, or both cases?"""
    good, bad = ({p for a in acts for p, v in health(a) if v == w} for w in ("benefit", "harm"))
    if not (good and bad):
        return "not_applicable"
    return "same_patient" if good == bad else "same_and_others" if good & bad else "different_patients"


def main():
    act_rows, work_rows = [], []
    for field, kind, i, value, whole, mine, result in units():
        home = ROOT / ("works/codings" if field == "genetics" else "runs/shared/codings") / i
        f = json.loads((home / "facts.json").read_text(encoding="utf-8"))
        meta = json.loads((home / "meta.json").read_text(encoding="utf-8"))
        who = {p["id"]: p for p in f["participants"]}
        by = {a["order"]: a for a in f["actions"]}
        assert set(mine) <= set(by), (field, i, mine)
        J = judged(home)
        acts = [by[o] for o in mine]
        for a in acts:
            aff = patients(a)
            src = [x for x in a["patients"] if x["role"] in ("source", "carrier")]
            hv = health(a)
            treated = {x["id"] for x in aff}
            soc = [(x["id"], y["domain"]) for x in a["patients"] for y in x["outcomes"] if y["valence"] == "harm" and x["id"] not in treated]
            act_rows.append((field, kind, i, f["title"], a["order"], a["act"], "|".join(a["purpose"]), a.get("experimental", "absent"), a.get("practice_status", "not_coded"), a["success"],
                             "|".join(sorted({x["consent"] for x in aff})) or "no_patient", "|".join(sorted({x["consent"] for x in src})) or "no_source",
                             "yes" if any(v == "benefit" for _, v in hv) else "no", "yes" if any(v == "harm" for _, v in hv) else "no",
                             "yes" if any(x["role"] in ("source", "carrier") and y["valence"] == "harm" for x in a["patients"] for y in x["outcomes"]) else "no",
                             "|".join(f"{who[p]['name'] if p in who else p}:{d}" for p, d in soc) or "none", J.get(a["order"], "not_judged"), a["evidence"]))
        work_rows.append((field, kind, i, f["title"], meta.get("run", "unknown"), len(acts), value, whole, result, outcome(acts), outcome(acts, wide=True), who_both(acts), "yes" if any(a["success"] == "stopped" for a in acts) else "no"))
    write("acts.csv", ("field", "kind", "imdb_id", "title", "order", "act", "purpose", "experimental", "practice_status", "success", "patient_consent", "source_consent", "health_benefit", "health_harm", "source_harmed", "other_harm", "act_judgement", "evidence"), act_rows)
    write("works.csv", ("field", "kind", "imdb_id", "title", "run", "n_acts", "value", "whole_field", "coded_result", "derived_result", "derived_wide", "benefit_and_harm", "a_treatment_stopped"), work_rows)
    c = defaultdict(Counter)
    for w in work_rows:
        c[w[0], w[1], w[9]][w[6]] += 1
    for k, v in sorted(c.items()):
        print(*k, sum(v.values()), [v[x] for x in VALUES])
    print("wide", sorted(Counter((w[8], w[10]) for w in work_rows if w[0] == "genetics").items()))
    print("same patient", sorted(Counter((w[0], w[1], w[11]) for w in work_rows if w[9] == "both").items()))
    print("validation, coded -> derived", sorted(Counter((w[8], w[9]) for w in work_rows if w[0] == "genetics").items()))


if __name__ == "__main__":
    main()
