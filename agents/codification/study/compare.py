"""Compare study codings: validation, coder agreement, analyst agreement, computed vs direct.

Adapted from pilot/compare.py (same measures), with the folders as arguments and an adjudicated
reference (J1) for the tensions.

Usage (stage 1):
    uv run agents/codification/study/compare.py \
        --a agents/codification/study/stage1/A1 agents/codification/study/stage1/A2 agents/codification/study/stage1/A3 \
        --b agents/codification/study/stage1/B1 agents/codification/study/stage1/B2 agents/codification/study/stage1/B3 \
        --analysts agents/codification/study/stage1/T1 agents/codification/study/stage1/T2 \
        --reference agents/codification/study/stage1/J1 \
        --computed agents/codification/study/stage1/computed \
        --titles data/titles \
        --out agents/codification/study/stage1/comparison_tables.md

The i-th folder of --a and the i-th of --b code the same works. --computed holds the output of
pilot/compute_tensions.py: one subfolder per coder folder, named as the coder folder. --reference
is optional (the pilot had none); --titles is optional (the site's portrayal values, read only by
the main session, after the coding).

Stage 2 (one A coder per work, B1/B2 on the reliability works, six tension batches):
    uv run agents/codification/study/compare.py --plan agents/codification/study/stage2/plan.json \
        --a agents/codification/study/stage2/A{1..12} --b agents/codification/study/stage2/B{1,2} \
        --analysts T1=<T1-b1>,<T1-b2>,... T2=<T2-b1>,... --reference J=<J-b1>,... \
        --computed agents/codification/study/stage2/computed --titles data/titles --out ...
A folder argument may be a group, LABEL=dir1,dir2,...: its files are pooled under LABEL. With
--plan, each coder folder is expected to hold the works the plan gives it, and A and B are paired by
work (not by folder position). --analysts and --computed are optional (without them the tension
sections are skipped: e.g. stage 2 A codings against stage 1b's A or B codings).

Stage 2 measures added: `direction` agreement on matched judged elements (overall and by kind);
`analyst_reading` against the derived `overall_portrayal` (per agent, with the works that differ);
series coded in units: judgements matched by unit, and the derived values compared per unit.

Krippendorff's alpha is nominal, two coders, pairable units only. A multi-valued slot is compared
as a set (alpha on the set as one value; mean Jaccard is also given).
"""

import argparse
import difflib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

# set in main() from the arguments: side -> list of folders; analysts and reference are folders
CODERS = {"A": [], "B": []}
ANALYSTS = []          # two folders
NAMES = {}             # folder -> short label (its basename)
REFERENCE = None       # adjudicator folder or None
COMPUTED = None        # folder of compute_tensions.py output
CODEBOOK = Path("agents/codification")
GROUPS = {}            # label Path -> list of folders pooled under it
PLAN = None            # stage 2 plan.json, or None
PERSON_TRAITS = ["manner", "practical_sense", "warmth", "fixation", "mental_state"]
EVIDENCE_SLOTS = PERSON_TRAITS + ["method", "attitude_to_own_work", "life_outside_work"]
ISSUES = {"presence", "number", "mode", "answer", "centrality", "missed"}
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
    """A hashable canonical value: lists become sorted tuples of canonical items; a one-item list of
    a plain value equals the plain value (one coder writes ["x"], another "x")."""
    if isinstance(v, list) and len(v) == 1 and not isinstance(v[0], (dict, list)):
        return "MISSING" if v[0] is None else str(v[0])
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


def gfile(ag, name):
    """The file `name` in a folder or group (the first folder that has it)."""
    dirs = GROUPS.get(ag, [ag])
    for d in dirs:
        if (d / name).exists():
            return d / name
    return dirs[0] / name


def gglob(ag, pattern):
    return sorted(p for d in GROUPS.get(ag, [ag]) for p in d.glob(pattern))


def parse_group(arg):
    """'LABEL=d1,d2' -> (Path(LABEL), [Path(d1), Path(d2)]); a plain folder is a group of itself."""
    if "=" in arg:
        label, dirs = arg.split("=", 1)
        return Path(label), [Path(d) for d in dirs.split(",") if d]
    return Path(arg), [Path(arg)]


def unit_key(u):
    return " ".join(re.findall(r"[a-z0-9]+", str(u).lower())) if u is not None else None


def reading_value(r):
    return r.get("value") if isinstance(r, dict) else r


def norm_name(s):
    s = s.lower()
    s = re.sub(r"\b(dr|mr|mrs|ms|prof|professor|the|of|a|an|and|captain|detective|agent)\b\.?", " ", s)
    return set(re.findall(r"[a-z0-9]+", s))


# ---------------------------------------------------------------- loading
def load_coder(coder):
    out = {}
    for sub in CODERS[coder]:
        for fp in sorted(sub.glob("*.facts.json")):
            wid = fp.name.split(".")[0]
            jp = sub / f"{wid}.judgements.json"
            out[wid] = {"agent": NAMES[sub], "facts": load(fp), "jud": load(jp) if jp.exists() else {}}
    return out


# ---------------------------------------------------------------- validation
def vocabulary():
    docs = [CODEBOOK / n for n in ("1_foundations.md", "2_facts.md", "3_judgements.md")]
    docs += [CODEBOOK / "pilot" / "format.md", CODEBOOK / "pilot" / "rulings.md"]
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


