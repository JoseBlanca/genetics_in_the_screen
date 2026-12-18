"""Production driver of the codification pipeline (docs/codification_pipeline.md).

Agents are launched by the Claude session, not by this script: it plans the batches, renders each
agent's prompt once its inputs are ready and the stage before it is approved, checks what the
agents wrote, runs the scripted steps (scope comparison, tag flags, derivation) and copies the
settled codings to `works/codings/<imdb_id>/`. The session launches each rendered prompt as a
background agent with the model the plan names and logs it in `<run>/launch.md`.

    uv run code/codify.py init    --run runs/<name> --ids tt… …   (or --ids-file FILE)
    uv run code/codify.py render  --run R --stage scope            # → R/rendered/scope/<agent>.md
    uv run code/codify.py check   --run R --stage scope
    uv run code/codify.py scope-compare --run R                    # → R/scope/questions.md
    uv run code/codify.py scope-settle  --run R [--rulings R/scope/rulings.json]
    uv run code/codify.py render  --run R --stage enrich           # then facts, conflicts, …
    uv run code/codify.py render  --run R --stage conflicts --role adjudicator
    uv run code/codify.py approve --run R --stage facts --note "checked, 2026-12-19"
    uv run code/codify.py tag-flags --run R                        # rule vs tagger → tags_adj
    uv run code/codify.py derive  --run R                          # errors → render --stage revise
    uv run code/codify.py check-derivation --run R --files DIR     # for the revisers
    uv run code/codify.py settle  --run R                          # → works/codings/<id>/
    uv run code/codify.py status  --run R

Stages, in order: scope → enrich → facts → conflicts → judgements; enrich → tags; then tag flags
(tags_adj), the derivation and its revisers (revise), and settle. The scope check decides each
work's track: `out` (no group: nothing more), `tags_only` (nature versus nurture only, with or
without forensics: enrichment and tags, no portrayal; decision 32) or `full`.

Prompt templates: `docs/agent_docs/prompts/<template>.md`, with {AGENT} {WORKS} {N} {OUTDIR} {RUN}.
Folders: `<run>/<stage>/<agent>/` for each agent's output (enrichment goes next to the dossier),
`<run>/rendered/<stage>/<agent>.md`, `<run>/scope/` (comparison, rulings, settled scopes),
`<run>/tags_adj/flags.json`, `<run>/derived/`, `<run>/state.json`.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(ROOT / "code/codification"))

import validate_coding as vc  # noqa: E402

ENTRIES = ROOT / "works/entries"
DOSSIERS = ROOT / "works/dossiers"
CODINGS = ROOT / "works/codings"
PROMPTS = ROOT / "docs/agent_docs/prompts"
TAG_LIST = ROOT / "docs/agent_docs/sheets/B/tag_list.json"
NA = "not_applicable"

# stage: coders (number), adjudicator, batch size, models (coders…, then the adjudicator), tracks
STAGES = {
    "scope":      {"coders": 2, "adj": False, "batch": 5, "models": ["opus", "opus"], "tracks": None},
    "enrich":     {"coders": 1, "adj": False, "batch": 5, "models": ["sonnet"], "series_model": "opus",
                   "tracks": ("full", "tags_only")},
    "facts":      {"coders": 1, "adj": False, "batch": 5, "models": ["opus"], "tracks": ("full",)},
    "conflicts":  {"coders": 2, "adj": True, "batch": 5, "models": ["opus", "opus", "opus"], "tracks": ("full",)},
    "judgements": {"coders": 2, "adj": True, "batch": 5, "models": ["opus", "opus", "opus"], "tracks": ("full",)},
    "tags":       {"coders": 1, "adj": False, "batch": 10, "models": ["sonnet"], "tracks": ("full", "tags_only")},
    "tags_adj":   {"coders": 0, "adj": True, "batch": 10, "models": ["opus"], "tracks": ("full",)},
    "revise":     {"coders": 0, "adj": True, "batch": 5, "models": ["opus"], "tracks": ("full",)},
}
UPSTREAM = {"scope": [], "enrich": ["scope"], "facts": ["enrich"], "conflicts": ["facts"],
            "judgements": ["conflicts"], "tags": ["enrich"], "tags_adj": ["tags", "conflicts"],
            "revise": ["judgements"]}
SUFFIX = {"scope": "scope.json", "enrich": "enrichment.md", "facts": "facts.json",
          "conflicts": "conflicts.json", "judgements": "judgements.json", "tags": "tags.json",
          "tags_adj": "tags.json", "revise": "judgements.json"}
TEMPLATE = {("scope", "coder"): "scope", ("enrich", "coder"): "enrich", ("facts", "coder"): "facts",
            ("conflicts", "coder"): "conflicts", ("conflicts", "adjudicator"): "conflicts_adjudicator",
            ("judgements", "coder"): "judgements", ("judgements", "adjudicator"): "judgements_adjudicator",
            ("tags", "coder"): "tags", ("tags_adj", "adjudicator"): "tags_adjudicator",
            ("revise", "adjudicator"): "reviser"}
GROUPS = {"genetics", "eugenics", "nature_nurture", "forensics"}
RELEVANCE = {"central", "relevant", "mention", NA}
STANCES = {"nature", "nurture", "both", NA}


def rel(p) -> str:
    try:
        return str(Path(p).resolve().relative_to(ROOT))
    except ValueError:
        return str(p)


def load_json(p):
    return json.loads(Path(p).read_text())


def write_json(p, data):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


def entry(imdb_id):
    return load_json(ENTRIES / f"{imdb_id}.json")


# ------------------------------------------------------------------------------------ run state

class Run:
    def __init__(self, path):
        self.path = Path(path).resolve()
        self.works = load_json(self.path / "works.json")["works"]
        sp = self.path / "state.json"
        self.state = load_json(sp) if sp.exists() else {"approved": {}, "agents": {}, "track": {}, "rounds": {}}

    def save(self):
        write_json(self.path / "state.json", self.state)

    def ids(self):
        return [w["imdb_id"] for w in self.works]

    def info(self, imdb_id):
        return next(w for w in self.works if w["imdb_id"] == imdb_id)

    def on_track(self, stage):
        tracks = STAGES[stage]["tracks"]
        if tracks is None:
            return self.ids()
        return [i for i in self.ids() if self.state["track"].get(i) in tracks]

    def agents(self, stage, role=None):
        return [a for a in self.state["agents"].get(stage, []) if role is None or a["role"] == role]

    def out_dir(self, agent):
        return self.path / agent["stage"] / agent["name"]

    def output(self, agent, imdb_id):
        if agent["stage"] == "enrich":
            return DOSSIERS / f"{imdb_id}.enrichment.md"
        return self.out_dir(agent) / f"{imdb_id}.{SUFFIX[agent['stage']]}"

    def agent_for(self, stage, imdb_id, role="coder", coder=1):
        for a in reversed(self.agents(stage, role)):  # the latest round first
            if imdb_id in a["works"] and (role != "coder" or a["coder"] == coder):
                return a
        return None

    # the settled file of a stage for a work (None: not there yet)
    def settled(self, stage, imdb_id):
        if stage == "scope":
            p = self.path / "scope/settled" / f"{imdb_id}.scope.json"
        elif stage == "enrich":
            p = DOSSIERS / f"{imdb_id}.enrichment.md"
        elif stage == "facts":
            a = self.agent_for("facts", imdb_id)
            p = a and self.output(a, imdb_id)
        elif stage == "conflicts":
            a = self.agent_for("conflicts", imdb_id, "adjudicator")
            p = a and self.output(a, imdb_id)
        elif stage == "judgements":
            p = None
            for a in reversed(self.agents("revise")):
                if imdb_id in a["works"] and self.output(a, imdb_id).exists():
                    p = self.output(a, imdb_id)
                    break
            if p is None:
                a = self.agent_for("judgements", imdb_id, "adjudicator")
                p = a and self.output(a, imdb_id)
        elif stage == "tags":
            p = None
            a = self.agent_for("tags_adj", imdb_id, "adjudicator")
            if a and self.output(a, imdb_id).exists():
                p = self.output(a, imdb_id)
            elif imdb_id not in self.flags():
                a = self.agent_for("tags", imdb_id)
                p = a and self.output(a, imdb_id)
        elif stage == "derived":
            p = self.path / "derived" / f"{imdb_id}.derived.json"
        else:
            raise ValueError(stage)
        return Path(p) if p and Path(p).exists() else None

    def flags(self):
        p = self.path / "tags_adj/flags.json"
        return load_json(p) if p.exists() else {}

    def derive_errors(self):
        p = self.path / "derived/report.json"
        return {i: r["errors"] for i, r in (load_json(p) if p.exists() else {}).items() if r["errors"]}


# ------------------------------------------------------------------------------------- checks

def check_scope_file(data, imdb_id) -> list[str]:
    errs = []
    need = ["imdb_id", "agent", "in_scope", "groups", "relevance", "nature_nurture", "storylines",
            "reason", "evidence", "doubts"]
    errs += [f"missing key {k}" for k in need if k not in data]
    if errs:
        return errs
    if data["imdb_id"] != imdb_id:
        errs.append(f"imdb_id {data['imdb_id']} is not {imdb_id}")
    groups = set(data["groups"])
    if groups - GROUPS:
        errs.append(f"unknown groups {sorted(groups - GROUPS)}")
    if (data["in_scope"] == "yes") != bool(groups):
        errs.append("in_scope must be yes exactly when groups is not empty")
    if groups == {"forensics"}:
        errs.append("forensics never stands alone")
    if data["relevance"] not in RELEVANCE:
        errs.append(f"relevance {data['relevance']!r}")
    elif (data["relevance"] == NA) == bool(groups & {"genetics", "eugenics"}):
        errs.append("relevance must be not_applicable exactly when neither genetics nor eugenics")
    if data["nature_nurture"] not in STANCES:
        errs.append(f"nature_nurture {data['nature_nurture']!r}")
    elif (data["nature_nurture"] == NA) == ("nature_nurture" in groups):
        errs.append("nature_nurture must be set exactly when the group is")
    for s in data["storylines"]:
        if s.get("relevance") not in RELEVANCE - {NA}:
            errs.append(f"storyline {s.get('label')!r}: relevance {s.get('relevance')!r}")
    if groups and not data["evidence"]:
        errs.append("no evidence for a work in scope")
    return errs


def check_file(stage, path, imdb_id, fill=False) -> list[str]:
    path = Path(path)
    if not path.exists():
        return ["missing"]
    if stage == "enrich":
        return [] if path.read_text().strip() else ["empty"]
    if stage == "facts":
        return vc.process(path, fill).errors
    try:
        data = load_json(path)
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"]
    errs = [f"null at {p}" for p in vc.find_nulls(data)]
    if stage == "scope":
        errs += check_scope_file(data, imdb_id)
    return errs


# ------------------------------------------------------------------------------------ planning

def batches(ids, n):
    return [ids[k:k + n] for k in range(0, len(ids), n)]


def plan_stage(run, stage, role):
    """Create the stage's agents for a role (coders, or the adjudicators of the same batches)."""
    cfg = STAGES[stage]
    existing = run.agents(stage)
    if role == "coder":
        if existing:
            return [a for a in existing if a["role"] == "coder"]
        ids = run.on_track(stage)
        series = [i for i in ids if run.info(i)["type"] == "series"]
        chunks = batches([i for i in ids if i not in series], cfg["batch"]) + [[i] for i in series]
        agents = []
        for b, chunk in enumerate(chunks, 1):
            for c in range(1, cfg["coders"] + 1):
                model = cfg["models"][c - 1]
                if stage == "enrich" and chunk[0] in series:
                    model = cfg["series_model"]
                agents.append({"name": f"{stage}-b{b:02d}-c{c}", "stage": stage, "role": "coder",
                               "coder": c, "batch": b, "model": model, "works": chunk})
        run.state["agents"][stage] = agents
        return agents
    # adjudicators: the coders' batches (conflicts, judgements), or new batches of the works that
    # need one (tags_adj: flagged works; revise: works with derivation errors, one round each time)
    if stage in ("conflicts", "judgements"):
        if any(a["role"] == "adjudicator" for a in existing):
            return [a for a in existing if a["role"] == "adjudicator"]
        adjs = [{"name": f"{stage}-b{b:02d}-adj", "stage": stage, "role": "adjudicator", "coder": "adjudicator",
                 "batch": b, "model": cfg["models"][-1], "works": a["works"]}
                for b, a in sorted({a["batch"]: a for a in existing if a["role"] == "coder"}.items())]
        run.state["agents"][stage] = existing + adjs
        return adjs
    ids = sorted(run.flags()) if stage == "tags_adj" else sorted(run.derive_errors())
    if stage == "tags_adj" and existing:
        return existing
    rnd = run.state["rounds"].get(stage, 0) + 1
    run.state["rounds"][stage] = rnd
    pre = "tagadj" if stage == "tags_adj" else f"rev-r{rnd}"
    adjs = [{"name": f"{pre}-b{b:02d}", "stage": stage, "role": "adjudicator", "coder": "adjudicator",
             "batch": b, "round": rnd, "model": cfg["models"][-1], "works": chunk}
            for b, chunk in enumerate(batches(ids, cfg["batch"]), 1)]
    run.state["agents"][stage] = existing + adjs
    return adjs


