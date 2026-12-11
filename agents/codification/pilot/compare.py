"""Compare the pilot codings: validation, coder agreement, analyst agreement, computed vs direct.

Usage:
    uv run agents/codification/pilot/compare.py [--pilot agents/codification/pilot] [--out <file.md>]

Reads pilot/{A1,A2,B1,B2} (facts, judgements), pilot/{T1,T2} (tensions) and pilot/computed/
(the output of compute_tensions.py), and writes a Markdown report of tables (the numbers that
results.md interprets) plus a JSON of the same numbers.

Krippendorff's alpha is nominal, two coders, pairable units only. A multi-valued slot is compared
as a set (alpha on the set as one value; mean Jaccard is also given).
"""

import argparse
import difflib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

CODERS = {"A": ["A1", "A2"], "B": ["B1", "B2"]}
ANALYSTS = ["T1", "T2"]
COMPUTED = "computed"
SENTINELS = {"none", "not_stated", "not_applicable", "not_judged", "unmarked", "contested", "yes",
             "no", "the_work", "new", "first", "second"}

P_SLOTS = ["kind", "hybrid", "collectivity", "origin", "genetic_status", "variant_origin",
           "knows_origin", "mind", "life_stage", "sex", "gender", "expertise", "affiliation",
           "real_person", "narrative_role", "attitude_to_own_work", "method", "life_outside_work", "manner",
           "practical_sense", "warmth", "fixation", "mental_state"]
I_SLOTS = ["abstract", "claim", "polarity", "borne_out", "built_to_test"]
A_SLOTS = ["act", "agency", "stance", "technique", "trait", "by_heredity", "by_omission", "defies",
           "expression", "purpose", "motive", "success", "backstory", "revealed_late"]
A_MAPPED = ["agents", "instigator", "beneficiary", "patients"]
CTX_SLOTS = ["prominence", "based_on_real_events", "time", "regime", "access", "realism",
             "register", "audience", "social_axis", "practice_at_end"]
DERIVED = ["science_valence", "heredity_stance", "overall_portrayal", "identity_stance"]


# ---------------------------------------------------------------- helpers
def load(path):
    return json.loads(Path(path).read_text())


def canon(v):
    """A hashable canonical value: lists become sorted tuples of canonical items."""
    if isinstance(v, list):
        return tuple(sorted(json.dumps(canon(x), sort_keys=True) if isinstance(x, (dict, list, tuple)) else str(x) for x in v))
    if isinstance(v, dict):
        return json.dumps(v, sort_keys=True)
    return "MISSING" if v is None else str(v)


def as_set(v):
    if isinstance(v, (list, tuple)):
        return set(map(str, v))
    return {str(v)}


def jaccard(a, b):
    a, b = as_set(a), as_set(b)
    return 1.0 if not a and not b else len(a & b) / len(a | b)


def alpha_nominal(pairs):
    """Krippendorff's alpha, nominal, for a list of (value_a, value_b) pairs (two coders)."""
    pairs = [(a, b) for a, b in pairs]
    n = 2 * len(pairs)
    if n == 0:
        return None
    o = Counter()
    for a, b in pairs:
        o[(a, b)] += 1
        o[(b, a)] += 1
    marg = Counter()
    for (c, _), cnt in o.items():
        marg[c] += cnt
    d_o = sum(cnt for (c, k), cnt in o.items() if c != k) / n
    d_e = sum(marg[c] * marg[k] for c in marg for k in marg if c != k) / (n * (n - 1))
    if d_e == 0:
        return 1.0 if d_o == 0 else 0.0
    return 1 - d_o / d_e


def fmt(x, nd=2):
    return "–" if x is None else f"{x:.{nd}f}"


def norm_name(s):
    s = s.lower()
    s = re.sub(r"\b(dr|mr|mrs|ms|prof|professor|the|of|a|an|and|captain|detective|agent)\b\.?", " ", s)
    return set(re.findall(r"[a-z0-9]+", s))


# ---------------------------------------------------------------- loading
def load_coder(pilot, coder):
    out = {}
    for sub in CODERS[coder]:
        for fp in sorted((pilot / sub).glob("*.facts.json")):
            wid = fp.name.split(".")[0]
            jp = pilot / sub / f"{wid}.judgements.json"
            out[wid] = {"agent": sub, "facts": load(fp), "jud": load(jp) if jp.exists() else {}}
    return out


