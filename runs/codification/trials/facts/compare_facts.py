"""Compare two blind fact codings of the same works, and each with the old coding.

Usage: uv run compare_facts.py [--round round1] [--coders F1 F2] [--no-old]

Coders split a story into different actions, so actions are never matched one by one. The
comparison looks where later passes read the facts:
- practitioners (`derive_common.practitioner_acts`: agents and instigators of genetic acts,
  helps declined left out), by participant name;
- protagonists and antagonists (`Facts.minimum_set`), by name;
- research-purpose classes of the practitioners' acts (`derive_common.act_classes`);
- techniques, traits and the acts of genetic actions present per work (sets);
- `story_end` (participant, fate), participants matched by name;
- context facets and `coding_basis`;
- consent and outcomes of the main acts (genetic `create`, `modify`, `use`), keyed by
  (act, patient matched by name);
- `experimental` acts, keyed the same way;
- the tags `derive_tags.py` derives from the facts (conflict tags left out: no conflicts here).

Agreement: Krippendorff's α (nominal), the hand-written one of `tags/compare_tags.py`. Sets are
compared as yes/no items over the union of both coders' items in each work (each work weighted
1, as in the tags trial), plus the Jaccard index per work. The old coding (path in
`judgements/works.json`, made under `2_facts.md` draft 13) is a third reading: how far each coder
is from it says what the new sheet changes.

Writes `<round>/comparison.json`, `<round>/comparison.md` and `<round>/validation.json`.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRIALS = HERE.parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(TRIALS / "judgements"))
sys.path.insert(0, str(TRIALS / "tags"))

sys.path.insert(0, next(str(p / "code/codification") for p in Path(__file__).resolve().parents if (p / "code/codification").is_dir()))
import derive_common as dc  # noqa: E402
import derive_tags as dt  # noqa: E402
from compare_tags import alpha  # noqa: E402

NA = "not_applicable"
SENT = {"none", "not_stated", NA, "unknown", ""}
WORKS = ["tt3967856", "tt1334260", "tt21209692", "tt0098107",
         "tt0388629", "tt0088960", "tt0083959", "tt0901230"]
CONTEXT = ("based_on_real_events", "time", "regime", "access", "realism", "register", "social_axis")
MAIN_ACTS = {"create", "modify", "use"}
FATES = {"death", "transformation", "captivity", "freedom", "gain", "loss"}
FACT_TAGS = ("cloning", "genetic_engineering", "evolution", "mutants", "predictive_testing",
             "dna_identification", "gene_therapy", "engineered_pathogens", "hereditary_disease",
             "eugenics", "genetic_discrimination", "human_enhancement", "donor_conception",
             "based_on_true_story", "dystopia", "anthology", "human_experimentation",
             "animal_experimentation")
TOP_KEYS = ("imdb_id", "title", "coder", "central_conflict", "units", "participants", "actions",
            "relations", "context", "coding_basis", "amendments", "proposals", "doubts")


def as_list(x):
    return dc.as_list(x)


# ----------------------------------------------------------------------------------- names

STOP = {"the", "a", "an", "of", "dr", "doctor", "mr", "mrs", "miss", "professor", "prof"}


def norm_name(s: str) -> str:
    s = re.sub(r"\(.*?\)", " ", str(s).lower())
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return " ".join(w for w in s.split() if w not in STOP)


def name_sim(a: str, b: str) -> float:
    na, nb = norm_name(a), norm_name(b)
    if not na or not nb:
        return 0.0
    if na == nb:
        return 1.0
    ta, tb = set(na.split()), set(nb.split())
    if ta <= tb or tb <= ta:
        return 0.9
    jac = len(ta & tb) / len(ta | tb)
    return max(jac, difflib.SequenceMatcher(None, na, nb).ratio() * 0.9)


def match_names(a: list[str], b: list[str], threshold=0.6) -> dict[str, str]:
    """Greedy one-to-one match of two lists of names: {name_a: name_b}."""
    pairs = sorted(((name_sim(x, y), x, y) for x in a for y in b), reverse=True)
    out, used = {}, set()
    for s, x, y in pairs:
        if s < threshold:
            break
        if x in out or y in used:
            continue
        out[x] = y
        used.add(y)
    return out


# ------------------------------------------------------------------------------ validation

def validate(data: dict, imdb_id: str) -> list[str]:
    """Structural checks of the new format (a first cut of code/validate_coding.py)."""
    errs = []
    if data.get("imdb_id") != imdb_id:
        errs.append(f"imdb_id {data.get('imdb_id')!r} is not {imdb_id}")
    for k in TOP_KEYS:
        if k not in data:
            errs.append(f"missing top-level key {k}")
    errs += [f"null at {p}" for p in dc.find_nulls(data)]
    parts = {p.get("id"): p for p in as_list(data.get("participants")) if isinstance(p, dict)}
    orders = [a.get("order") for a in as_list(data.get("actions")) if isinstance(a, dict)]
    if len(orders) != len(set(orders)):
        errs.append("duplicate action orders")
    acts = {a.get("order"): a for a in as_list(data.get("actions")) if isinstance(a, dict)}
    labels = {u.get("label") for u in as_list(data.get("units")) if isinstance(u, dict)}
    for u in as_list(data.get("units")):
        if not isinstance(u, dict) or u.get("kind") not in ("arc", "episode") or not u.get("central_conflict"):
            errs.append(f"unit {u!r}: needs label, kind arc|episode, central_conflict")
    ok_ids = set(parts) | SENT | {"the_work", "contested"}
    for o, a in acts.items():
        w = f"action {o}"
        for slot in ("agents", "instigator", "beneficiary"):
            for x in as_list(a.get(slot)):
                if x not in ok_ids:
                    errs.append(f"{w}: {slot} {x!r} is not a participant")
        for p in as_list(a.get("patients")):
            if not isinstance(p, dict) or p.get("id") not in parts:
                errs.append(f"{w}: patient {p.get('id') if isinstance(p, dict) else p!r} is not a participant")
        for c in as_list(a.get("caused_by")):
            if c not in acts:
                errs.append(f"{w}: caused_by {c} is not an action")
        u = a.get("unit", NA)
        if labels and u not in labels:
            errs.append(f"{w}: unit {u!r} not in units")
        if not labels and u != NA:
            errs.append(f"{w}: unit {u!r} but the work has no units")
        if a.get("act") == "argue" and (
                [t for t in as_list(a.get("technique")) if t != NA] or
                [t for t in as_list(a.get("trait")) if t != "none"]):
            errs.append(f"{w}: an argue is never genetic: technique not_applicable, trait none")
        if a.get("experimental") not in ("yes", "no"):
            errs.append(f"{w}: experimental {a.get('experimental')!r}")
    for pid, p in parts.items():
        if "abstract" in p:
            continue
        for se in as_list(p.get("story_end")):
            o = se.get("action") if isinstance(se, dict) else None
            if o not in acts:
                errs.append(f"{pid}: story_end action {o} is not an action")
                continue
            a = acts[o]
            ids = set(as_list(a.get("agents"))) | {q.get("id") for q in as_list(a.get("patients")) if isinstance(q, dict)}
            if pid not in ids:
                errs.append(f"{pid}: not agent or patient of its story_end action {o}")
            if se.get("fate") not in FATES:
                errs.append(f"{pid}: fate {se.get('fate')!r}")
        if labels:
            pu = set(as_list(p.get("units")))
            if not pu <= labels:
                errs.append(f"{pid}: units {sorted(pu - labels)} not in units")
            for o, a in acts.items():
                ids = set(as_list(a.get("agents"))) | {q.get("id") for q in as_list(a.get("patients")) if isinstance(q, dict)}
                if pid in ids and a.get("unit") not in pu:
                    errs.append(f"{pid}: in action {o} of unit {a.get('unit')!r}, not in its units")
                    break
    return errs


# ------------------------------------------------------------------------------- profiles

def pname(F, pid):
    return F.parts.get(pid, {}).get("name", pid)


def profile(data: dict) -> dict:
    """What later passes read, keyed by names and values (not ids or orders)."""
    F = dc.Facts(data)
    units = sorted(F.units()) or [NA]
    prac, classes, pa = {}, {}, set()
    for u in units:
        for pid, d in dc.practitioner_acts(F, u).items():
            n = pname(F, pid)
            prac.setdefault(n, set()).update({"agent"} if d["agent"] else set())
            prac[n].update({"instigator"} if d["instigator"] else set())
            for a in d["agent"] + d["instigator"]:
                classes.setdefault(n, set()).update(dc.act_classes(a, dc.as_list(F.affiliation(pid))))
        pa.update(pname(F, x) for x in F.minimum_set(u)[0])
    gen = [a for a in F.actions.values() if dc.Facts.is_genetic(a)]

    def vals(slot, acts):
        return {v for a in acts for v in as_list(a.get(slot)) if v not in SENT}

    main = {}
    exp = set()
    for a in F.actions.values():
        for p in as_list(a.get("patients")):
            if not isinstance(p, dict) or p.get("role") in ("topic", "addressee"):
                continue
            key = (a.get("act"), pname(F, p.get("id")))
            if a.get("act") in MAIN_ACTS and dc.Facts.is_genetic(a):
                m = main.setdefault(key, {"consent": set(), "outcomes": set()})
                m["consent"].add(p.get("consent"))
                m["outcomes"].update(f"{o.get('domain')}:{o.get('valence')}"
                                     for o in as_list(p.get("outcomes")) if isinstance(o, dict))
            if a.get("experimental") == "yes":
                exp.add(key)
    ends = {}
    for pid, p in F.parts.items():
        for se in as_list(p.get("story_end")):
            if isinstance(se, dict):
                ends.setdefault(pname(F, pid), set()).add(se.get("fate"))
    ctx = {}
    for k in CONTEXT:
        v = data.get("context", {}).get(k, "missing")
        ctx[k] = "|".join(sorted(map(str, v))) if isinstance(v, list) and not any(isinstance(x, dict) for x in v) \
            else json.dumps(v, sort_keys=True) if isinstance(v, list) else str(v)
    try:
        tags = dt.derive_work(data, {"entries": []}, {}, list(FACT_TAGS))["tags"]
    except Exception as exc:  # report, go on
        tags = {"error": str(exc)}
    return {
        "practitioners": {k: sorted(v) for k, v in prac.items()},
        "practitioner_classes": {k: sorted(v) for k, v in classes.items()},
        "protagonists_antagonists": sorted(pa),
        "techniques": sorted(vals("technique", gen)),
        "traits": sorted(vals("trait", gen)),
        "genetic_acts": sorted({a.get("act") for a in gen}),
        "story_end": {k: sorted(v) for k, v in ends.items()},
        "context": ctx,
        "coding_basis": data.get("coding_basis", "missing"),
        "units": [u.get("label") for u in as_list(data.get("units")) if isinstance(u, dict)],
        "main_acts": {f"{k[0]} → {k[1]}": {"consent": sorted(map(str, v["consent"])),
                                           "outcomes": sorted(v["outcomes"])} for k, v in main.items()},
        "experimental": sorted(f"{k[0]} → {k[1]}" for k in exp),
        "tags": tags,
        "n_actions": len(F.actions),
        "n_genetic": len(gen),
        "n_participants": len(F.parts),
        "n_doubts": len(as_list(data.get("doubts"))),
        "n_proposals": len(as_list(data.get("proposals"))),
        "central_conflict": data.get("central_conflict", ""),
    }


# ----------------------------------------------------------------------------- comparison

def set_pairs(a: set, b: set) -> list[tuple]:
    return [(x in a, x in b) for x in sorted(a | b)]


def jaccard(a: set, b: set):
    return round(len(a & b) / len(a | b), 2) if a | b else 1.0


def name_set_pairs(a: list[str], b: list[str]):
    """Present/absent pairs over the union of two name lists, after matching names."""
    m = match_names(a, b)
    items = [(True, True)] * len(m)
    items += [(True, False)] * (len(a) - len(m))
    items += [(False, True)] * (len(b) - len(set(m.values())))
    return items, m


def keyed_by_name(da: dict, db: dict):
    """Match the keys of two dicts keyed by "act → name" or by name."""
    def split(k):
        return k.split(" → ", 1) if " → " in k else ("", k)
    out = []
    used = set()
    for ka in da:
        acta, na = split(ka)
        best = max(((name_sim(na, split(kb)[1]), kb) for kb in db
                    if split(kb)[0] == acta and kb not in used), default=(0, None))
        if best[0] >= 0.6:
            out.append((ka, best[1]))
            used.add(best[1])
    return out


def compare_pair(pa: dict, pb: dict) -> dict:
    """One work, two profiles: pair lists per item family and a readable diff."""
    r, diff = {}, {}
    items, m = name_set_pairs(list(pa["practitioners"]), list(pb["practitioners"]))
    r["practitioners"] = items
    diff["practitioners"] = {"only_a": sorted(set(pa["practitioners"]) - set(m)),
                             "only_b": sorted(set(pb["practitioners"]) - set(m.values())),
                             "matched": m}
    cls = []
    for x, y in m.items():
        cls += set_pairs(set(pa["practitioner_classes"].get(x, [])), set(pb["practitioner_classes"].get(y, [])))
    r["practitioner_classes"] = cls
    items, mp = name_set_pairs(pa["protagonists_antagonists"], pb["protagonists_antagonists"])
    r["protagonists_antagonists"] = items
    diff["protagonists_antagonists"] = {"only_a": sorted(set(pa["protagonists_antagonists"]) - set(mp)),
                                        "only_b": sorted(set(pb["protagonists_antagonists"]) - set(mp.values()))}
    for k in ("techniques", "traits", "genetic_acts"):
        a, b = set(pa[k]), set(pb[k])
        r[k] = set_pairs(a, b)
        diff[k] = {"only_a": sorted(a - b), "only_b": sorted(b - a), "jaccard": jaccard(a, b)}
    # story_end: participants with an ending in either coder, matched by name
    ea, eb = pa["story_end"], pb["story_end"]
    me = match_names(list(ea), list(eb))
    se_pairs, se_diff = [], []
    for x, y in me.items():
        se_pairs.append(("|".join(ea[x]), "|".join(eb[y])))
        if ea[x] != eb[y]:
            se_diff.append(f"{x}: {ea[x]} vs {eb[y]}")
    for x in set(ea) - set(me):
        se_pairs.append(("|".join(ea[x]), "no_end"))
        se_diff.append(f"{x}: {ea[x]} vs none")
    for y in set(eb) - set(me.values()):
        se_pairs.append(("no_end", "|".join(eb[y])))
        se_diff.append(f"{y}: none vs {eb[y]}")
    r["story_end"] = se_pairs
    diff["story_end"] = se_diff
    for k in CONTEXT:
        r[f"context.{k}"] = [(pa["context"][k], pb["context"][k])]
    r["coding_basis"] = [(pa["coding_basis"], pb["coding_basis"])]
    diff["context"] = {k: [pa["context"][k], pb["context"][k]] for k in CONTEXT
                       if pa["context"][k] != pb["context"][k]}
    if pa["coding_basis"] != pb["coding_basis"]:
        diff["context"]["coding_basis"] = [pa["coding_basis"], pb["coding_basis"]]
    # main acts: consent and outcomes where the (act, patient) key is in both
    keys = keyed_by_name(pa["main_acts"], pb["main_acts"])
    cons, outs, md = [], [], []
    for ka, kb in keys:
        ca, cb = pa["main_acts"][ka]["consent"], pb["main_acts"][kb]["consent"]
        cons.append(("|".join(ca), "|".join(cb)))
        oa, ob = set(pa["main_acts"][ka]["outcomes"]), set(pb["main_acts"][kb]["outcomes"])
        outs += set_pairs(oa, ob)
        if ca != cb or oa != ob:
            md.append(f"{ka}: consent {ca} vs {cb}; outcomes only A {sorted(oa - ob)}, only B {sorted(ob - oa)}")
    r["main_act_consent"] = cons
    r["main_act_outcomes"] = outs
    matched_a = {k for k, _ in keys}
    matched_b = {k for _, k in keys}
    diff["main_acts"] = {"differ": md,
                         "only_a": sorted(set(pa["main_acts"]) - matched_a),
                         "only_b": sorted(set(pb["main_acts"]) - matched_b)}
    xa, xb = pa["experimental"], pb["experimental"]
    mx = dict(keyed_by_name({k: 0 for k in xa}, {k: 0 for k in xb}))
    r["experimental"] = [(True, True)] * len(mx) + [(True, False)] * (len(xa) - len(mx)) + \
        [(False, True)] * (len(xb) - len(mx))
    diff["experimental"] = {"only_a": sorted(set(xa) - set(mx)), "only_b": sorted(set(xb) - set(mx.values()))}
    ta, tb = pa["tags"], pb["tags"]
    r["derived_tags"] = [(ta.get(t), tb.get(t)) for t in FACT_TAGS]
    diff["derived_tags"] = {t: [ta.get(t), tb.get(t)] for t in FACT_TAGS if ta.get(t) != tb.get(t)}
    return {"pairs": r, "diff": diff}


FAMILIES = ("practitioners", "practitioner_classes", "protagonists_antagonists", "techniques",
            "traits", "genetic_acts", "story_end", *[f"context.{k}" for k in CONTEXT],
            "coding_basis", "main_act_consent", "main_act_outcomes", "experimental", "derived_tags")


SET_FAMILIES = {"practitioners", "practitioner_classes", "protagonists_antagonists", "techniques",
                "traits", "genetic_acts", "main_act_outcomes", "experimental"}


def dice(pairs):
    """Positive agreement over items present in either reading: 2·both / (in A + in B)."""
    both = sum(1 for a, b in pairs if a and b)
    tot = sum(1 for a, b in pairs if a) + sum(1 for a, b in pairs if b)
    return 2 * both / tot if tot else "undefined"


def agreement(per_work: dict[str, dict]) -> dict:
    """Sets (items only from the union, no shared absences): mean Dice over works, as α is
    meaningless there. Nominal items: Krippendorff's α."""
    out = {}
    for fam in FAMILIES:
        units = [w["pairs"][fam] for w in per_work.values() if w["pairs"].get(fam)]
        items = sum(len(u) for u in units)
        if fam in SET_FAMILIES:
            ds = [d for d in (dice(u) for u in units) if d != "undefined"]
            out[fam] = {"measure": "dice", "value": round(sum(ds) / len(ds), 2) if ds else "undefined",
                        "pct": "-", "works": len(units), "items": items}
        else:
            a, pct, n = alpha(units)
            out[fam] = {"measure": "alpha", "value": a, "pct": pct, "works": n, "items": items}
    return out