def inputs_for(run, agent, imdb_id) -> dict:
    stage, role = agent["stage"], agent["role"]
    out = {"dossier": DOSSIERS / f"{imdb_id}.md"}
    enr = DOSSIERS / f"{imdb_id}.enrichment.md"
    if stage != "enrich" and enr.exists():
        out["enrichment"] = enr
    if stage in ("conflicts", "judgements", "tags_adj", "revise"):
        out["facts"] = run.settled("facts", imdb_id)
    if stage in ("judgements", "revise"):
        out["conflicts"] = run.settled("conflicts", imdb_id)
    if role == "adjudicator" and stage in ("conflicts", "judgements"):
        for c in range(1, STAGES[stage]["coders"] + 1):
            a = run.agent_for(stage, imdb_id, "coder", c)
            out[f"{stage} analyst {c}"] = run.output(a, imdb_id)
    if stage == "tags_adj":
        out["tagger"] = run.output(run.agent_for("tags", imdb_id), imdb_id)
    if stage == "revise":
        out["judgements"] = run.settled("judgements", imdb_id)
    return out


def blockers(run, agent) -> list[str]:
    why = []
    tmpl = TEMPLATE[(agent["stage"], agent["role"])]
    if not (PROMPTS / f"{tmpl}.md").exists():
        why.append(f"no prompt template {tmpl}.md")
    for up in UPSTREAM[agent["stage"]]:
        if not run.state["approved"].get(up):
            why.append(f"stage {up} not approved")
    for i in agent["works"]:
        for label, p in inputs_for(run, agent, i).items():
            if p is None:
                why.append(f"{i}: no settled {label}")
            elif label == "dossier":
                if not p.exists():
                    why.append(f"{i}: no dossier")
            elif label != "enrichment":
                kind = label.split()[0] if label.split()[0] in SUFFIX else (
                    "tags" if label == "tagger" else label)
                if check_file(kind, p, i):
                    why.append(f"{i}: {label} not ready ({rel(p)})")
    return why