# ---------------------------------------------------------------- validation
def vocabulary(pilot):
    docs = [pilot.parent / n for n in ("1_foundations.md", "2_facts.md", "3_judgements.md")]
    docs += [pilot / "format.md", pilot / "rulings.md"]
    terms = set()
    for d in docs:
        terms |= set(re.findall(r"`([a-z][a-z0-9_]*)`", d.read_text()))
    # words inside fenced trees (e.g. the act tree) and in tables without backticks
    for d in docs:
        for block in re.findall(r"```(.*?)```", d.read_text(), re.S):
            terms |= set(re.findall(r"\b([a-z][a-z_]+)\b", block))
    return terms | SENTINELS


VOCAB_KEYS = set(P_SLOTS + I_SLOTS + A_SLOTS + CTX_SLOTS + DERIVED + [
    "role", "consent", "domain", "valence", "foresight", "relation", "known_at_start", "status",
    "trait", "judgement", "fate_earned", "ethics", "value", "element", "coding_basis", "decided_by"])


def walk_terms(obj, key=None):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_terms(v, k)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_terms(v, key)
    elif isinstance(obj, str) and key in VOCAB_KEYS:
        yield key, obj


def validate(pilot):
    vocab = vocabulary(pilot)
    report = {"parse_errors": [], "unknown_terms": Counter(), "nulls": [], "missing_files": [],
              "minimum_set_gaps": [], "counts": {}}
    expected = {}
    for line in (pilot / "format.md").read_text().splitlines():
        m = re.match(r"\| (A1, B1|A2, B2) \| (tt\d+) \|", line)
        if m:
            for ag in m.group(1).split(", "):
                expected.setdefault(ag, []).append(m.group(2))
    all_ids = sorted({w for ws in expected.values() for w in ws})
    for t in ANALYSTS:
        expected[t] = all_ids
    for ag, ids in expected.items():
        suffixes = [".tensions.json"] if ag.startswith("T") else [".facts.json", ".judgements.json"]
        n_ok = 0
        for wid in ids:
            for suf in suffixes:
                fp = pilot / ag / f"{wid}{suf}"
                if not fp.exists():
                    report["missing_files"].append(str(fp.relative_to(pilot)))
                    continue
                try:
                    d = load(fp)
                    n_ok += 1
                except json.JSONDecodeError as exc:
                    report["parse_errors"].append(f"{fp.relative_to(pilot)}: {exc}")
                    continue
                if "null" in fp.read_text().replace('"null"', ""):
                    if re.search(r":\s*null\b", fp.read_text()):
                        report["nulls"].append(str(fp.relative_to(pilot)))
                if not ag.startswith("T"):
                    for k, v in walk_terms(d):
                        if v not in vocab and not re.fullmatch(r"[A-Z0-9_]+", v):
                            report["unknown_terms"][(k, v)] += 1
        report["counts"][ag] = n_ok
        if not (pilot / ag / "feedback.md").exists():
            report["missing_files"].append(f"{ag}/feedback.md")
    # minimum set
    for ag in [a for a in expected if not a.startswith("T")]:
        for wid in expected[ag]:
            fp, jp = pilot / ag / f"{wid}.facts.json", pilot / ag / f"{wid}.judgements.json"
            if not (fp.exists() and jp.exists()):
                continue
            try:
                f, j = load(fp), load(jp)
            except json.JSONDecodeError:
                continue
            judged = {(x.get("element"), str(x.get("ref"))) for x in j.get("judgements", [])
                      if x.get("judgement") != "not_judged"}
            if not j.get("central_conflict"):
                report["minimum_set_gaps"].append(f"{ag}/{wid}: no central_conflict")
            if "derived" not in j:
                report["minimum_set_gaps"].append(f"{ag}/{wid}: no derived")
            roles = {p["id"]: as_set(p.get("narrative_role", [])) for p in f.get("participants", [])}
            key_people = {pid for pid, r in roles.items() if r & {"protagonist", "antagonist"}}
            for pid in key_people:
                if ("participant", pid) not in judged:
                    report["minimum_set_gaps"].append(f"{ag}/{wid}: participant {pid} ({'/'.join(roles[pid])})")
            for a in f.get("actions", []):
                ags = as_set(a.get("agents", []))
                harm_other = any(o.get("valence") == "harm" and p.get("id") not in ags
                                 for p in a.get("patients", []) for o in p.get("outcomes", []))
                ends = any(o.get("domain") == "life" and o.get("valence") == "harm"
                           for p in a.get("patients", []) for o in p.get("outcomes", []))
                if ((ags & key_people and harm_other) or ends) and ("action", str(a.get("order"))) not in judged:
                    why = "ends a story (life harm)" if ends else "protagonist/antagonist harms another"
                    report["minimum_set_gaps"].append(f"{ag}/{wid}: action {a.get('order')} ({why})")
    return report