def expected_works(works):
    """folder -> expected work ids. A coder pair (i-th A, i-th B) is expected to code the union of
    the works either of them coded; the analysts and the reference, every work (--works or all)."""
    expected = {}
    if PLAN:
        for d in CODERS["A"] + CODERS["B"]:
            expected[d] = sorted(PLAN["coders"].get(NAMES[d], []))
        all_ids = sorted(works) if works else sorted({w for ws in PLAN["coders"].values() for w in ws})
    else:
        for fa, fb in zip(CODERS["A"], CODERS["B"]):
            ids = sorted({p.name.split(".")[0] for d in (fa, fb) for p in d.glob("*.json")})
            expected[fa], expected[fb] = ids, ids
        all_ids = sorted(works) if works else sorted({w for ws in expected.values() for w in ws})
    for t in ANALYSTS + ([REFERENCE] if REFERENCE else []):
        expected[t] = all_ids
    return expected, all_ids


def validate(works):
    vocab = vocabulary()
    report = {"parse_errors": [], "unknown_terms": Counter(), "nulls": [], "missing_files": [],
              "minimum_set_gaps": [], "counts": {}, "coverage": {}, "adjudication": {}, "format_gaps": []}
    expected, all_ids = expected_works(works)
    for side in ("A", "B"):
        covered = {p.name.split(".")[0] for d in CODERS[side] for p in d.glob("*.facts.json")}
        want = set(all_ids) if side == "A" or not PLAN else {w for d in CODERS["B"] for w in expected[d]}
        report["coverage"][side] = {"works": len(covered), "missing": sorted(want - covered),
                                    "extra": sorted(covered - want)}
    tension_dirs = set(ANALYSTS) | ({REFERENCE} if REFERENCE else set())
    for ag, ids in expected.items():
        suffixes = [".tensions.json"] if ag in tension_dirs else [".facts.json", ".judgements.json"]
        n_ok = 0
        for wid in ids:
            for suf in suffixes:
                fp = gfile(ag, f"{wid}{suf}")
                rel = f"{NAMES[ag]}/{fp.name}"
                if not fp.exists():
                    report["missing_files"].append(rel)
                    continue
                try:
                    d = load(fp)
                    n_ok += 1
                except json.JSONDecodeError as exc:
                    report["parse_errors"].append(f"{rel}: {exc}")
                    continue
                if re.search(r":\s*null\b", fp.read_text()):
                    report["nulls"].append(rel)
                if ag not in tension_dirs:
                    for k, v in walk_terms(d):
                        if v not in vocab and not re.fullmatch(r"[A-Z0-9_]+", v):
                            report["unknown_terms"][(k, v)] += 1
                if ag == REFERENCE:
                    adj = d.get("adjudication")
                    if not isinstance(adj, list):
                        report["adjudication"].setdefault("no_list", []).append(wid)
                    else:
                        for x in adj:
                            if x.get("issue") not in ISSUES:
                                report["adjudication"].setdefault("bad_issue", []).append(f"{wid}:{x.get('issue')}")
        report["counts"][NAMES[ag]] = n_ok
        for d in GROUPS.get(ag, [ag]):
            if not (d / "feedback.md").exists():
                report["missing_files"].append(f"{d.name}/feedback.md")
    # minimum set
    for ag in [a for a in expected if a not in tension_dirs]:
        for wid in expected[ag]:
            fp, jp = ag / f"{wid}.facts.json", ag / f"{wid}.judgements.json"
            if not (fp.exists() and jp.exists()):
                continue
            try:
                f, j = load(fp), load(jp)
            except json.JSONDecodeError:
                continue
            judged = {(x.get("element"), str(x.get("ref"))) for x in j.get("judgements", [])
                      if x.get("judgement") != "not_judged"}
            ag_name = NAMES[ag]
            for x in j.get("judgements", []):
                if x.get("direction") not in (1, -1, 0) or not x.get("direction_reason"):
                    report["format_gaps"].append(f"{ag_name}/{wid}: {x.get('element')} {x.get('ref')}: direction {x.get('direction')!r}, reason {'yes' if x.get('direction_reason') else 'no'}")
            if not reading_value(j.get("analyst_reading")):
                report["format_gaps"].append(f"{ag_name}/{wid}: no analyst_reading")
            if not isinstance(j.get("derived_by_unit"), dict):
                report["format_gaps"].append(f"{ag_name}/{wid}: derived_by_unit missing or not an object")
            if not j.get("central_conflict"):
                report["minimum_set_gaps"].append(f"{ag_name}/{wid}: no central_conflict")
            if "derived" not in j:
                report["minimum_set_gaps"].append(f"{ag_name}/{wid}: no derived")
            roles = {p["id"]: as_set(p.get("narrative_role", [])) for p in f.get("participants", [])}
            key_people = {pid for pid, r in roles.items() if r & {"protagonist", "antagonist"}}
            for pid in key_people:
                if ("participant", pid) not in judged:
                    report["minimum_set_gaps"].append(f"{ag_name}/{wid}: participant {pid} ({'/'.join(roles[pid])})")
            for a in f.get("actions", []):
                ags = as_set(a.get("agents", []))
                harm_other = any(o.get("valence") == "harm" and p.get("id") not in ags
                                 for p in a.get("patients", []) for o in p.get("outcomes", []))
                ends = any(o.get("domain") == "life" and o.get("valence") == "harm"
                           for p in a.get("patients", []) for o in p.get("outcomes", []))
                if ((ags & key_people and harm_other) or ends) and ("action", str(a.get("order"))) not in judged:
                    why = "ends a story (life harm)" if ends else "protagonist/antagonist harms another"
                    report["minimum_set_gaps"].append(f"{ag_name}/{wid}: action {a.get('order')} ({why})")
    return report