# ------------------------------------------------------------------------------ six fixes

def fix_checks(imdb_id: str, data: dict, prof: dict) -> list[str]:
    """The fixes of facts_notes.md §4 that blind coding should reproduce."""
    out = []
    F = dc.Facts(data)
    acts = list(F.actions.values())
    tags = prof["tags"]
    if imdb_id == "tt3967856":
        hit = [a["order"] for a in acts if a.get("experimental") == "yes" and "know" in as_list(a.get("purpose"))]
        out.append(f"Okja: experimental act with purpose know {hit or 'NONE'}; "
                   f"animal_experimentation {tags.get('animal_experimentation')}")
    if imdb_id == "tt1334260":
        out.append(f"Never Let Me Go: access {prof['context']['access']}, regime {prof['context']['regime']}; "
                   f"dystopia {tags.get('dystopia')}")
    if imdb_id == "tt21209692":
        care = [a["order"] for a in acts if a.get("act") == "care" and a.get("success") == "stopped"
                and "engineering" in as_list(a.get("technique"))]
        rej = [a["order"] for a in acts if a.get("act") == "reject" and dc.Facts.is_genetic(a)]
        bad = [n for n in prof["practitioners"] if re.search(r"\b(fda|nih|food and drug|national institutes)\b", n.lower())]
        out.append(f"Good Fight: care{{engineering}} stopped {care or 'NONE'}; genetic reject {rej or 'none'}; "
                   f"FDA/NIH among practitioners {bad or 'no'}")
    if imdb_id == "tt0098107":
        hit = [a["order"] for a in acts if a.get("experimental") == "yes"]
        out.append(f"Looking for Eternity: experimental acts {hit or 'NONE'}; "
                   f"human_experimentation {tags.get('human_experimentation')}")
    return out