# ---------------------------------------------------------------- matching
def match_participants(fa, fb):
    """Greedy match of participants by name tokens (and kind: concrete or abstract)."""
    pa, pb = fa.get("participants", []), fb.get("participants", [])
    scores = []
    for x in pa:
        for y in pb:
            if ("abstract" in x) != ("abstract" in y):
                continue
            na, nb = norm_name(x.get("name", x["id"])), norm_name(y.get("name", y["id"]))
            s = len(na & nb) / len(na | nb) if na | nb else 0
            if x["id"] == y["id"]:
                s += 0.25
            if s >= 0.34:
                scores.append((s, x["id"], y["id"]))
    scores.sort(reverse=True)
    used_a, used_b, m = set(), set(), {}
    for s, a, b in scores:
        if a not in used_a and b not in used_b:
            m[a] = b
            used_a.add(a)
            used_b.add(b)
    return m


def align_actions(fa, fb):
    """Align the two action sequences (sorted by order) on their acts; 'replace' blocks pair by position."""
    aa = sorted(fa.get("actions", []), key=lambda a: a.get("order", 0))
    ab = sorted(fb.get("actions", []), key=lambda a: a.get("order", 0))
    sm = difflib.SequenceMatcher(a=[a.get("act") for a in aa], b=[b.get("act") for b in ab], autojunk=False)
    pairs = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or tag == "replace":
            for k in range(min(i2 - i1, j2 - j1)):
                pairs.append((aa[i1 + k], ab[j1 + k]))
    return pairs, len(aa), len(ab)


def mapped_ids(ids, pmap_inv, side):
    """Translate participant ids to a shared namespace (A's ids); unmatched B ids become B:<id>."""
    out = set()
    for i in as_set(ids):
        out.add(mapb(i, pmap_inv) if side == "b" else i)
    return tuple(sorted(out))


def mapb(i, inv):
    """B's participant id in A's namespace; sentinels pass through; unmatched ids become B:<id>."""
    i = str(i)
    if i in SENTINELS or i in ("population", "contested"):
        return i
    return inv.get(i, f"B:{i}")