# ---------------------------------------------------------------- evidence: are the traits filled?
def evidence_fill():
    """Per side, how often the portrayal traits and other dialogue-dependent slots hold a value
    (not not_stated / not_applicable), over concrete participants with a person's mind; and how
    many actions are `argue`, and how many have motive or purpose not_stated."""
    out = {}
    empty = {"not_stated", "not_applicable", "MISSING"}
    for side in ("A", "B"):
        filled, total = Counter(), Counter()
        acts = Counter()
        for w, d in load_coder(side).items():
            for p in d["facts"].get("participants", []):
                if "abstract" in p or p.get("mind") != "person":
                    continue
                for s in EVIDENCE_SLOTS:
                    total[s] += 1
                    filled[s] += not as_set(p.get(s, "MISSING")) <= empty
            for a in d["facts"].get("actions", []):
                acts["actions"] += 1
                acts["argue"] += a.get("act") == "argue"
                acts["motive_not_stated"] += as_set(a.get("motive", "MISSING")) <= empty
                acts["purpose_not_stated"] += as_set(a.get("purpose", "MISSING")) <= empty
        out[side] = {"slots": {s: {"filled": filled[s], "n": total[s]} for s in EVIDENCE_SLOTS},
                     "traits_filled": sum(filled[s] for s in PERSON_TRAITS),
                     "traits_n": sum(total[s] for s in PERSON_TRAITS), "actions": dict(acts)}
    return out


# ---------------------------------------------------------------- the site's portrayal values
def site_portrayal(titles):
    """Derived overall_portrayal (each side) against data/titles/<id>.json evaluation.overall_portrayal."""
    rows = {}
    for side in ("A", "B"):
        for w, d in load_coder(side).items():
            fp = titles / f"{w}.json"
            site = "no_file"
            if fp.exists():
                ev = load(fp).get("evaluation", {}).get("overall_portrayal", {})
                site = ev.get("value", "no_value") if isinstance(ev, dict) else str(ev)
            r = rows.setdefault(w, {"title": d["facts"].get("title"), "site": site})
            r[side] = d["jud"].get("derived", {}).get("overall_portrayal")
    summary = {}
    for side in ("A", "B"):
        have = [r for r in rows.values() if r["site"] not in ("no_file", "no_value", "pending", "not_evaluated") and side in r]
        summary[side] = {"n": len(have), "match": sum(r[side] == r["site"] for r in have)}
    return {"rows": rows, "summary": summary}