# ---------------------------------------------------------------------------------- report

def fmt(x):
    return f"{x:.2f}" if isinstance(x, float) else str(x)


def to_md(res: dict) -> str:
    c = res["coders"]
    L = [f"# Facts trial {res['round']}: comparison", "",
         "Generated by `compare_facts.py`. Sets (marked D): mean Dice over works, 2·shared/(A+B), "
         "names matched loosely. Other items: Krippendorff's nominal α (each work weighted 1) and "
         "percent agreement. `old`: the stage 2–3 coding (draft 13).", ""]
    L += ["## Validation", ""]
    for who, v in res["validation"].items():
        n = sum(len(e) for e in v.values())
        L.append(f"- {who}: {n} problems" + ("" if not n else ": " + "; ".join(
            f"{w}: {', '.join(e[:4])}{' …' if len(e) > 4 else ''}" for w, e in v.items() if e)))
    L += ["", "## Agreement", ""]
    pairs = list(res["agreement"])
    L.append("| Item | " + " | ".join(f"{p} D or α (agree, items)" for p in pairs) + " |")
    L.append("|---|" + "---|" * len(pairs))
    for fam in FAMILIES:
        row = []
        for p in pairs:
            g = res["agreement"][p].get(fam, {})
            row.append(f"{fmt(g.get('value'))} ({fmt(g.get('pct'))}, {g.get('items')})")
        L.append(f"| {fam}{' (D)' if fam in SET_FAMILIES else ''} | " + " | ".join(row) + " |")
    L += ["", "## Size", "", "| Work | " + " | ".join(f"{w} actions/genetic/participants/doubts" for w in c) + " |",
          "|---|" + "---|" * len(c)]
    for wid in res["works"]:
        row = []
        for w in c:
            p = res["profiles"].get(w, {}).get(wid)
            row.append(f"{p['n_actions']}/{p['n_genetic']}/{p['n_participants']}/{p['n_doubts']}" if p else "—")
        L.append(f"| {wid} {res['titles'].get(wid, '')} | " + " | ".join(row) + " |")
    L += ["", "## Fixes (facts_notes.md §4)", ""]
    for w in c:
        for line in res["fixes"].get(w, []):
            L.append(f"- {w}: {line}")
    L += ["", "## Differences by work", ""]
    for wid in res["works"]:
        L.append(f"### {wid} {res['titles'].get(wid, '')}")
        L.append("")
        for w in c:
            p = res["profiles"].get(w, {}).get(wid)
            if p:
                u = f" (units: {', '.join(p['units'])})" if p["units"] else ""
                L.append(f"- {w} central_conflict{u}: {p['central_conflict']}")
        for pair, per in res["per_work"].items():
            d = per.get(wid, {}).get("diff")
            if not d:
                continue
            L.append(f"- **{pair}**")
            for k, v in d.items():
                if isinstance(v, dict) and set(v) >= {"only_a", "only_b"}:
                    if v["only_a"] or v["only_b"]:
                        L.append(f"  - {k}: only {pair.split('/')[0]} {v['only_a']}; only {pair.split('/')[1]} {v['only_b']}")
                    if v.get("differ"):
                        L += [f"  - {k}: {x}" for x in v["differ"]]
                elif v:
                    L.append(f"  - {k}: {v}")
        L.append("")
    return "\n".join(L) + "\n"