def extra_lines(run, agent, imdb_id) -> list[str]:
    if agent["stage"] == "tags_adj":
        return [f"    - `{f['tag']}`: tagger {f['tagger']}, rule {f['rule']} (basis: {f['basis']})"
                for f in run.flags().get(imdb_id, [])]
    if agent["stage"] == "revise":
        return [f"    - {e.splitlines()[0]}" for e in run.derive_errors().get(imdb_id, [])]
    return []


def render(run, agent) -> str:
    text = (PROMPTS / f"{TEMPLATE[(agent['stage'], agent['role'])]}.md").read_text()
    lines = []
    for i in agent["works"]:
        files = "; ".join(f"{k} `{rel(p)}`" for k, p in inputs_for(run, agent, i).items() if p is not None)
        lines.append(f"- {i} — {run.info(i)['title']} — {files}")
        lines += extra_lines(run, agent, i)
    fill = {"AGENT": agent["name"], "WORKS": "\n".join(lines), "N": str(len(agent["works"])),
            "OUTDIR": rel(run.out_dir(agent)), "RUN": rel(run.path)}
    for k, v in fill.items():
        text = text.replace("{" + k + "}", v)
    return text


# ---------------------------------------------------------------------------------- scope step

def scope_key(d):
    return (tuple(sorted(d["groups"])), d["relevance"], d["nature_nurture"])