# ---------------------------------------------------------------- the analyst's reading
def reading_vs_derived():
    """analyst_reading against the derived overall_portrayal, per agent (and per unit in a series
    coded in units). Lists the works where they differ."""
    out = {}
    for side in ("A", "B"):
        for w, d in load_coder(side).items():
            j = d["jud"]
            r = out.setdefault(d["agent"], {"n": 0, "differ": 0, "units_n": 0, "units_differ": 0, "works": []})
            der, rd = j.get("derived", {}).get("overall_portrayal"), reading_value(j.get("analyst_reading"))
            if rd is None:
                continue
            r["n"] += 1
            if der != rd:
                r["differ"] += 1
                why = j.get("analyst_reading", {}).get("reason") if isinstance(j.get("analyst_reading"), dict) else ""
                r["works"].append({"work": w, "title": d["facts"].get("title"), "derived": der, "reading": rd, "reason": why})
            for u, v in (j.get("derived_by_unit") or {}).items():
                ud, ur = v.get("overall_portrayal"), reading_value(v.get("analyst_reading"))
                if ur is None:
                    continue
                r["units_n"] += 1
                if ud != ur:
                    r["units_differ"] += 1
                    r["works"].append({"work": f"{w} [{u}]", "title": d["facts"].get("title"), "derived": ud, "reading": ur,
                                       "reason": v.get("analyst_reading", {}).get("reason") if isinstance(v.get("analyst_reading"), dict) else ""})
    return out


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
def coder_agreement():
    A, B = load_coder("A"), load_coder("B")
    works = sorted(set(A) & set(B))
    pairs = defaultdict(list)          # slot -> [(a, b)]
    jac = defaultdict(list)
    units = Counter()
    jud_pairs, jud_by_kind = [], defaultdict(list)
    dir_pairs, dir_by_kind = [], defaultdict(list)
    unit_derived = {k: [] for k in DERIVED}
    unit_rows = []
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
            # the same slots with the two "no value" sentinels merged (not_stated = not_applicable),
            # and by_omission as yes against not-yes
            no_val = lambda v: "NO_VALUE" if as_set(v if v is not None else "not_applicable") <= {"not_stated", "not_applicable"} else canon(v)
            pairs["action.technique(sentinels merged)"].append((no_val(x.get("technique")), no_val(y.get("technique"))))
            pairs["action.by_omission(yes/not)"].append((x.get("by_omission") == "yes", y.get("by_omission") == "yes"))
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
        # practice_at_end is a list of {of, value}: compare it with B's ids mapped, and as the set of values
        pa, pb = ca.get("practice_at_end"), cb.get("practice_at_end")
        if isinstance(pa, list) and isinstance(pb, list):
            ma = tuple(sorted((str(e.get("of")), str(e.get("value"))) for e in pa if isinstance(e, dict)))
            mb = tuple(sorted((mapb(e.get("of"), inv), str(e.get("value"))) for e in pb if isinstance(e, dict)))
            pairs["context.practice_at_end(ids mapped)"].append((ma, mb))
            va = tuple(sorted({str(e.get("value")) for e in pa if isinstance(e, dict)}))
            vb = tuple(sorted({str(e.get("value")) for e in pb if isinstance(e, dict)}))
            pairs["context.practice_at_end(values)"].append((va, vb))
        pairs["coding_basis"].append((canon(fa.get("coding_basis")), canon(fb.get("coding_basis"))))
        # judgements
        ja, jb = A[w]["jud"], B[w]["jud"]
        # judgements keyed by (unit, element, ref): in a series coded in units a participant can be
        # judged once per unit; elsewhere unit is None
        ea = {(unit_key(x.get("unit")), x.get("element"), str(x.get("ref"))): x for x in ja.get("judgements", [])}
        eb = {}
        for x in jb.get("judgements", []):
            el, ref = x.get("element"), str(x.get("ref"))
            if el == "action":
                ref = amap.get(ref, f"B:{ref}")
            elif el == "participant":
                ref = mapb(ref, inv)
            eb[(unit_key(x.get("unit")), el, ref)] = x
        both = set(ea) & set(eb)
        units["judged_A"] += len(ea)
        units["judged_B"] += len(eb)
        units["judged_both"] += len(both)
        for k in both:
            jud_pairs.append((ea[k].get("judgement"), eb[k].get("judgement")))
            jud_by_kind[k[1]].append((ea[k].get("judgement"), eb[k].get("judgement")))
            if ea[k].get("direction") is not None and eb[k].get("direction") is not None:
                da_, db_ = str(ea[k].get("direction")), str(eb[k].get("direction"))
                dir_pairs.append((da_, db_))
                dir_by_kind[k[1]].append((da_, db_))
        # series coded in units: the units each coder made, and the derived values per matched unit
        ua = {unit_key(u): v for u, v in (ja.get("derived_by_unit") or {}).items()}
        ub = {unit_key(u): v for u, v in (jb.get("derived_by_unit") or {}).items()}
        if ua or ub:
            unit_rows.append({"work": w, "title": fa.get("title"), "A": sorted(ua), "B": sorted(ub),
                              "matched": sorted(set(ua) & set(ub)),
                              "derived": {u: {k: (ua[u].get(k), ub[u].get(k)) for k in DERIVED} for u in sorted(set(ua) & set(ub))}})
            for u in set(ua) & set(ub):
                for k in DERIVED:
                    unit_derived[k].append((canon(ua[u].get(k)), canon(ub[u].get(k))))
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
        "direction": {"n": len(dir_pairs), "alpha": alpha_nominal(dir_pairs),
                      "agree": sum(a == b for a, b in dir_pairs) / len(dir_pairs) if dir_pairs else None,
                      "by_kind": {k: {"n": len(v), "alpha": alpha_nominal(v),
                                      "agree": sum(a == b for a, b in v) / len(v) if v else None} for k, v in dir_by_kind.items()},
                      "confusion": Counter(f"{a}|{b}" for a, b in dir_pairs if a != b)},
        "unit_coding": {"works": unit_rows,
                  "derived": {k: {"n": len(v), "alpha": alpha_nominal(v), "agree": sum(a == b for a, b in v) / len(v) if v else None}
                              for k, v in unit_derived.items()}},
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


def load_direct(folder):
    out = {}
    for fp in gglob(folder, "*.tensions.json"):
        d = load(fp)
        w = d.get("imdb_id", fp.name.split(".")[0])
        out[w] = {renumber(t["tension"]): t for t in d.get("tensions", []) if t.get("tension") != "new"}
        out[w]["_new"] = [t for t in d.get("tensions", []) if t.get("tension") == "new"]
        out[w]["_absent"] = {renumber(str(x.get("tension"))) for x in d.get("considered_absent", [])}
        out[w]["_adjudication"] = d.get("adjudication", [])
    return out


def load_computed(coder_dir):
    out = {}
    for fp in sorted((COMPUTED / NAMES[coder_dir]).glob("*.computed.json")):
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


TENS = ["1.1", "1.2", "1.2.1", "1.3", "1.4", "1.5", "2.1", "2.1.1", "2.2", "2.3", "2.3.1",
        "2.4", "2.5", "2.6", "2.7", "2.8", "2.9", "3", "4.1", "4.2", "5.1", "5.2", "5.3", "5.4", "5.5",
        "5.6", "6", "7.1", "7.2", "7.3"]