# ---------------------------------------------------------------- coder agreement
def coder_agreement(pilot):
    A, B = load_coder(pilot, "A"), load_coder(pilot, "B")
    works = sorted(set(A) & set(B))
    pairs = defaultdict(list)          # slot -> [(a, b)]
    jac = defaultdict(list)
    units = Counter()
    jud_pairs, jud_by_kind = [], defaultdict(list)
    fate_pairs, ethics_pairs = [], []
    derived = {k: [] for k in DERIVED}
    rel_f1 = []
    per_work = {}
    for w in works:
        fa, fb = A[w]["facts"], B[w]["facts"]
        pmap = match_participants(fa, fb)
        inv = {v: k for k, v in pmap.items()}
        conc_a = [p for p in fa.get("participants", []) if "abstract" not in p]
        conc_b = [p for p in fb.get("participants", []) if "abstract" not in p]
        abs_a = [p for p in fa.get("participants", []) if "abstract" in p]
        abs_b = [p for p in fb.get("participants", []) if "abstract" in p]
        pa = {p["id"]: p for p in fa.get("participants", [])}
        pb = {p["id"]: p for p in fb.get("participants", [])}
        n_conc = sum(1 for a in pmap if "abstract" not in pa[a])
        n_abs = len(pmap) - n_conc
        units["participants_A"] += len(conc_a)
        units["participants_B"] += len(conc_b)
        units["participants_matched"] += n_conc
        units["ideas_A"] += len(abs_a)
        units["ideas_B"] += len(abs_b)
        units["ideas_matched"] += n_abs
        for a, b in pmap.items():
            x, y = pa[a], pb[b]
            for s in (I_SLOTS if "abstract" in x else P_SLOTS):
                pairs[f"participant.{s}"].append((canon(x.get(s)), canon(y.get(s))))
                jac[f"participant.{s}"].append(jaccard(x.get(s), y.get(s)))
        apairs, na, nb = align_actions(fa, fb)
        units["actions_A"] += na
        units["actions_B"] += nb
        units["actions_aligned"] += len(apairs)
        units["actions_same_act"] += sum(1 for x, y in apairs if x.get("act") == y.get("act"))
        amap = {}
        for x, y in apairs:
            amap[str(y.get("order"))] = str(x.get("order"))
            for s in A_SLOTS:
                pairs[f"action.{s}"].append((canon(x.get(s)), canon(y.get(s))))
                jac[f"action.{s}"].append(jaccard(x.get(s), y.get(s)))
            for s in ("agents", "instigator", "beneficiary"):
                va, vb = mapped_ids(x.get(s, []), inv, "a"), mapped_ids(y.get(s, []), inv, "b")
                pairs[f"action.{s}"].append((va, vb))
                jac[f"action.{s}"].append(jaccard(va, vb))
            ppa = {p["id"]: p for p in x.get("patients", [])}
            ppb = {mapb(p["id"], inv): p for p in y.get("patients", [])}
            pairs["action.patients"].append((tuple(sorted(ppa)), tuple(sorted(ppb))))
            jac["action.patients"].append(jaccard(list(ppa), list(ppb)))
            for pid in set(ppa) & set(ppb):
                for s in ("role", "consent"):
                    pairs[f"patient.{s}"].append((canon(ppa[pid].get(s)), canon(ppb[pid].get(s))))
                oa = {(o.get("domain"), o.get("valence")) for o in ppa[pid].get("outcomes", [])}
                ob = {(o.get("domain"), o.get("valence")) for o in ppb[pid].get("outcomes", [])}
                pairs["patient.outcomes(domain,valence)"].append((canon(sorted(map(str, oa))), canon(sorted(map(str, ob)))))
                jac["patient.outcomes(domain,valence)"].append(1.0 if not oa | ob else len(oa & ob) / len(oa | ob))
                va = {o.get("valence") for o in ppa[pid].get("outcomes", [])}
                vb = {o.get("valence") for o in ppb[pid].get("outcomes", [])}
                pairs["patient.outcome_valences"].append((canon(sorted(va)), canon(sorted(vb))))
        # relations
        ra = {(r.get("a"), r.get("relation"), r.get("b")) for r in fa.get("relations", [])}
        rb = {(mapb(r.get("a"), inv), r.get("relation"), mapb(r.get("b"), inv))
              for r in fb.get("relations", [])}
        units["relations_A"] += len(ra)
        units["relations_B"] += len(rb)
        units["relations_matched"] += len(ra & rb)
        if ra or rb:
            rel_f1.append(2 * len(ra & rb) / (len(ra) + len(rb)))
        rka = {(r.get("a"), r.get("relation"), r.get("b")): r for r in fa.get("relations", [])}
        rkb = {(mapb(r.get("a"), inv), r.get("relation"), mapb(r.get("b"), inv)): r
               for r in fb.get("relations", [])}
        for k in set(rka) & set(rkb):
            for s in ("known_at_start", "revealed_late"):
                pairs[f"relation.{s}"].append((canon(rka[k].get(s)), canon(rkb[k].get(s))))
        # context
        ca, cb = fa.get("context", {}), fb.get("context", {})
        for s in CTX_SLOTS:
            pairs[f"context.{s}"].append((canon(ca.get(s)), canon(cb.get(s))))
            jac[f"context.{s}"].append(jaccard(ca.get(s), cb.get(s)))
        pairs["coding_basis"].append((canon(fa.get("coding_basis")), canon(fb.get("coding_basis"))))
        # judgements
        ja, jb = A[w]["jud"], B[w]["jud"]
        ea = {(x.get("element"), str(x.get("ref"))): x.get("judgement") for x in ja.get("judgements", [])}
        eb = {}
        for x in jb.get("judgements", []):
            el, ref = x.get("element"), str(x.get("ref"))
            if el == "action":
                ref = amap.get(ref, f"B:{ref}")
            elif el == "participant":
                ref = mapb(ref, inv)
            eb[(el, ref)] = x.get("judgement")
        both = set(ea) & set(eb)
        units["judged_A"] += len(ea)
        units["judged_B"] += len(eb)
        units["judged_both"] += len(both)
        for k in both:
            jud_pairs.append((ea[k], eb[k]))
            jud_by_kind[k[0]].append((ea[k], eb[k]))
        fa_ = {(x.get("participant")): x.get("fate_earned") for x in ja.get("fate_earned", [])}
        fb_ = {mapb(x.get("participant"), inv): x.get("fate_earned") for x in jb.get("fate_earned", [])}
        for k in set(fa_) & set(fb_):
            fate_pairs.append((canon(fa_[k]), canon(fb_[k])))
        sa = {x.get("participant"): x.get("ethics") for x in ja.get("scientist_ethics", [])}
        sb = {mapb(x.get("participant"), inv): x.get("ethics") for x in jb.get("scientist_ethics", [])}
        for k in set(sa) & set(sb):
            ethics_pairs.append((canon(sa[k]), canon(sb[k])))
        da, db = ja.get("derived", {}), jb.get("derived", {})
        for k in DERIVED:
            derived[k].append((canon(da.get(k)), canon(db.get(k))))
        per_work[w] = {
            "title": fa.get("title"),
            "participants": f"{len(conc_a)}/{len(conc_b)}/{n_conc}",
            "actions": f"{na}/{nb}/{len(apairs)}",
            "derived": {k: (da.get(k), db.get(k)) for k in DERIVED},
            "central_conflict": (ja.get("central_conflict"), jb.get("central_conflict")),
        }
    slots = {}
    for s, pr in pairs.items():
        slots[s] = {"n": len(pr), "alpha": alpha_nominal(pr),
                    "agree": sum(a == b for a, b in pr) / len(pr) if pr else None,
                    "jaccard": sum(jac[s]) / len(jac[s]) if jac.get(s) else None}
    return {
        "works": works, "units": dict(units), "slots": slots, "relations_f1_mean": sum(rel_f1) / len(rel_f1) if rel_f1 else None,
        "judgement": {"n": len(jud_pairs), "alpha": alpha_nominal(jud_pairs),
                      "agree": sum(a == b for a, b in jud_pairs) / len(jud_pairs) if jud_pairs else None,
                      "by_kind": {k: {"n": len(v), "alpha": alpha_nominal(v)} for k, v in jud_by_kind.items()},
                      "confusion": Counter(f"{a}|{b}" for a, b in jud_pairs)},
        "fate_earned": {"n": len(fate_pairs), "alpha": alpha_nominal(fate_pairs)},
        "scientist_ethics": {"n": len(ethics_pairs), "alpha": alpha_nominal(ethics_pairs)},
        "derived": {k: {"n": len(v), "alpha": alpha_nominal(v), "agree": sum(a == b for a, b in v) / len(v) if v else None}
                    for k, v in derived.items()},
        "per_work": per_work,
    }