def entry_scope_key(e):
    s = e["scope"]
    if s == "pending":
        return None
    return tuple(sorted(s["groups"])), s.get("nature_nurture", NA)


def compare_scope(a, b, e):
    """'agreed' when both checkers agree with each other and with the entry's groups and stance
    (and the entry's prominence does not contradict their relevance); else the reasons."""
    why = []
    if set(a["groups"]) != set(b["groups"]):
        why.append(f"groups: {sorted(a['groups'])} / {sorted(b['groups'])}")
    if a["nature_nurture"] != b["nature_nurture"]:
        why.append(f"nature vs nurture: {a['nature_nurture']} / {b['nature_nurture']}")
    if a["relevance"] != b["relevance"]:
        why.append(f"relevance: {a['relevance']} / {b['relevance']}")
    if not why:
        ek = entry_scope_key(e)
        if ek is None:
            why.append("the entry's scope is pending")
        else:
            if set(ek[0]) != set(a["groups"]):
                why.append(f"entry groups {list(ek[0])}, checkers {sorted(a['groups'])}")
            if ek[1] != a["nature_nurture"]:
                why.append(f"entry stance {ek[1]}, checkers {a['nature_nurture']}")
            prom = e["scope"].get("prominence", NA)
            if (prom == "plot_theme" and a["relevance"] == "mention") or \
                    (prom == "mention" and a["relevance"] in ("central", "relevant")):
                why.append(f"entry prominence {prom}, checkers' relevance {a['relevance']}")
    return why