def tensions():
    # the numbering since 2026-12-11 (2.2.1 is now 7.2); older files are read with that mapping
    PARENTS = sorted({parent(t) for t in TENS}, key=lambda s: [int(x) for x in s.split(".")])
    t1, t2 = (NAMES[a] for a in ANALYSTS)
    T = {NAMES[a]: load_direct(a) for a in ANALYSTS}
    ref = NAMES[REFERENCE] if REFERENCE else None
    if ref:
        T[ref] = load_direct(REFERENCE)
    works = sorted(set(T[t1]) & set(T[t2]))
    res = {"works": works, "analysts": [t1, t2], "reference": ref}
    for level, uni in (("leaf", TENS), ("parent", PARENTS)):
        s1, s2 = sets_of(T[t1], level), sets_of(T[t2], level)
        a, per = presence_agreement(s1, s2, works, uni)
        res[f"analysts_{level}"] = {"alpha": a, "per": per,
                                    "count_a": sum(len(s1[w]) for w in works), "count_b": sum(len(s2[w]) for w in works),
                                    "count_both": sum(len(s1[w] & s2[w]) for w in works)}
    for key in ("mode", "answer", "centrality"):
        res[f"analysts_{key}"] = attr_agreement(T[t1], T[t2], works, key)
    res["new"] = {a: {w: [(t.get("name"), t.get("centrality"), [p.get("as_staged") for p in t.get("poles", [])]) for t in T[a][w]["_new"]]
                      for w in works if T[a].get(w, {}).get("_new")} for a in T}
    # the reference against each analyst, and the adjudications
    if ref:
        sr = sets_of(T[ref], "leaf")
        res["reference_count"] = sum(len(sr.get(w, set())) for w in works)
        res["reference_works"] = len([w for w in works if w in T[ref]])
        for a in (t1, t2):
            alpha, _ = presence_agreement(sets_of(T[a], "leaf"), sr, works, TENS)
            res[f"{a}_vs_ref_presence"] = alpha
            res[f"{a}_vs_ref_prf"] = {k: v for k, v in prf(sets_of(T[a], "leaf"), sr, works, TENS).items() if k != "per"}
            for key in ("mode", "answer", "centrality"):
                res[f"{a}_vs_ref_{key}"] = attr_agreement(T[a], T[ref], works, key)
        adj = [x for w in works for x in T[ref].get(w, {}).get("_adjudication", [])]
        res["adjudication"] = {"n": len(adj), "by_issue": Counter(x.get("issue") for x in adj),
                               "by_tension": Counter(str(x.get("tension")) for x in adj),
                               "items": {w: T[ref].get(w, {}).get("_adjudication", []) for w in works}}
        s1, s2 = sets_of(T[t1], "leaf"), sets_of(T[t2], "leaf")
        res["reference_vs_union"] = {
            "kept_from_both": sum(len(sr.get(w, set()) & s1[w] & s2[w]) for w in works),
            "kept_from_one": sum(len(sr.get(w, set()) & (s1[w] ^ s2[w])) for w in works),
            "dropped_from_one": sum(len((s1[w] ^ s2[w]) - sr.get(w, set())) for w in works),
            "dropped_from_both": sum(len((s1[w] & s2[w]) - sr.get(w, set())) for w in works),
            "added": sum(len(sr.get(w, set()) - s1[w] - s2[w]) for w in works)}
    # computed
    C = {}
    for side in ("A", "B"):
        C[side] = {}
        for d in CODERS[side]:
            if COMPUTED and (COMPUTED / NAMES[d]).exists():
                C[side].update(load_computed(d))
    res["computed_count"] = {k: sum(len(v) for v in C[k].values()) for k in C}
    res["computed_works"] = {k: len(C[k]) for k in C}
    golds = {}
    for level, uni in (("leaf", TENS), ("parent", PARENTS)):
        sc = {k: sets_of(C[k], level) for k in C}
        s1, s2 = sets_of(T[t1], level), sets_of(T[t2], level)
        g = {t1: s1, t2: s2, "∩": {w: s1.get(w, set()) & s2.get(w, set()) for w in works},
             "∪": {w: s1.get(w, set()) | s2.get(w, set()) for w in works}}
        if ref:
            g[ref] = sets_of(T[ref], level)
        golds[level] = list(g)
        # each computed side is scored only on the works its coders coded (in stage 2, B coded 10)
        cw = {k: [w for w in works if w in C[k]] for k in C}
        for k in C:
            for gname, gold in g.items():
                res[f"computed_{k}_vs_{gname}_{level}"] = prf(sc[k], gold, cw[k], uni)
        a, per = presence_agreement(sc["A"], sc["B"], [w for w in works if w in C["A"] and w in C["B"]], uni)
        res[f"computed_A_B_{level}"] = {"alpha": a, "per": per}
    res["golds"] = golds
    for k in C:
        for a in T:
            for key in ("mode", "answer"):
                res[f"computed_{k}_vs_{a}_{key}"] = attr_agreement(C[k], T[a], works, key)
    for key in ("mode", "answer"):
        res[f"computed_A_B_{key}"] = attr_agreement(C["A"], C["B"], works, key)
    res["computed_mode_dist"] = {k: Counter(t.get("mode") for v in C[k].values() for t in v.values()) for k in C}
    res["computed_answer_dist"] = {k: Counter(t.get("answer") for v in C[k].values() for t in v.values()) for k in C}
    res["direct_mode_dist"] = {a: Counter(t.get("mode") for w in works for tt, t in T[a].get(w, {}).items()
                                          if not tt.startswith("_")) for a in T}
    # central tensions recalled, and over-firing against the measurement (the reference, else the union)
    gname = ref or "∪"
    gold = sets_of(T[ref], "leaf") if ref else {w: sets_of(T[t1], "leaf")[w] | sets_of(T[t2], "leaf")[w] for w in works}
    if ref:
        central = {(w, t) for w in works for t, x in T[ref].get(w, {}).items()
                   if not t.startswith("_") and x.get("centrality") == "central"}
    else:
        central = {(w, t) for w in works for t in TENS
                   if T[t1][w].get(t, {}).get("centrality") == "central" and T[t2][w].get(t, {}).get("centrality") == "central"}
    res["central"] = {"gold": gname, "n": len(central)}
    for k in C:
        sc = sets_of(C[k], "leaf")
        mine = {(w, t) for w, t in central if w in C[k]}
        hit = {(w, t) for w, t in mine if t in sc.get(w, set())}
        res["central"][k] = len(hit)
        res["central"][f"n_{k}"] = len(mine)
        res["central"][f"missed_{k}"] = sorted(mine - hit)
    # missed by every coding of the work (A alone where B did not code it)
    res["central"]["missed_both"] = sorted(x for x in res["central"]["missed_A"]
                                           if x[0] not in C["B"] or x in set(res["central"]["missed_B"]))
    over = Counter()
    over_rejected = 0
    for side in C:
        for w, v in C[side].items():
            for t in v:
                if w in gold and t not in gold[w]:
                    over[t] += 1
                    over_rejected += any(t in T[a].get(w, {}).get("_absent", set()) for a in (t1, t2))
    res["over_firing"] = {"gold": gname, "by_tension": over, "total": sum(over.values()), "considered_absent": over_rejected}
    res["per_work"] = {w: {**{a: sorted(sets_of(T[a], "leaf").get(w, set())) for a in T},
                           "CA": sorted(sets_of(C["A"], "leaf").get(w, set())), "CB": sorted(sets_of(C["B"], "leaf").get(w, set()))}
                       for w in works}
    return res