def run(round_dir: Path, coders: list[str], with_old=True) -> dict:
    works = dc.load_works()["works"]
    titles = {w: works[w]["title"] for w in WORKS}
    datas, validation = {}, {}
    for cd in coders:
        datas[cd], validation[cd] = {}, {}
        for wid in WORKS:
            f = round_dir / cd / f"{wid}.facts.json"
            if not f.exists():
                validation[cd][wid] = ["file missing"]
                continue
            try:
                d = json.loads(f.read_text())
            except json.JSONDecodeError as exc:
                validation[cd][wid] = [f"does not parse: {exc}"]
                continue
            datas[cd][wid] = d
            validation[cd][wid] = validate(d, wid)
    aliases = {}
    if (round_dir / "aliases.json").exists():
        aliases = json.loads((round_dir / "aliases.json").read_text())
    readers = list(coders)
    if with_old:
        datas["old"] = {wid: json.loads((ROOT / works[wid]["facts"]).read_text()) for wid in WORKS}
        readers.append("old")
    for r in readers:
        for w, d in datas[r].items():
            for p in as_list(d.get("participants")):
                if isinstance(p, dict) and p.get("name") in aliases.get(w, {}):
                    p["name"] = aliases[w][p["name"]]
    profiles = {r: {w: profile(d) for w, d in datas[r].items()} for r in readers}
    per_work, agree = {}, {}
    for a, b in combinations(readers, 2):
        key = f"{a}/{b}"
        per_work[key] = {w: compare_pair(profiles[a][w], profiles[b][w])
                         for w in WORKS if w in profiles[a] and w in profiles[b]}
        agree[key] = agreement(per_work[key])
    fixes = {r: [x for w, d in datas[r].items() for x in fix_checks(w, d, profiles[r][w])] for r in readers}
    return {"round": round_dir.name, "coders": readers, "works": WORKS, "titles": titles,
            "validation": validation, "profiles": profiles, "agreement": agree,
            "per_work": per_work, "fixes": fixes}


def jsonable(x):
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple, set)):
        return [jsonable(v) for v in x]
    return x


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--round", default="round1")
    ap.add_argument("--coders", nargs="+", default=["F1", "F2"])
    ap.add_argument("--no-old", action="store_true")
    args = ap.parse_args(argv)
    rd = HERE / args.round
    res = run(rd, args.coders, not args.no_old)
    (rd / "validation.json").write_text(json.dumps(res["validation"], indent=1, ensure_ascii=False) + "\n")
    (rd / "comparison.json").write_text(json.dumps(jsonable(res), indent=1, ensure_ascii=False) + "\n")
    (rd / "comparison.md").write_text(to_md(res))
    for p, g in res["agreement"].items():
        print(p, {k: v["value"] for k, v in g.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