def cmd_scope_compare(run):
    questions, agreed, doubts, missing = {}, [], [], []
    for i in run.ids():
        a1, a2 = run.agent_for("scope", i, "coder", 1), run.agent_for("scope", i, "coder", 2)
        if not a1 or not a2 or check_file("scope", run.output(a1, i), i) or check_file("scope", run.output(a2, i), i):
            missing.append(i)
            continue
        A, B, e = load_json(run.output(a1, i)), load_json(run.output(a2, i)), entry(i)
        why = compare_scope(A, B, e)
        if why:
            questions[i] = {"why": why, "entry": e["scope"], "A": A, "B": B}
        else:
            agreed.append(i)
            if A["doubts"] or B["doubts"]:
                doubts.append((i, A["doubts"] + B["doubts"]))
    write_json(run.path / "scope/compare.json", {"agreed": agreed, "questions": sorted(questions),
                                                  "missing": missing})
    md = [f"# Scope check: questions for the curator ({len(questions)} works)", "",
          f"{len(agreed)} works agreed (both checkers and the entry); {len(missing)} not ready.", ""]
    for i, q in questions.items():
        A, B, s = q["A"], q["B"], q["entry"]
        md += [f"## {run.info(i)['title']} ({i})", "", "Differences: " + "; ".join(q["why"]), "",
               "Entry: " + ("pending" if s == "pending" else
                            f"{s['groups']}, prominence {s['prominence']}, stance {s['nature_nurture']}. {s['rationale']}"), ""]
        for tag, d in (("Checker A", A), ("Checker B", B)):
            md += [f"**{tag}:** {d['groups']}, relevance {d['relevance']}, stance {d['nature_nurture']}. {d['reason']}"]
            md += [f"- {x}" for x in d["evidence"][:4]]
            md += [f"- doubt: {x['question']} ({x['scenes']}); chose {x['chose']}" for x in d["doubts"]]
            md += [f"- storyline {s_['label']}: {s_['relevance']} ({s_['content']})" for s_ in d["storylines"]]
            md.append("")
    if doubts:
        md += ["## Agreed, with doubts the checkers raised", ""]
        for i, ds in doubts:
            md += [f"- {run.info(i)['title']} ({i}): " + " | ".join(f"{x['question']} → {x['chose']}" for x in ds)]
    (run.path / "scope/questions.md").write_text("\n".join(md) + "\n")
    print(f"{len(agreed)} agreed, {len(questions)} questions, {len(missing)} not ready; see {rel(run.path / 'scope/questions.md')}")