# ---------------------------------------------------------------- report
def table(rows, header):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
    return "\n".join(out)


def report(val, agr, ten, ev, site, title, rvd=None):
    t1, t2 = ten["analysts"] if ten else (None, None)
    ref = ten["reference"] if ten else None
    L = [f"# {title}: computed comparison tables", "", "Generated by `study/compare.py`; interpreted in `results.md`.", ""]
    L += ["## 1. Validation", ""]
    L += [f"- Files parsed per agent: {val['counts']}"]
    L += [f"- Coverage per side: {val['coverage']}"]
    L += [f"- Missing files: {val['missing_files'] or 'none'}"]
    L += [f"- Parse errors: {val['parse_errors'] or 'none'}"]
    L += [f"- Files with JSON null: {val['nulls'] or 'none'}"]
    if ref:
        L += [f"- Adjudication list problems: {val['adjudication'] or 'none'}"]
    L += [f"- Terms not found in the documents ({sum(val['unknown_terms'].values())} uses, {len(val['unknown_terms'])} distinct):"]
    for (k, v), n in val["unknown_terms"].most_common(60):
        L.append(f"  - `{k}` = `{v}` ×{n}")
    L += [f"- Format gaps (direction, direction_reason, analyst_reading, derived_by_unit; {len(val['format_gaps'])}):"]
    L += [f"  - {g}" for g in val["format_gaps"][:80]]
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
    L += ["", "### Evidence: dialogue-dependent slots filled (participants with a person's mind)", ""]
    L += [table([[s] + [f"{ev[k]['slots'][s]['filled']}/{ev[k]['slots'][s]['n']}" for k in ("A", "B")] for s in EVIDENCE_SLOTS]
                + [["five traits together"] + [f"{ev[k]['traits_filled']}/{ev[k]['traits_n']} ({100 * ev[k]['traits_filled'] / max(1, ev[k]['traits_n']):.1f}%)" for k in ("A", "B")]]
                + [[f"actions: {x}"] + [str(ev[k]["actions"].get(x, 0)) for k in ("A", "B")] for x in ("actions", "argue", "motive_not_stated", "purpose_not_stated")],
                ["slot", "A filled/n", "B filled/n"])]
    L += ["", "## 3. Coder A against coder B (judgements)", ""]
    j = agr["judgement"]
    L += [f"- Judgement on elements judged by both: n = {j['n']}, α = {fmt(j['alpha'])}, identical = {fmt(j['agree'])}"]
    for k, v in j["by_kind"].items():
        L.append(f"  - {k}: n = {v['n']}, α = {fmt(v['alpha'])}")
    L += [f"- Disagreements (A|B): " + ", ".join(f"{k} ×{n}" for k, n in j["confusion"].most_common() if k.split("|")[0] != k.split("|")[1])]
    dr = agr["direction"]
    L += [f"- Direction on elements judged by both: n = {dr['n']}, α = {fmt(dr['alpha'])}, identical = {fmt(dr['agree'])}"]
    for k, v in dr["by_kind"].items():
        L.append(f"  - {k}: n = {v['n']}, α = {fmt(v['alpha'])}, identical = {fmt(v['agree'])}")
    L += [f"  - Disagreements (A|B): " + (", ".join(f"{k} ×{n}" for k, n in dr["confusion"].most_common()) or "none")]
    L += [f"- fate_earned: n = {agr['fate_earned']['n']}, α = {fmt(agr['fate_earned']['alpha'])}"]
    L += [f"- scientist_ethics: n = {agr['scientist_ethics']['n']}, α = {fmt(agr['scientist_ethics']['alpha'])}"]
    for k, v in agr["derived"].items():
        L.append(f"- {k}: n = {v['n']}, α = {fmt(v['alpha'])}, identical = {fmt(v['agree'])}")
    L += ["", table([[w, d["title"], d["participants"], d["actions"]] + [f"{a} / {b}" for a, b in d["derived"].values()]
                     for w, d in agr["per_work"].items()],
                    ["work", "title", "participants A/B/matched", "actions A/B/aligned"] + [f"{k} A / B" for k in DERIVED])]
    if agr["unit_coding"]["works"]:
        L += ["", "### Series coded in units", ""]
        for r in agr["unit_coding"]["works"]:
            L.append(f"- {r['work']} {r['title']}: A units {r['A']}; B units {r['B']}; matched {r['matched']}")
            for u, dv in r["derived"].items():
                L.append(f"  - [{u}] " + "; ".join(f"{k} {a} / {b}" for k, (a, b) in dv.items()))
        for k, v in agr["unit_coding"]["derived"].items():
            L.append(f"- per unit, {k}: n = {v['n']}, α = {fmt(v['alpha'])}, identical = {fmt(v['agree'])}")
    if rvd:
        L += ["", "### analyst_reading against the derived overall_portrayal (every coding)", ""]
        L += [table([[a, r["n"], r["differ"], r["units_n"], r["units_differ"]] for a, r in sorted(rvd.items(), key=lambda kv: (kv[0][0], int(re.sub(r"\D", "", kv[0]) or 0)))],
                    ["agent", "works", "reading ≠ derived", "units", "units: reading ≠ derived"])]
        tot, dif = sum(r["n"] for r in rvd.values()), sum(r["differ"] for r in rvd.values())
        L += ["", f"Overall: {dif} of {tot} works differ.", ""]
        L += [table([[a, x["work"], x["title"], x["derived"], x["reading"], x["reason"]] for a, r in rvd.items() for x in r["works"]],
                    ["agent", "work", "title", "derived", "reading", "reason"])]
    if site:
        L += ["", "### Derived overall_portrayal against the site (data/titles, read after the coding)", ""]
        L += [f"- A matches the site in {site['summary']['A']['match']} of {site['summary']['A']['n']}; "
              f"B in {site['summary']['B']['match']} of {site['summary']['B']['n']} (works with a site value)."]
        L += ["", table([[w, r["title"], r["site"], r.get("A"), r.get("B")] for w, r in sorted(site["rows"].items())],
                        ["work", "title", "site", "A", "B"])]
    if not ten:
        L += ["", "## 7. central_conflict sentences", ""]
        for w, d in agr["per_work"].items():
            a, b = d["central_conflict"]
            L += [f"- **{w} {d['title']}**", f"  - A: {a}", f"  - B: {b}"]
        return "\n".join(L) + "\n"
    L += ["", f"## 4. {t1} against {t2}", ""]
    for level in ("leaf", "parent"):
        r = ten[f"analysts_{level}"]
        L += [f"- {level} level: tensions listed {t1} = {r['count_a']}, {t2} = {r['count_b']}, both = {r['count_both']}; "
              f"presence α over all work × tension cells = {fmt(r['alpha'])}"]
    for key in ("mode", "answer", "centrality"):
        r = ten[f"analysts_{key}"]
        L += [f"- {key} (tensions both listed): n = {r['n']}, identical = {fmt(r['agree'])}, α = {fmt(r['alpha'])}; disagreements: "
              + ", ".join(f"{k} ×{n}" for k, n in r["confusion"].most_common(8))]
    L += ["", table([[t, v["a"], v["b"], v["both"], fmt(v["alpha"])] for t, v in ten["analysts_leaf"]["per"].items()],
                    ["tension", t1, t2, "both", "α presence"])]
    if ref:
        L += ["", f"## 4b. The adjudicated reference ({ref})", ""]
        L += [f"- {ref} lists {ten['reference_count']} tensions over {ten['reference_works']} works."]
        L += [f"- Against the analysts' lists: {ten['reference_vs_union']}"]
        for a in (t1, t2):
            p = ten[f"{a}_vs_ref_prf"]
            L += [f"- {a} against {ref}: presence α {fmt(ten[f'{a}_vs_ref_presence'])}, precision {fmt(p['precision'])}, recall {fmt(p['recall'])}; "
                  + "; ".join(f"{key} identical {fmt(ten[f'{a}_vs_ref_{key}']['agree'])}" for key in ("mode", "answer", "centrality"))]
        adj = ten["adjudication"]
        L += [f"- Adjudications: {adj['n']}; by issue: " + ", ".join(f"{k} ×{n}" for k, n in adj["by_issue"].most_common())]
        L += ["- By tension: " + ", ".join(f"{k} ×{n}" for k, n in adj["by_tension"].most_common())]
    L += ["", "## 5. Computed against direct", ""]
    L += [f"Computed tensions: A = {ten['computed_count'].get('A')} over {ten['computed_works'].get('A')} codings, "
          f"B = {ten['computed_count'].get('B')} over {ten['computed_works'].get('B')}.", ""]
    rows = []
    for level in ("leaf", "parent"):
        for k in ("A", "B"):
            for g in ten["golds"][level]:
                r = ten[f"computed_{k}_vs_{g}_{level}"]
                rows.append([level, k, g, r["tp"], r["fp"], r["fn"], fmt(r["precision"]), fmt(r["recall"])])
    L += [table(rows, ["level", "computed", "against", "TP", "FP", "FN", "precision", "recall"])]
    L += ["", f"- Computed A against computed B, presence α: leaf {fmt(ten['computed_A_B_leaf']['alpha'])}, parent {fmt(ten['computed_A_B_parent']['alpha'])}"]
    L += [f"- Mode distribution, computed: {dict(ten['computed_mode_dist'])}; direct: {dict(ten['direct_mode_dist'])}"]
    L += [f"- Answer distribution, computed: {dict(ten['computed_answer_dist'])}"]
    for key in ("mode", "answer"):
        r = ten[f"computed_A_B_{key}"]
        L.append(f"- Computed A against B, {key}: n = {r['n']}, identical = {fmt(r['agree'])}")
        for k in ("A", "B"):
            for a in [t1, t2] + ([ref] if ref else []):
                r = ten[f"computed_{k}_vs_{a}_{key}"]
                L.append(f"- Computed {k} against {a}, {key}: n = {r['n']}, identical = {fmt(r['agree'])}; "
                         + ", ".join(f"{x} ×{n}" for x, n in r["confusion"].most_common(5)))
    c = ten["central"]
    L += [f"- Central tensions ({c['gold']}): {c['n']}; recalled by computed A {c.get('A')} of {c.get('n_A')}, B {c.get('B')} of {c.get('n_B')} (each over the works it coded); "
          f"missed by every coding of the work: {', '.join(f'{w} {t}' for w, t in c['missed_both']) or 'none'}"]
    o = ten["over_firing"]
    L += [f"- Over-firing (computed where {o['gold']} has no such tension, summed over coder folders): {o['total']}, "
          f"of which an analyst weighed and rejected {o['considered_absent']}; by tension: "
          + ", ".join(f"{t} ×{n}" for t, n in o["by_tension"].most_common())]
    g = ref or "∪"
    L += ["", f"Per tension (leaf), computed against {g} (A | B):", ""]
    rows = []
    for t in TENS:
        ra, rb = ten[f"computed_A_vs_{g}_leaf"]["per"][t], ten[f"computed_B_vs_{g}_leaf"]["per"][t]
        ru = ten["computed_A_vs_∪_leaf"]["per"][t]
        rows.append([t, ra["tp"] + ra["fn"], ru["tp"] + ru["fn"], f"{ra['tp']}/{ra['fp']}/{ra['fn']}", f"{rb['tp']}/{rb['fp']}/{rb['fn']}",
                     fmt(ra["precision"]), fmt(ra["recall"]), fmt(rb["precision"]), fmt(rb["recall"])])
    L += [table(rows, ["tension", f"in {g}", f"in {t1}∪{t2}", "A TP/FP/FN", "B TP/FP/FN", "A prec", "A rec", "B prec", "B rec"])]
    L += ["", "Per work (leaf):", ""]
    cols = [t1, t2] + ([ref] if ref else [])
    L += [table([[w, agr["per_work"].get(w, {}).get("title", "")] + [" ".join(d[a]) for a in cols] + [" ".join(d["CA"]), " ".join(d["CB"])]
                 for w, d in ten["per_work"].items()], ["work", "title"] + cols + ["computed A", "computed B"])]
    L += ["", "## 6. New tensions proposed", ""]
    for a, by_work in ten["new"].items():
        for w, items in by_work.items():
            for name, cent, poles in items:
                L.append(f"- {a} {w} ({cent}): **{name}** — {' · '.join(map(str, poles))}")
    L += ["", "## 7. central_conflict sentences", ""]
    for w, d in agr["per_work"].items():
        a, b = d["central_conflict"]
        L += [f"- **{w} {d['title']}**", f"  - A: {a}", f"  - B: {b}"]
    return "\n".join(L) + "\n"