# ---------------------------------------------------------------- tensions
def parent(t):
    return t if t in ("new", "3", "6") else ".".join(t.split(".")[:2])


def renumber(t):
    return "7.2" if t == "2.2.1" else t


def load_direct(pilot, analyst):
    out = {}
    for fp in sorted((pilot / analyst).glob("*.tensions.json")):
        d = load(fp)
        out[d.get("imdb_id", fp.name.split(".")[0])] = {
            renumber(t["tension"]): t for t in d.get("tensions", []) if t.get("tension") != "new"}
        out[d.get("imdb_id", fp.name.split(".")[0])]["_new"] = [t for t in d.get("tensions", []) if t.get("tension") == "new"]
    return out


def load_computed(pilot, coder_dir):
    out = {}
    for fp in sorted((pilot / COMPUTED / coder_dir).glob("*.computed.json")):
        d = load(fp)
        out[d.get("imdb_id", fp.name.split(".")[0])] = {renumber(t["tension"]): t for t in d.get("tensions", [])}
    return out


def sets_of(direct, level):
    return {w: {(parent(t) if level == "parent" else t) for t in v if not t.startswith("_")} for w, v in direct.items()}


def presence_agreement(sa, sb, works, universe):
    pairs = [(t in sa.get(w, set()), t in sb.get(w, set())) for w in works for t in universe]
    per = {}
    for t in universe:
        pr = [(t in sa.get(w, set()), t in sb.get(w, set())) for w in works]
        na, nb, nboth = sum(a for a, _ in pr), sum(b for _, b in pr), sum(a and b for a, b in pr)
        per[t] = {"a": na, "b": nb, "both": nboth, "alpha": alpha_nominal(pr) if na or nb else None}
    return alpha_nominal(pairs), per


def attr_agreement(da, db, works, key):
    pr = []
    for w in works:
        for t in set(da.get(w, {})) & set(db.get(w, {})):
            if t.startswith("_"):
                continue
            x, y = da[w][t], db[w][t]
            if key == "answer":
                pr.append((f"{x.get('answer')}:{x.get('answer_pole')}", f"{y.get('answer')}:{y.get('answer_pole')}"))
            else:
                pr.append((str(x.get(key)), str(y.get(key))))
    return {"n": len(pr), "agree": sum(a == b for a, b in pr) / len(pr) if pr else None, "alpha": alpha_nominal(pr),
            "confusion": Counter(f"{a}|{b}" for a, b in pr if a != b)}