def track_of(groups):
    groups = set(groups)
    if not groups:
        return "out"
    if groups <= {"nature_nurture", "forensics"}:
        return "tags_only"
    return "full"


def new_entry_scope(old, groups, relevance, stance, rationale=None, curator=False):
    groups = sorted(groups)
    prom = NA
    if "genetics" in groups:
        prom = "plot_theme" if relevance in ("central", "relevant") else "mention"
    base = {} if old == "pending" else dict(old)
    out = {"groups": groups, "prominence": prom, "nature_nurture": stance, "relevance": relevance,
           "rationale": rationale or base.get("rationale", "Set by the codification scope check."),
           "origin": "curator" if curator else base.get("origin", "ai"),
           "reviewed": "yes" if curator else base.get("reviewed", "no")}
    return out


def cmd_scope_settle(run, rulings_path=None, dry_run=False):
    from update_entry import update_entry
    cmp = load_json(run.path / "scope/compare.json")
    rulings = load_json(rulings_path) if rulings_path else {}
    unresolved = [i for i in cmp["questions"] + cmp["missing"] if i not in rulings]
    if unresolved:
        print(f"unresolved ({len(unresolved)}): {' '.join(unresolved)}")
    for i in run.ids():
        if i in rulings:
            r = rulings[i]
            source, groups, relv, stance = "curator", r["groups"], r["relevance"], r["nature_nurture"]
            storylines, note = r.get("storylines", []), r.get("note", "")
        elif i in cmp["agreed"]:
            A = load_json(run.output(run.agent_for("scope", i, "coder", 1), i))
            source, groups, relv, stance = "agreed", A["groups"], A["relevance"], A["nature_nurture"]
            storylines, note = A["storylines"], ""
        else:
            continue
        settled = {"imdb_id": i, "groups": sorted(groups), "relevance": relv, "nature_nurture": stance,
                   "storylines": storylines, "source": source, "note": note,
                   "checkers": [rel(run.output(run.agent_for("scope", i, "coder", k), i)) for k in (1, 2)]}
        e = entry(i)
        scope = new_entry_scope(e["scope"], groups, relv, stance,
                                rationale=(f"Curator ruling ({date.today()}): {note}" if source == "curator" and note
                                           else None), curator=source == "curator")
        changes = {"scope": scope}
        rated = ("genetics" in groups and scope["prominence"] == "plot_theme") or "eugenics" in groups
        ev = e["evaluation"]
        if rated and "not_evaluated" in ev.values():
            changes["evaluation"] = {k: ("pending" if v == "not_evaluated" else v) for k, v in ev.items()}
        changed = update_entry(i, changes, allow_protected=True, dry_run=dry_run)
        if dry_run:
            print(f"{i} ({source}): would change {changed or 'nothing'} → track {track_of(groups)}")
        else:
            write_json(run.path / "scope/settled" / f"{i}.scope.json", settled)
            run.state["track"][i] = track_of(groups)
    if not unresolved and not dry_run:
        run.state["approved"]["scope"] = f"settled {date.today()}"
    run.save()
    tracks = [run.state["track"].get(i, "unresolved") for i in run.ids()]
    print({t: tracks.count(t) for t in sorted(set(tracks))})


# --------------------------------------------------------------------------------- tags step

def cmd_tag_flags(run):
    import derive_tags as DT
    tl = load_json(TAG_LIST)
    wanted = DT.derived_tags(tl)
    checked = [t for t in tl["hand_coded_in_trial"] if tl["obtained"].get(t) == "derived_facts_conflicts"]
    flags = {}
    for i in run.on_track("tags_adj"):
        f, c = run.settled("facts", i), run.settled("conflicts", i)
        a = run.agent_for("tags", i)
        t = a and run.output(a, i)
        if not (f and c and t and t.exists()):
            print(f"{i}: facts, conflicts or tags not ready")
            continue
        d = DT.derive_work(load_json(f), load_json(c), {}, wanted)
        tagger = load_json(t)["tags"]
        diff = [{"tag": tg, "tagger": tagger.get(tg, "no"), "rule": d["tags"][tg], "basis": d["basis"][tg]}
                for tg in checked if tagger.get(tg, "no") != d["tags"][tg]]
        if diff:
            flags[i] = diff
    write_json(run.path / "tags_adj/flags.json", flags)
    print(f"{len(flags)} works with flagged tags ({sum(map(len, flags.values()))} tags); render --stage tags_adj")