def main():
    global ANALYSTS, REFERENCE, COMPUTED, CODEBOOK, PLAN
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", nargs="+", required=True, help="coder A folders")
    ap.add_argument("--b", nargs="+", required=True, help="coder B folders, in the same order as --a")
    ap.add_argument("--analysts", nargs=2, default=None, help="the two tension analysts' folders (or LABEL=d1,d2 groups)")
    ap.add_argument("--reference", default=None, help="the adjudicator's folder or group (the measurement)")
    ap.add_argument("--computed", default=None, help="compute_tensions.py output folder")
    ap.add_argument("--plan", default=None, help="stage 2 plan.json: the works expected of each coder folder")
    ap.add_argument("--codebook", default="agents/codification", help="where the coding documents are")
    ap.add_argument("--titles", default=None, help="data/titles, for the site's portrayal values")
    ap.add_argument("--works", nargs="*", default=None, help="expected work ids (default: all coded)")
    ap.add_argument("--title", default="Study stage 1")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    PLAN = json.loads(Path(args.plan).read_text()) if args.plan else None
    if len(args.a) != len(args.b) and not PLAN:
        ap.error("--a and --b need the same number of folders (or give --plan)")
    if bool(args.analysts) != bool(args.computed):
        ap.error("--analysts and --computed go together")
    CODERS["A"], CODERS["B"] = [Path(p) for p in args.a], [Path(p) for p in args.b]
    ANALYSTS = []
    for g in args.analysts or []:
        label, dirs = parse_group(g)
        ANALYSTS.append(label)
        GROUPS[label] = dirs
    REFERENCE = None
    if args.reference:
        REFERENCE, dirs = parse_group(args.reference)
        GROUPS[REFERENCE] = dirs
    COMPUTED, CODEBOOK = (Path(args.computed) if args.computed else None), Path(args.codebook)
    for p in CODERS["A"] + CODERS["B"] + ANALYSTS + ([REFERENCE] if REFERENCE else []):
        NAMES[p] = p.name
    val = validate(args.works)
    agr = coder_agreement()
    ev = evidence_fill()
    site = site_portrayal(Path(args.titles)) if args.titles else None
    ten = tensions() if ANALYSTS else None
    rvd = reading_vs_derived()
    out = Path(args.out)
    out.write_text(report(val, agr, ten, ev, site, args.title, rvd))
    js = json.loads(json.dumps({"validation": {**val, "unknown_terms": {f"{k}={v}": n for (k, v), n in val["unknown_terms"].items()}},
                                "coders": agr, "evidence": ev, "site": site, "tensions": ten, "reading_vs_derived": rvd}, default=str))
    out.with_suffix(".json").write_text(json.dumps(js, indent=1, ensure_ascii=False))
    print(f"wrote {out} and {out.with_suffix('.json')}")


if __name__ == "__main__":
    main()