def prf(pred, gold, works, universe):
    per = {}
    tp_all = fp_all = fn_all = 0
    for t in universe:
        tp = sum(1 for w in works if t in pred.get(w, set()) and t in gold.get(w, set()))
        fp = sum(1 for w in works if t in pred.get(w, set()) and t not in gold.get(w, set()))
        fn = sum(1 for w in works if t not in pred.get(w, set()) and t in gold.get(w, set()))
        tp_all, fp_all, fn_all = tp_all + tp, fp_all + fp, fn_all + fn
        per[t] = {"tp": tp, "fp": fp, "fn": fn,
                  "precision": tp / (tp + fp) if tp + fp else None, "recall": tp / (tp + fn) if tp + fn else None}
    return {"precision": tp_all / (tp_all + fp_all) if tp_all + fp_all else None,
            "recall": tp_all / (tp_all + fn_all) if tp_all + fn_all else None, "tp": tp_all, "fp": fp_all, "fn": fn_all,
            "per": per}


def tensions(pilot):
    # the numbering since 2026-12-11 (2.2.1 is now 7.2); older files are read with that mapping
    TENS = ["1.1", "1.2", "1.2.1", "1.3", "1.4", "1.5", "2.1", "2.1.1", "2.2", "2.3", "2.3.1",
            "2.4", "2.5", "2.6", "2.7", "2.8", "3", "4.1", "4.2", "5.1", "5.2", "5.3", "5.4", "5.5",
            "5.6", "6", "7.1", "7.2", "7.3"]
    PARENTS = sorted({parent(t) for t in TENS}, key=lambda s: [int(x) for x in s.split(".")])
    T = {a: load_direct(pilot, a) for a in ANALYSTS}
    works = sorted(set(T["T1"]) & set(T["T2"]))
    res = {"works": works}
    for level, uni in (("leaf", TENS), ("parent", PARENTS)):
        s1, s2 = sets_of(T["T1"], level), sets_of(T["T2"], level)
        a, per = presence_agreement(s1, s2, works, uni)
        res[f"T1_T2_{level}"] = {"alpha": a, "per": per,
                                 "count_T1": sum(len(s1[w]) for w in works), "count_T2": sum(len(s2[w]) for w in works)}
    for key in ("mode", "answer", "centrality"):
        res[f"T1_T2_{key}"] = attr_agreement(T["T1"], T["T2"], works, key)
    res["new"] = {a: {w: [(t.get("name"), t.get("centrality"), [p.get("as_staged") for p in t.get("poles", [])]) for t in T[a][w]["_new"]]
                      for w in works if T[a][w]["_new"]} for a in ANALYSTS}
    # computed
    comp = {}
    for c in ("A1", "A2", "B1", "B2"):
        if (pilot / COMPUTED / c).exists():
            comp.update({(c[0], w): v for w, v in load_computed(pilot, c).items()})
    C = {k: {w: v for (cc, w), v in comp.items() if cc == k} for k in ("A", "B")}
    res["computed_count"] = {k: sum(len(v) for v in C[k].values()) for k in C}
    res["computed_works"] = {k: len(C[k]) for k in C}
    for level, uni in (("leaf", TENS), ("parent", PARENTS)):
        sc = {k: sets_of(C[k], level) for k in C}
        s1, s2 = sets_of(T["T1"], level), sets_of(T["T2"], level)
        inter = {w: s1.get(w, set()) & s2.get(w, set()) for w in works}
        union = {w: s1.get(w, set()) | s2.get(w, set()) for w in works}
        for k in C:
            for gname, gold in (("T1", s1), ("T2", s2), ("T1∩T2", inter), ("T1∪T2", union)):
                res[f"computed_{k}_vs_{gname}_{level}"] = prf(sc[k], gold, works, uni)
        a, per = presence_agreement(sc["A"], sc["B"], works, uni)
        res[f"computed_A_B_{level}"] = {"alpha": a, "per": per}
    for k in C:
        for a in ANALYSTS:
            for key in ("mode", "answer"):
                res[f"computed_{k}_vs_{a}_{key}"] = attr_agreement(C[k], T[a], works, key)
    for key in ("mode", "answer"):
        res[f"computed_A_B_{key}"] = attr_agreement(C["A"], C["B"], works, key)
    res["per_work"] = {w: {"T1": sorted(sets_of(T["T1"], "leaf")[w]), "T2": sorted(sets_of(T["T2"], "leaf")[w]),
                           "CA": sorted(sets_of(C["A"], "leaf").get(w, set())), "CB": sorted(sets_of(C["B"], "leaf").get(w, set()))}
                       for w in works}
    return res