# ---------------------------------------------------------------------------------- derivation

def derive_files(run, judgement_files: dict) -> dict:
    """{imdb_id: judgements path} → {imdb_id: {"errors", "warnings", "derived"}}"""
    import derive_common as C
    import derive_portrayal as D
    out = {}
    for i, jp in judgement_files.items():
        try:
            facts = C.Facts(C.load_json(run.settled("facts", i)))
            cp = run.settled("conflicts", i)
            conflicts = C.Conflicts(C.load_json(cp) if cp else {"entries": []})
            sc = run.settled("scope", i)
            groups = load_json(sc)["groups"] if sc else None
            derived, rep = D.derive(C.load_json(jp), i, facts, conflicts, groups)
            out[i] = {**rep.as_dict(), "derived": derived}
        except Exception as exc:  # report and go on
            out[i] = {"errors": [f"derivation failed: {exc.__class__.__name__}: {exc}"], "warnings": []}
    return out


def cmd_derive(run):
    files = {i: run.settled("judgements", i) for i in run.on_track("revise")}
    missing = [i for i, p in files.items() if p is None]
    res = derive_files(run, {i: p for i, p in files.items() if p})
    report = {}
    for i, r in res.items():
        if "derived" in r:
            write_json(run.path / "derived" / f"{i}.derived.json", r["derived"])
        report[i] = {"errors": r["errors"], "warnings": r["warnings"], "judgements": rel(files[i])}
    write_json(run.path / "derived/report.json", report)
    bad = [i for i, r in report.items() if r["errors"]]
    print(f"{len(res)} derived; {len(bad)} with errors; {len(missing)} without settled judgements")
    if bad:
        print("errors in: " + " ".join(bad) + "  → render --stage revise, then derive again")


def cmd_check_derivation(run, folder):
    files = {p.name.split(".")[0]: p for p in Path(folder).glob("*.judgements.json")}
    for i, r in derive_files(run, files).items():
        print(f"{i}: {len(r['errors'])} errors")
        for e in r["errors"]:
            print("   " + e.splitlines()[0])


# ------------------------------------------------------------------------------------- settle

def rules_version():
    try:
        return subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%h %cs", "--",
                               "docs/agent_docs", "code/codification"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return "unknown"


def cmd_settle(run, allow_errors=False):
    errors = run.derive_errors()
    if errors and not allow_errors:
        sys.exit(f"derivation errors in {len(errors)} works; fix them (revise) or pass --allow-errors")
    version, n = rules_version(), 0
    for i in run.ids():
        track = run.state["track"].get(i)
        if track in (None, "out"):
            continue
        files = {"scope": run.settled("scope", i), "tags": run.settled("tags", i)}
        if track == "full":
            files.update({s: run.settled(s, i) for s in ("facts", "conflicts", "judgements", "derived")})
        gaps = [s for s, p in files.items() if p is None]
        if gaps:
            print(f"{i}: not settled ({', '.join(gaps)}); skipped")
            continue
        d = CODINGS / i
        for s, p in files.items():
            write_json(d / f"{s}.json", load_json(p))
        agents = {s: [{"name": a["name"], "role": a["role"], "model": a["model"]}
                      for a in run.agents(s) if i in a["works"]] for s in STAGES}
        write_json(d / "meta.json", {
            "imdb_id": i, "run": rel(run.path), "settled": str(date.today()), "track": track,
            "rules_version": version, "sources": {s: rel(p) for s, p in files.items()},
            "agents": {s: a for s, a in agents.items() if a}, "errors": errors.get(i, []),
            "curator": [], "confidence": load_json(files["derived"]).get("confidence", NA) if track == "full" else NA})
        n += 1
    print(f"{n} works settled into {rel(CODINGS)}")


