"""Derive the tags that need no coder: from the facts, the settled conflicts and the site metadata.

Usage: uv run derive_tags.py [--works works.json] [--metadata metadata.json] [--out derived/]
                             [--conflicts-dir DIR] [--ids tt… …]

For each work of `trials/judgements/works.json` (anchors, round1, round2) writes
`derived/<imdb_id>.tags.json`:
    {"imdb_id", "tags": {tag: "yes"|"no"}, "basis": {tag: "what it rests on"}}
with every tag whose `obtained` in `tag_list.json` is `derived_facts_conflicts` or
`derived_metadata`. The mappings follow `pipeline_spec.md` §4 and `tags_review.md`; where the
mapping is underspecified the rule chosen is marked [chosen] below. Facts: `2_facts.md`; conflicts:
`trials/judgements/conflicts_input_format.md`.

"Person" below: a concrete participant whose `kind` includes `human` (also when other kinds are
listed: a human-alien hybrid). "Animal": `kind` includes `animal` and not `human`. A patient
"of" an action is any participant listed in its `patients`. Technique, trait and purpose are lists
and a value matches if any element matches.

Facts, technique
- cloning: an action with technique `cloning`.
- genetic_engineering: an action with technique `engineering`.
- mutants: an action with technique `mutagenesis` or `spontaneous`; [chosen] also a `modify` whose
  agency is `nonvolitional`, `instinctive` or `none` with technique `unexplained`, `not_stated` or
  `recombination` (a genome changed by a force with no design: a mutation, as in the Shimmer), and
  a participant with `variant_origin: new_mutation`. Technique `contagion` (a transforming
  infection: zombies) is not counted.
- predictive_testing: [chosen] an action with technique `molecular_test` whose `trait` names a
  feature other than `identity`, `ancestry`, `kinship`, `whole_genome`, `origin`, `none`, `not_stated` (a disease, risk
  or trait read: screening, diagnosis, prediction); or technique `selection` together with
  `molecular_test` or `assisted_reproduction` (embryo or gamete selection, which reads genes).
  Whole-genome sequencing for research is not a predictive test.
- dna_identification: [chosen] an action with technique `molecular_test` and trait `identity`,
  `ancestry` or `kinship` (identification by DNA: forensics, paternity, kin, remains).
- gene_therapy: an action `modify` or `care` with technique `engineering` or `biologic`, purpose
  `heal`, and an `affected` patient (spec: "biologic or engineering on a patient to treat").
- evolution: an action with technique `evolution`.
- engineered_pathogens: [chosen] a microbe participant (`kind` microbe) that is made (`origin`
  engineered, assembled, cloned, selected or assisted, or the product of a `create`) and is a
  pathogen: the product of a `create` with purpose `weapon` or trait `disease`, or the agent of a
  `damage` or `modify`, or the patient of a `free` or `use` with purpose `weapon`.

Facts, trait, purpose, social axis, kinship
- hereditary_disease: an action with trait `disease` done because of heredity (`by_heredity: yes`)
  or by a genetic technique (not contagion, biologic or unexplained, nor the making of a microbe: an infection is not hereditary;
  `engineered_pathogens` covers it); [chosen] also a participant with `genetic_status`
  `disease_variant` (hereditary disease, carrier status, a predicted risk).
- eugenics: [chosen] an action with purpose `shape_heredity` with a person among its patients; or
  a `prevent` with `by_heredity: yes` or technique `selection` on a person (sterilisation, a ban on
  breeding, forgoing children because of heredity: the "eugenics without technology" of 2_facts
  §2.4); or technique `selection` whose patients include a person population or organisation
  ("selection for a population"); people must be the ones selected: a beneficiary alone does not
  count (curator, 2026-12-16: the Mirando breeding of pigs in *Okja* is not eugenics).
- genetic_discrimination: [chosen] an action `reject`, `confine` or `rule` with `by_heredity: yes`
  and an `affected` person patient (barring, excluding or punishing because of what one inherits,
  including a made being's designed nature), unless it takes the person's genes for use (purpose
  `material` or `spare_parts`) or is someone declining a person for themselves (a mate: a `reject`
  whose agent is also its patient); or `social_axis` `minority_allegory` (made or mutant beings shown
  as a group set apart). The other social axes (race, class, sex, disability) record which
  distinction the story ties to heredity, not that people are treated differently, so they count
  only through a barring act; they are listed in the basis.
- human_enhancement: [chosen] an action with purpose `enhance` and a person patient (`affected` or
  `product`); or a `create` or `modify` with purpose `weapon` and trait `ability` or
  `intelligence` on a person patient (super-soldiers).
- donor_conception: [chosen] a `create` with technique `assisted_reproduction` whose `source`
  patient is a person who is not a partner (`partner_of`, either way) of another person patient,
  agent or beneficiary of that action, nor a rearing parent of its product (a third-party donor);
  or a relation `genetic_source_of` from a person to a participant of origin `assisted`.

Facts, context and coding notes
- based_on_true_story: [chosen] `based_on_real_events` = `dramatised_real` (`real_setting`,
  fiction in a real historical frame, is not a true story).
- dystopia: [chosen] in any period, `regime` `normalised` with
  `access` `imposed`, or `unequal` when the field is genetics (ordinary care that some cannot get
  is no dystopia by itself: the trial, 2026-12-26), for at least one society (per-society lists are matched by
  society). The spec's "regime imposed" is read as access `imposed` (regime has no such value).
- anthology: `coding_basis` = `anthology`.

Conflicts
- nature_nurture: an `AC-H1` entry that sets two forces against each other (pole 2 not `not_applicable`).
- human_experimentation: a research act (`experimental: yes`, and in the fields other than genetics and medical research
  also purpose `know`: a last attempt to save a patient studies nobody, the trial, 2026-12-26; in codings made before that slot:
  a `use`, `modify` or `create` with purpose `know` (a test, a `discover`, is not research), or a `modify` or `use` with purpose `enhance` or `mastery`) with a person as
  `affected` or `source` patient whose consent is not `agreed` or `proxy`, or who is harmed. The
  work need not condemn it (curator, 2026-12-16).
- animal_experimentation: the same with an animal.

Metadata (`trials/tags/metadata.json`)
- short: `imdb_title_type` `short` or `tvShort`, or a film (`movie`, `tvMovie`, `video`,
  `tvSpecial`) with runtime under 40 minutes. Episodes are never short.
- tv_film: `tvMovie`. miniseries: `tvMiniSeries`.
- silent: a Wikidata genre "silent film".
- anime: [chosen] a Wikidata genre whose label contains the word "anime" ("anime film", "anime
  television series", "action anime and manga", …). The metadata has no country, so "animation and
  Japanese" cannot be told from it; works not so labelled are not anime.
- animated: IMDb genre `Animation`, or a Wikidata genre containing "animat", and not anime.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from story_fields import NO_FIELD, Field, is_driving, pair_facets  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
WORKS_JSON = ROOT / "runs/codification/trials/judgements/works.json"
CONFLICTS_DIR = ROOT / "runs/codification/trials/judgements/conflicts"
METADATA_JSON = ROOT / "runs/codification/trials/tags/metadata.json"
TAG_LIST = ROOT / "runs/shared/sheets/B/tag_list.json"
OUT_DIR = ROOT / "runs/codification/trials/tags/derived"

DERIVED_KINDS = ("derived_facts_conflicts", "derived_metadata")
MADE_ORIGINS = {"engineered", "altered", "assembled", "cloned", "selected", "assisted"}  # altered: curator, 2026-12-20
NON_DESIGN_AGENCY = {"nonvolitional", "instinctive", "none"}


def as_list(x):
    if isinstance(x, list):
        return x
    if x is None:
        return []
    return [x]


def speech_neutral(a):
    """An `argue` is never genetic (curator, 2026-12-16): its technique and trait are read as
    `not_applicable` and `none`, whatever the coder wrote. Its purpose and patients stay."""
    if a.get("act") == "argue":
        return {**a, "technique": ["not_applicable"], "trait": ["none"]}
    return a


def derived_tags(tag_list=None):
    tl = tag_list or json.loads(TAG_LIST.read_text())
    return [t for t, how in tl["obtained"].items() if how in DERIVED_KINDS]


class Facts:
    def __init__(self, data: dict):
        self.data = data
        self.parts = {p["id"]: p for p in data.get("participants", []) if isinstance(p, dict) and "id" in p}
        self.actions = [speech_neutral(a) for a in data.get("actions", []) if isinstance(a, dict)]
        self.by_order = {a.get("order"): a for a in self.actions}
        self.relations = [r for r in data.get("relations", []) if isinstance(r, dict)]
        self.context = data.get("context", {}) or {}

    def list_all_driving_fields(self):
        """Those of the work or of any of its units; genetics for a coding of the genetic sheets, whose acts
        have no field."""
        if "fields" not in self.data and not any("field" in a for a in self.actions):
            return {Field.GENETIC}
        records = self.data["fields"]
        return {record["field"] for record in records if is_driving(record)}

    def kinds(self, pid):
        return self.values(pid, "kind")

    def is_person(self, pid):
        return "human" in self.kinds(pid)

    def is_animal(self, pid):
        k = self.kinds(pid)
        return "animal" in k and "human" not in k

    def values(self, pid, trait):
        """Starting value and every later value of a changeable trait."""
        p = self.parts.get(pid, {})
        vals = set(as_list(p.get(trait)))
        for ch in as_list(p.get("changes")):
            if isinstance(ch, dict) and ch.get("trait") == trait:
                vals.update(as_list(ch.get("value")))
        return vals

    def patients(self, a, roles=None):
        return [p.get("id") for p in as_list(a.get("patients"))
                if isinstance(p, dict) and (roles is None or p.get("role") in roles)]

    def has(self, a, slot, *values):
        return bool(set(as_list(a.get(slot))) & set(values))

    def label(self, a):
        return (f"action {a.get('order')} {'+'.join(as_list(a.get('agents')))} {a.get('act')}"
                f"{{{','.join(as_list(a.get('technique')))}; {','.join(as_list(a.get('trait')))}}}"
                f" → {','.join(self.patients(a))} | {','.join(as_list(a.get('purpose')))}")

    def partners(self, pid):
        out = set()
        for r in self.relations:
            if r.get("relation") == "partner_of":
                if r.get("a") == pid:
                    out.add(r.get("b"))
                if r.get("b") == pid:
                    out.add(r.get("a"))
        return out

    def related(self, rel, a=None, b=None):
        return [r for r in self.relations if r.get("relation") == rel
                and (a is None or r.get("a") == a) and (b is None or r.get("b") == b)]


class Result:
    def __init__(self):
        self.tags = {}
        self.basis = {}

    def set(self, tag, hits, none_msg):
        hits = [h for h in hits if h]
        self.tags[tag] = "yes" if hits else "no"
        self.basis[tag] = "; ".join(dict.fromkeys(hits)) if hits else none_msg


def technique_tag(F, res, tag, techs):
    hits = [F.label(a) for a in F.actions if F.has(a, "technique", *techs)]
    res.set(tag, hits, f"no action with technique {' or '.join(techs)}")


def derive_from_facts(F: Facts, res: Result):
    A = F.actions
    technique_tag(F, res, "cloning", ["cloning"])
    technique_tag(F, res, "genetic_engineering", ["engineering"])
    technique_tag(F, res, "evolution", ["evolution"])

    # mutants
    hits = [F.label(a) for a in A if F.has(a, "technique", "mutagenesis", "spontaneous")]
    hits += [F.label(a) + " (genome changed with no design)" for a in A
             if a.get("act") == "modify" and a.get("agency") in NON_DESIGN_AGENCY
             and F.has(a, "technique", "unexplained", "not_stated", "recombination")]
    hits += [f"participant {pid} variant_origin new_mutation" for pid, p in F.parts.items()
             if p.get("variant_origin") == "new_mutation"]
    res.set("mutants", hits, "no mutagenesis, spontaneous mutation, undesigned modify or new mutation")

    # predictive_testing and dna_identification
    pred_traits = {"identity", "ancestry", "kinship", "whole_genome", "origin", "none", "not_stated"}  # kinship: pending 9; origin: 2026-12-22
    hits = [F.label(a) for a in A if F.has(a, "technique", "molecular_test")
            and set(as_list(a.get("trait"))) - pred_traits]
    hits += [F.label(a) + " (selection)" for a in A if F.has(a, "technique", "selection")
             and F.has(a, "technique", "molecular_test", "assisted_reproduction")]
    res.set("predictive_testing", hits, "no molecular test of a trait or risk, no embryo or gamete selection")
    hits = [F.label(a) for a in A if F.has(a, "technique", "molecular_test")
            and F.has(a, "trait", "identity", "ancestry", "kinship")]  # kinship: pending 9 (curator, 2026-12-20)
    res.set("dna_identification", hits, "no molecular test of identity, ancestry or kinship")

    # gene_therapy
    hits = [F.label(a) for a in A if a.get("act") in ("modify", "care")
            and F.has(a, "technique", "engineering", "biologic") and F.has(a, "purpose", "heal")
            and F.patients(a, {"affected"})]
    res.set("gene_therapy", hits, "no modify or care by engineering or biologic with purpose heal")

    # engineered_pathogens
    creators = {}
    for a in A:
        if a.get("act") == "create":
            for pid in F.patients(a, {"product"}):
                creators.setdefault(pid, []).append(a)
    hits = []
    for pid, p in F.parts.items():
        if "microbe" not in as_list(p.get("kind")):
            continue
        made = p.get("origin") in MADE_ORIGINS or pid in creators
        if not made:
            continue
        why = [F.label(a) for a in creators.get(pid, [])
               if F.has(a, "purpose", "weapon") or F.has(a, "trait", "disease")]
        why += [F.label(a) for a in A if pid in as_list(a.get("agents")) and a.get("act") in ("damage", "modify")]
        why += [F.label(a) for a in A if a.get("act") in ("free", "use") and pid in F.patients(a)
                and F.has(a, "purpose", "weapon")]
        if why:
            hits.append(f"made microbe {pid} ({p.get('name', '')}): " + "; ".join(dict.fromkeys(why)))
    res.set("engineered_pathogens", hits, "no made microbe that harms or is made to harm")

    # hereditary_disease
    # inherited disease only: by heredity, or by a genetic technique; an infection is not hereditary
    # (curator, 2026-12-16: engineered_pathogens covers it)
    genetic_tech = ("selection", "cloning", "engineering", "mutagenesis", "recombination", "molecular_test",
                    "natural_reproduction", "assisted_reproduction")
    hits = [F.label(a) for a in A if F.has(a, "trait", "disease")
            and (a.get("by_heredity") == "yes" or F.has(a, "technique", *genetic_tech))
            and not any("microbe" in as_list(F.parts.get(q.get("id"), {}).get("kind"))
                        for q in as_list(a.get("patients")) if isinstance(q, dict) and q.get("role") == "product")]
    hits += [f"participant {pid} genetic_status disease_variant" for pid, p in F.parts.items()
             if "disease_variant" in as_list(p.get("genetic_status"))]
    res.set("hereditary_disease", hits, "no action with trait disease, no disease_variant participant")

    # eugenics
    hits = [F.label(a) for a in A if F.has(a, "purpose", "shape_heredity")
            and any(F.is_person(p) for p in F.patients(a))]
    hits += [F.label(a) for a in A if a.get("act") == "prevent"
             and (a.get("by_heredity") == "yes" or F.has(a, "technique", "selection"))
             and any(F.is_person(p) for p in F.patients(a))]
    hits += [F.label(a) + " (selection for a population)" for a in A if F.has(a, "technique", "selection")
             and any(F.is_person(p) and F.parts[p].get("collectivity") in ("population", "organisation")
                     for p in F.patients(a) if p in F.parts)]
    res.set("eugenics", hits, "no shape_heredity, eugenic prevent or population selection on people")

    # genetic_discrimination
    def own_choice(a):  # declining someone for oneself (a mate): the one who refuses is its patient
        ids = {p.get("id") for p in as_list(a.get("patients")) if isinstance(p, dict)}
        return a.get("act") == "reject" and bool(ids & set(as_list(a.get("agents"))))
    hits = [F.label(a) + " (by_heredity)" for a in A if a.get("act") in ("reject", "confine", "rule")
            and a.get("by_heredity") == "yes" and any(F.is_person(p) for p in F.patients(a, {"affected"}))
            and not F.has(a, "purpose", "material", "spare_parts") and not own_choice(a)]
    axes = [x for x in as_list(F.context.get("social_axis")) if x != "none"]
    if "minority_allegory" in axes:
        hits.append("context social_axis minority_allegory")
    axis_note = f" (social_axis: {', '.join(axes)})" if axes else ""
    res.set("genetic_discrimination", hits, "no barring act by heredity on a person" + axis_note)
    if hits and axes and "minority_allegory" not in axes:
        res.basis["genetic_discrimination"] += f"; social_axis: {', '.join(axes)}"

    # human_enhancement
    hits = [F.label(a) for a in A if F.has(a, "purpose", "enhance")
            and any(F.is_person(p) for p in F.patients(a, {"affected", "product"}))]
    hits += [F.label(a) + " (super-soldier)" for a in A if a.get("act") in ("create", "modify")
             and F.has(a, "purpose", "weapon") and F.has(a, "trait", "ability", "intelligence")
             and any(F.is_person(p) for p in F.patients(a, {"affected", "product"}))]
    res.set("human_enhancement", hits, "no enhancement of a person, no engineered super-soldier")

    # donor_conception
    hits = []
    for a in A:
        # ordinary assisted reproduction has its technique in `technique_reproduction` (shared sheets)
        if a.get("act") != "create" or not (F.has(a, "technique", "assisted_reproduction")
                                            or F.has(a, "technique_reproduction", "ivf", "insemination", "donation")):
            continue
        others = set(F.patients(a)) | set(as_list(a.get("agents"))) | set(as_list(a.get("beneficiary")))
        products = F.patients(a, {"product"})
        for s in F.patients(a, {"source"}):
            if not F.is_person(s):
                continue
            partner = bool(F.partners(s) & (others - {s}))
            rearing = any(F.related("rearing_parent_of", a=s, b=pr) for pr in products)
            if not partner and not rearing:
                hits.append(F.label(a) + f" (third-party source {s})")
    for r in F.related("genetic_source_of"):
        if F.is_person(r.get("a")) and F.parts.get(r.get("b"), {}).get("origin") == "assisted":
            hits.append(f"relation {r.get('a')} genetic_source_of {r.get('b')} (origin assisted)")
    res.set("donor_conception", hits, "no assisted reproduction with a third-party donor")

    # context
    ctx = F.context
    bre = ctx.get("based_on_real_events")
    res.set("based_on_true_story", [f"based_on_real_events {bre}"] if bre == "dramatised_real" else [],
            f"based_on_real_events {bre}")
    time = ctx.get("time")
    hits = []
    for field, society, reg, acc in pair_facets(ctx.get("regime"), ctx.get("access")):
        # ordinary medicine that some cannot get is no dystopia by itself (the trial, 2026-12-26)
        of_genetics = Field.GENETIC in ({field} if field else F.list_all_driving_fields())
        if reg == "normalised" and (acc == "imposed" or (acc == "unequal" and of_genetics)):
            where = ", ".join(x for x in (field, society) if x)
            hits.append(f"time {time}; regime normalised, access {acc}" + (f" ({where})" if where else ""))
    res.set("dystopia", hits, f"time {time}; regime {ctx.get('regime')}; access {ctx.get('access')}")
    # experimentation, from the facts; the work need not condemn it (curator, 2026-12-16)
    exp = {"human_experimentation": [], "animal_experimentation": []}
    for a in A:
        if "experimental" in a:
            # in medicine an untested treatment given only to save the patient studies nobody (2026-12-26)
            fields = set(as_list(a.get("field", []))) - {NO_FIELD}
            studies = not fields or fields & {Field.GENETIC, Field.MEDICAL_RESEARCH} or F.has(a, "purpose", "know")
            research = a.get("experimental") == "yes" and studies
        else:  # codings made before the facts sheet had the slot
            research = (a.get("act") in ("use", "modify", "create") and F.has(a, "purpose", "know")) or (
                a.get("act") in ("modify", "use") and F.has(a, "purpose", "enhance", "mastery"))
        if not research:
            continue
        for pt in as_list(a.get("patients")):
            if not isinstance(pt, dict) or pt.get("role") not in ("affected", "source"):
                continue
            v = pt.get("id")
            where = ("human_experimentation" if F.is_person(v)
                     else "animal_experimentation" if F.is_animal(v) else None)
            if not where:
                continue
            consent = pt.get("consent")
            harmed = any(isinstance(o, dict) and o.get("valence") == "harm" for o in as_list(pt.get("outcomes")))
            if consent not in ("agreed", "proxy") or harmed:
                exp[where].append(f"{F.label(a)}: subject {v}, consent {consent}" + (", harmed" if harmed else ""))
    res.set("human_experimentation", exp["human_experimentation"],
            "no research act on a person without valid consent or with harm")
    res.set("animal_experimentation", exp["animal_experimentation"],
            "no research act on an animal without valid consent or with harm")
    cb = F.data.get("coding_basis")
    res.set("anthology", [f"coding_basis {cb}"] if cb == "anthology" else [], f"coding_basis {cb}")


def derive_from_conflicts(F: Facts, conflicts: dict, res: Result):
    entries = [e for e in as_list(conflicts.get("entries")) if isinstance(e, dict)]
    def contested(e):
        # a claim nothing in the work contests has pole 2 not_applicable (curator, 2026-12-18): heredity only
        poles = [p for p in as_list(e.get("poles")) if isinstance(p, dict)]
        return len(poles) >= 2 and poles[1].get("value") not in ("not_applicable", "", None)
    hits = [f"{e.get('code')} '{e.get('conflict')}'" for e in entries
            if e.get("code") == "AC-H1" and contested(e)]
    res.set("nature_nurture", hits, "no AC-H1 entry setting two forces against each other")


def derive_from_metadata(meta: dict, res: Result):
    tt = meta.get("imdb_title_type", "")
    rt_raw = str(meta.get("runtime_minutes", ""))
    rt = int(rt_raw) if rt_raw.isdigit() else -1
    wd = [str(g) for g in as_list(meta.get("wikidata_genres"))]
    imdb = [g.strip() for g in str(meta.get("imdb_genres", "")).split(",") if g.strip()]
    films = {"movie", "tvMovie", "video", "tvSpecial"}
    if tt in ("short", "tvShort"):
        res.set("short", [f"title type {tt}"], "")
    elif tt in films and 0 <= rt < 40:
        res.set("short", [f"title type {tt}, runtime {rt} min"], "")
    else:
        res.set("short", [], f"title type {tt}, runtime {rt_raw or 'unknown'} min")
    res.set("tv_film", ["title type tvMovie"] if tt == "tvMovie" else [], f"title type {tt}")
    res.set("miniseries", ["title type tvMiniSeries"] if tt == "tvMiniSeries" else [], f"title type {tt}")
    silent = [g for g in wd if g.lower() == "silent film"]
    res.set("silent", [f"Wikidata genre '{g}'" for g in silent], "no Wikidata genre 'silent film'")
    anime = [g for g in wd if re.search(r"\banime\b", g.lower())]
    res.set("anime", [f"Wikidata genre '{g}'" for g in anime], "no Wikidata genre labelled anime")
    anim = [f"IMDb genre '{g}'" for g in imdb if g.lower() == "animation"]
    anim += [f"Wikidata genre '{g}'" for g in wd if "animat" in g.lower()]
    if anime:
        res.set("animated", [], "anime: " + ", ".join(anime))
    else:
        res.set("animated", anim, "no IMDb or Wikidata animation genre")


def derive_work(facts: dict, conflicts: dict, meta: dict, wanted: list[str]) -> dict:
    F = Facts(facts)
    res = Result()
    derive_from_facts(F, res)
    derive_from_conflicts(F, conflicts, res)
    derive_from_metadata(meta, res)
    missing = [t for t in wanted if t not in res.tags]
    if missing:
        raise RuntimeError(f"no rule for derived tags: {missing}")
    return {"imdb_id": facts.get("imdb_id", ""),
            "tags": {t: res.tags[t] for t in wanted},
            "basis": {t: res.basis[t] for t in wanted}}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--works", default=str(WORKS_JSON))
    ap.add_argument("--metadata", default=str(METADATA_JSON))
    ap.add_argument("--conflicts-dir", default=str(CONFLICTS_DIR))
    ap.add_argument("--tag-list", default=str(TAG_LIST))
    ap.add_argument("--root", default=str(ROOT), help="base for the facts paths in works.json")
    ap.add_argument("--out", default=str(OUT_DIR))
    ap.add_argument("--ids", nargs="*")
    args = ap.parse_args(argv)

    works = json.loads(Path(args.works).read_text())
    meta_all = json.loads(Path(args.metadata).read_text())
    wanted = derived_tags(json.loads(Path(args.tag_list).read_text()))
    ids = args.ids or [i for g in ("anchors", "round1", "round2") for i in works.get(g, [])]
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    counts = {t: 0 for t in wanted}
    errors = 0
    for imdb_id in ids:
        try:
            w = works["works"][imdb_id]
            facts = json.loads((Path(args.root) / w["facts"]).read_text())
            cpath = Path(args.conflicts_dir) / f"{imdb_id}.conflicts.json"
            conflicts = json.loads(cpath.read_text()) if cpath.exists() else {"entries": []}
            if not cpath.exists():
                print(f"warning: {imdb_id}: no settled conflicts file; conflict tags are 'no'", file=sys.stderr)
            meta = meta_all.get(imdb_id)
            if meta is None:
                print(f"warning: {imdb_id}: not in metadata; metadata tags are 'no'", file=sys.stderr)
                meta = {}
            d = derive_work(facts, conflicts, meta, wanted)
            d["imdb_id"] = imdb_id
        except Exception as exc:  # report and go on
            print(f"error: {imdb_id}: {exc}", file=sys.stderr)
            errors += 1
            continue
        (out / f"{imdb_id}.tags.json").write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
        for t, v in d["tags"].items():
            counts[t] += v == "yes"
    print(f"{len(ids) - errors} works derived into {out}")
    for t in wanted:
        print(f"  {t:24s} {counts[t]}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