# ---------------------------------------------------------------- report
def table(rows, header):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
    return "\n".join(out)


def report(pilot, val, agr, ten):
    L = ["# Pilot: computed comparison tables", "", "Generated by `compare.py`; interpreted in `results.md`.", ""]
    L += ["## 1. Validation", ""]
    L += [f"- Files parsed per agent: {val['counts']}"]
    L += [f"- Missing files: {val['missing_files'] or 'none'}"]
    L += [f"- Parse errors: {val['parse_errors'] or 'none'}"]
    L += [f"- Files with JSON null: {val['nulls'] or 'none'}"]
    L += [f"- Terms not found in the documents ({sum(val['unknown_terms'].values())} uses, {len(val['unknown_terms'])} distinct):"]
    for (k, v), n in val["unknown_terms"].most_common(60):
        L.append(f"  - `{k}` = `{v}` ×{n}")
    L += [f"- Minimum-set gaps (approximate check; {len(val['minimum_set_gaps'])}):"]
    L += [f"  - {g}" for g in val["minimum_set_gaps"][:80]]
    L += ["", "## 2. Coder A against coder B (facts)", ""]
    u = agr["units"]
    L += [f"Works compared: {len(agr['works'])}.", ""]
    L += [table([
        ["concrete participants", u.get("participants_A"), u.get("participants_B"), u.get("participants_matched")],
        ["ideas, knowledge, practices", u.get("ideas_A"), u.get("ideas_B"), u.get("ideas_matched")],
        ["actions (aligned / same act)", u.get("actions_A"), u.get("actions_B"), f"{u.get('actions_aligned')} / {u.get('actions_same_act')}"],
        ["relations (same a, relation, b)", u.get("relations_A"), u.get("relations_B"), u.get("relations_matched")],
        ["judged elements", u.get("judged_A"), u.get("judged_B"), u.get("judged_both")],
    ], ["unit", "A", "B", "matched"])]
    L += ["", f"Mean F1 of relation triples per work: {fmt(agr['relations_f1_mean'])}", ""]
    rows = sorted(agr["slots"].items(), key=lambda kv: (kv[0].split(".")[0], -(kv[1]["alpha"] if kv[1]["alpha"] is not None else -9)))
    L += [table([[s, v["n"], fmt(v["alpha"]), fmt(v["agree"]), fmt(v["jaccard"])] for s, v in rows],
                ["slot", "n pairs", "α", "% identical", "mean Jaccard"])]
    L += ["", "## 3. Coder A against coder B (judgements)", ""]
    j = agr["judgement"]
    L += [f"- Judgement on elements judged by both: n = {j['n']}, α = {fmt(j['alpha'])}, identical = {fmt(j['agree'])}"]
    for k, v in j["by_kind"].items():
        L.append(f"  - {k}: n = {v['n']}, α = {fmt(v['alpha'])}")
    L += [f"- Disagreements (A|B): " + ", ".join(f"{k} ×{n}" for k, n in j["confusion"].most_common() if k.split("|")[0] != k.split("|")[1])]
    L += [f"- fate_earned: n = {agr['fate_earned']['n']}, α = {fmt(agr['fate_earned']['alpha'])}"]
    L += [f"- scientist_ethics: n = {agr['scientist_ethics']['n']}, α = {fmt(agr['scientist_ethics']['alpha'])}"]
    for k, v in agr["derived"].items():
        L.append(f"- {k}: n = {v['n']}, α = {fmt(v['alpha'])}, identical = {fmt(v['agree'])}")
    L += ["", table([[w, d["title"], d["participants"], d["actions"]] + [f"{a} / {b}" for a, b in d["derived"].values()]
                     for w, d in agr["per_work"].items()],
                    ["work", "title", "participants A/B/matched", "actions A/B/aligned"] + [f"{k} A / B" for k in DERIVED])]
    L += ["", "## 4. T1 against T2", ""]
    for level in ("leaf", "parent"):
        r = ten[f"T1_T2_{level}"]
        L += [f"- {level} level: tensions listed T1 = {r['count_T1']}, T2 = {r['count_T2']}; presence α over all work × tension cells = {fmt(r['alpha'])}"]
    for key in ("mode", "answer", "centrality"):
        r = ten[f"T1_T2_{key}"]
        L += [f"- {key} (tensions both listed): n = {r['n']}, identical = {fmt(r['agree'])}, α = {fmt(r['alpha'])}; disagreements: "
              + ", ".join(f"{k} ×{n}" for k, n in r["confusion"].most_common(8))]
    L += ["", table([[t, v["a"], v["b"], v["both"], fmt(v["alpha"])] for t, v in ten["T1_T2_leaf"]["per"].items()],
                    ["tension", "T1", "T2", "both", "α presence"])]
    L += ["", "## 5. Computed against direct", ""]
    L += [f"Computed tensions: A = {ten['computed_count'].get('A')} over {ten['computed_works'].get('A')} codings, "
          f"B = {ten['computed_count'].get('B')} over {ten['computed_works'].get('B')}.", ""]
    rows = []
    for level in ("leaf", "parent"):
        for k in ("A", "B"):
            for g in ("T1", "T2", "T1∩T2", "T1∪T2"):
                r = ten[f"computed_{k}_vs_{g}_{level}"]
                rows.append([level, k, g, r["tp"], r["fp"], r["fn"], fmt(r["precision"]), fmt(r["recall"])])
    L += [table(rows, ["level", "computed", "against", "TP", "FP", "FN", "precision", "recall"])]
    L += ["", f"- Computed A against computed B, presence α: leaf {fmt(ten['computed_A_B_leaf']['alpha'])}, parent {fmt(ten['computed_A_B_parent']['alpha'])}"]
    for key in ("mode", "answer"):
        r = ten[f"computed_A_B_{key}"]
        L.append(f"- Computed A against B, {key}: n = {r['n']}, identical = {fmt(r['agree'])}")
        for k in ("A", "B"):
            for a in ANALYSTS:
                r = ten[f"computed_{k}_vs_{a}_{key}"]
                L.append(f"- Computed {k} against {a}, {key}: n = {r['n']}, identical = {fmt(r['agree'])}; "
                         + ", ".join(f"{x} ×{n}" for x, n in r["confusion"].most_common(5)))
    L += ["", "Per tension (leaf), computed against T1∩T2 (A | B):", ""]
    rows = []
    for t in ten["T1_T2_leaf"]["per"]:
        ra, rb = ten["computed_A_vs_T1∩T2_leaf"]["per"][t], ten["computed_B_vs_T1∩T2_leaf"]["per"][t]
        ru = ten["computed_A_vs_T1∪T2_leaf"]["per"][t]
        rows.append([t, ra["tp"] + ra["fn"], ru["tp"] + ru["fn"], f"{ra['tp']}/{ra['fp']}/{ra['fn']}", f"{rb['tp']}/{rb['fp']}/{rb['fn']}",
                     fmt(ra["precision"]), fmt(ra["recall"]), fmt(rb["precision"]), fmt(rb["recall"])])
    L += [table(rows, ["tension", "in T1∩T2", "in T1∪T2", "A TP/FP/FN", "B TP/FP/FN", "A prec", "A rec", "B prec", "B rec"])]
    L += ["", "Per work (leaf):", ""]
    L += [table([[w, agr["per_work"].get(w, {}).get("title", ""), " ".join(d["T1"]), " ".join(d["T2"]), " ".join(d["CA"]), " ".join(d["CB"])]
                 for w, d in ten["per_work"].items()], ["work", "title", "T1", "T2", "computed A", "computed B"])]
    L += ["", "## 6. New tensions proposed by the analysts", ""]
    for a in ANALYSTS:
        for w, items in ten["new"][a].items():
            for name, cent, poles in items:
                L.append(f"- {a} {w} ({cent}): **{name}** — {' · '.join(map(str, poles))}")
    L += ["", "## 7. central_conflict sentences", ""]
    for w, d in agr["per_work"].items():
        a, b = d["central_conflict"]
        L += [f"- **{w} {d['title']}**", f"  - A: {a}", f"  - B: {b}"]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", default="agents/codification/pilot")
    ap.add_argument("--out", default=None)
    ap.add_argument("--computed", default="computed", help="folder of compute_tensions.py output, under --pilot")
    args = ap.parse_args()
    pilot = Path(args.pilot)
    global COMPUTED
    COMPUTED = args.computed
    val = validate(pilot)
    agr = coder_agreement(pilot)
    ten = tensions(pilot)
    out = Path(args.out) if args.out else pilot / "comparison_tables.md"
    out.write_text(report(pilot, val, agr, ten))
    js = json.loads(json.dumps({"validation": {**val, "unknown_terms": {f"{k}={v}": n for (k, v), n in val["unknown_terms"].items()}},
                                "coders": agr, "tensions": ten}, default=str))
    out.with_suffix(".json").write_text(json.dumps(js, indent=1, ensure_ascii=False))
    print(f"wrote {out} and {out.with_suffix('.json')}")


if __name__ == "__main__":
    main()