# --------------------------------------------------------------------------------------- main

def cmd_status(run):
    print(f"approved: {json.dumps(run.state['approved'])}")
    tracks = [run.state["track"].get(i, "unresolved") for i in run.ids()]
    print("tracks: " + json.dumps({t: tracks.count(t) for t in sorted(set(tracks))}))
    for stage in STAGES:
        ags = run.agents(stage)
        if not ags:
            continue
        files = [(a, i) for a in ags for i in a["works"]]
        ok = sum(not check_file(stage if stage != "tags_adj" else "tags", run.output(a, i), i) for a, i in files)
        print(f"  {stage:11s} {len(ags):3d} agents, {ok}/{len(files)} files valid")
    if run.flags():
        print(f"  flagged tags in {len(run.flags())} works")
    if (run.path / "derived/report.json").exists():
        print(f"  derivation errors in {len(run.derive_errors())} works")


def cmd_init(path, ids):
    path = Path(path)
    if (path / "works.json").exists():
        sys.exit(f"{path}/works.json exists")
    works = []
    for i in ids:
        e = entry(i)
        works.append({"imdb_id": i, "title": e["title"]["en"], "type": e["type"], "year": e.get("year")})
    write_json(path / "works.json", {"works": works})
    (path / "launch.md").write_text(f"# Launch log: {path.name}\n\n| agent | model | date | result |\n|---|---|---|---|\n")
    print(f"{len(works)} works in {rel(path)}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["init", "render", "check", "approve", "scope-compare", "scope-settle",
                                        "tag-flags", "derive", "check-derivation", "settle", "status"])
    ap.add_argument("--run", required=True)
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--ids-file")
    ap.add_argument("--stage", choices=list(STAGES))
    ap.add_argument("--role", choices=["coder", "adjudicator"])
    ap.add_argument("--note", default="")
    ap.add_argument("--rulings")
    ap.add_argument("--files")
    ap.add_argument("--fill", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--allow-errors", action="store_true")
    a = ap.parse_args(argv)
    if a.command == "init":
        ids = a.ids or Path(a.ids_file).read_text().split()
        return cmd_init(a.run, ids)
    run = Run(a.run)
    if a.command == "render":
        role = a.role or ("coder" if STAGES[a.stage]["coders"] else "adjudicator")
        agents = plan_stage(run, a.stage, role)
        run.save()
        if not agents:
            print(f"no works for {a.stage} yet (scope not settled, or nothing flagged)")
        outdir = run.path / "rendered" / a.stage
        outdir.mkdir(parents=True, exist_ok=True)
        for ag in agents:
            why = blockers(run, ag)
            if why:
                print(f"{ag['name']}: blocked: " + "; ".join(why[:5]))
                continue
            (run.out_dir(ag) / "scratch").mkdir(parents=True, exist_ok=True)
            (outdir / f"{ag['name']}.md").write_text(render(run, ag))
            print(f"{ag['name']} ({ag['model']}): {rel(outdir / (ag['name'] + '.md'))}")
    elif a.command == "check":
        bad = 0
        for ag in run.agents(a.stage):
            for i in ag["works"]:
                errs = check_file(a.stage if a.stage != "tags_adj" else "tags", run.output(ag, i), i, a.fill)
                if errs:
                    bad += 1
                    print(f"{ag['name']} {i}: " + "; ".join(errs[:3]))
        print(f"{bad} files with problems")
        return 1 if bad else 0
    elif a.command == "approve":
        run.state["approved"][a.stage] = a.note or str(date.today())
        run.save()
    elif a.command == "scope-compare":
        cmd_scope_compare(run)
    elif a.command == "scope-settle":
        cmd_scope_settle(run, a.rulings, a.dry_run)
    elif a.command == "tag-flags":
        cmd_tag_flags(run)
    elif a.command == "derive":
        cmd_derive(run)
    elif a.command == "check-derivation":
        cmd_check_derivation(run, a.files)
    elif a.command == "settle":
        cmd_settle(run, a.allow_errors)
    elif a.command == "status":
        cmd_status(run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
