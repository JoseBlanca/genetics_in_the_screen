"""Production driver of the codification pipeline (docs/codification_pipeline.md).

Agents are launched by the Claude session, not by this script: it plans the batches, renders each
agent's prompt once its inputs are ready and the stage before it is approved, checks what the
agents wrote, runs the scripted steps (scope comparison, tag flags, derivation) and copies the
settled codings to the run's codings folder, `<codings>/<imdb_id>/`. Nothing is read from or written
to `works/entries` or `works/codings`: a work needs no entry. The session launches each rendered prompt as a
background agent with the model the plan names and logs it in `<run>/launch.md`.

    uv run runs/shared/code/codify.py init    --run runs/<name> --works-file FILE --first-stage scope|enrich
    uv run runs/shared/code/codify.py render  --run R --stage scope            # → R/rendered/scope/<agent>.md
    uv run runs/shared/code/codify.py check   --run R --stage scope
    uv run runs/shared/code/codify.py scope-compare --run R                    # → R/scope/questions.md
    uv run runs/shared/code/codify.py scope-settle  --run R [--rulings R/scope/rulings.json]
    uv run runs/shared/code/codify.py render  --run R --stage enrich           # then split, facts, conflicts, …
    uv run runs/shared/code/codify.py split-compare --run R                    # → R/split/compare.json; adjudicators
    uv run runs/shared/code/codify.py render  --run R --stage split --role adjudicator   # the series that differ
    uv run runs/shared/code/codify.py warnings-merge --run R                   # → R/warnings/settled/
    uv run runs/shared/code/codify.py render  --run R --stage conflicts --role adjudicator
    uv run runs/shared/code/codify.py approve --run R --stage facts --note "checked, 2026-12-19"
    uv run runs/shared/code/codify.py tag-flags --run R                        # rule vs tagger → tags_adj
    uv run runs/shared/code/codify.py derive  --run R                          # errors → render --stage revise
    uv run runs/shared/code/codify.py check-derivation --run R --files DIR     # for the revisers
    uv run runs/shared/code/codify.py settle  --run R                          # → <codings>/<id>/
    uv run runs/shared/code/codify.py status  --run R

The works file is a JSON list of {"imdb_id", "title", "type", "year", "stories", "leads",
"double_coded"}. `init` writes them to `<run>/works.json` with the run's settings (run_settings.py):
the folders of the sheets, the prompts, the dossiers (`<run>/dossiers`, where the session copies those
that exist: `<id>.md`, `<id>.enrichment.md` and, for a series, `episodes/<id>.md`) and the settled
codings (`runs/shared/codings`), and the first stage. With `--first-stage enrich` the enrichment comes
before the scope check and covers every work: its agents also write the dossiers that do not exist.

Stages, in order: scope → enrich → split (series only) → facts → conflicts → judgements →
practitioners; facts → warnings; enrich → tags; then tag flags (tags_adj), the derivation and its
revisers (revise), and settle. Works marked `double_coded` in works.json get a second, independent
facts coder and a second tagger (curator, 2026-12-21); only the first feeds the later stages.
Practitioners and warnings coders read the settled facts (and judgements) from `<run>/codings/<id>/`,
copied there when their prompts are rendered. The scope check decides each
work's track: `out` (in no group and no field drives it: nothing more), `tags_only` (nature versus
nurture only, with or without forensics, and no other field that drives it: enrichment, facts, conflicts and tags, no portrayal; decision 32, and the curator
2026-12-22 for facts and conflicts, which give their answer to what makes us) or `full`.

Prompt templates: `<prompts>/<template>.md`, with {AGENT} {WORKS} {N} {OUTDIR} {RUN} {SHEETS}
{DOSSIERS} {CODINGS} {IDS}, and for the practitioners adjudicator {FIRST} {SECOND} {DISAGREEMENTS}. `check
--agent NAME` checks one agent's files (the agents run it on their own folder).
Folders: `<run>/<stage>/<agent>/` for each agent's output (enrichment goes next to the dossier),
`<run>/rendered/<stage>/<agent>.md`, `<run>/scope/` (comparison, rulings, settled scopes),
`<run>/tags_adj/flags.json`, `<run>/derived/`, `<run>/state.json`.
"""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent  # this folder's own copies, never those of code/
sys.path.insert(0, str(HERE / "codification"))
sys.path.insert(0, str(HERE))

import practitioners as PR  # noqa: E402
import run_settings as RS  # noqa: E402
import story_fields as SF  # noqa: E402
import storylines as SL  # noqa: E402
import validate_coding as vc  # noqa: E402
import warning_adjudication as WA  # noqa: E402
import warning_coding as WC  # noqa: E402

ROOT = RS.ROOT
NA = "not_applicable"

# stage: coders (number), adjudicator, batch size, models (coders…, then the adjudicator), tracks
STAGES = {
    "scope":      {"coders": 2, "adj": False, "batch": 5, "models": ["opus", "opus"], "tracks": None},
    "enrich":     {"coders": 1, "adj": False, "batch": 5, "models": ["sonnet"], "series_model": "opus",
                   "tracks": ("full", "tags_only")},
    "split":      {"coders": 2, "adj": True, "batch": 1, "models": ["opus", "opus", "opus"], "tracks": ("full",),
                   "series_only": True},
    # facts and conflicts also for the nature-nurture works (tags_only), for their AC-H1 answer (curator, 2026-12-22)
    "facts":      {"coders": 1, "adj": False, "batch": 5, "models": ["opus"], "tracks": ("full", "tags_only"),
                   "double": True},
    "conflicts":  {"coders": 2, "adj": True, "batch": 5, "models": ["opus", "opus", "opus"],
                   "tracks": ("full", "tags_only")},
    "judgements": {"coders": 2, "adj": True, "batch": 5, "models": ["opus", "opus", "opus"], "tracks": ("full",)},
    "tags":       {"coders": 1, "adj": False, "batch": 10, "models": ["sonnet"], "tracks": ("full", "tags_only"),
                   "double": True},
    "tags_adj":   {"coders": 0, "adj": True, "batch": 10, "models": ["opus"], "tracks": ("full",)},
    "practitioners": {"coders": 2, "adj": True, "batch": 5, "models": ["opus", "opus", "opus"], "tracks": ("full",)},
    "warnings":   {"coders": 2, "adj": True, "batch": 5, "models": ["opus", "opus", "opus"], "tracks": ("full",)},
    "revise":     {"coders": 0, "adj": True, "batch": 5, "models": ["opus"], "tracks": ("full",)},
}
NEW_DOSSIERS = 3  # works (or series with known episodes) in an enrichment batch
UPSTREAM = {"scope": [], "enrich": ["scope"], "split": ["scope", "enrich"], "facts": ["scope", "enrich", "split"], "conflicts": ["facts"],
            "practitioners": ["facts", "judgements"], "warnings": ["facts"],
            "judgements": ["conflicts"], "tags": ["scope", "enrich"], "tags_adj": ["tags", "conflicts"],
            "revise": ["judgements"]}
SUFFIX = {"scope": "scope.json", "enrich": "enrichment.md", "facts": "facts.json",
          "conflicts": "conflicts.json", "judgements": "judgements.json", "tags": "tags.json",
          "tags_adj": "tags.json", "revise": "judgements.json", "split": "storylines.json",
          "practitioners": "practitioners.json", "warnings": "warnings.json"}
TEMPLATE = {("scope", "coder"): "scope", ("enrich", "coder"): "enrich", ("facts", "coder"): "facts",
            ("conflicts", "coder"): "conflicts", ("conflicts", "adjudicator"): "conflicts_adjudicator",
            ("judgements", "coder"): "judgements", ("judgements", "adjudicator"): "judgements_adjudicator",
            ("tags", "coder"): "tags", ("tags_adj", "adjudicator"): "tags_adjudicator",
            ("revise", "adjudicator"): "reviser", ("split", "coder"): "split",
            ("split", "adjudicator"): "split_adjudicator", ("practitioners", "coder"): "practitioners",
            ("practitioners", "adjudicator"): "practitioners_adjudicate", ("warnings", "coder"): "warnings",
            ("warnings", "adjudicator"): "warnings_adjudicate"}
# the later prompts that list a series' settled storylines
STORYLINE_STAGES = ("facts", "conflicts", "judgements", "practitioners", "warnings", "revise")
# the prompts that list the fields of each work: from the settled scope before the facts are coded, then,
# for a series, from the facts of each unit
FIELD_STAGES = ("split", *STORYLINE_STAGES)
# an enrichment file of the genetic sheets lacks these sections, and has to be completed
USUAL = "## How usual or new the practice is in the story"
THE_SERIES = "## The series"  # of an episode that is a work by itself
DOSSIER_SECTION = "## Synopsis"
GROUPS = {"genetics", "eugenics", "nature_nurture", "forensics"}
STANCES = {"nature", "nurture", "both", NA}
DECIDERS = {"curator", "session"}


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


# ------------------------------------------------------------------------------------ run state

class Run:
    def __init__(self, path):
        self.path = Path(path).resolve()
        self.works = load_json(self.path / "works.json")["works"]
        self.settings = RS.read_settings(self.path)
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
        if tracks is None or stage == self.settings.first_stage:
            return self.ids()
        ids = [i for i in self.ids() if self.state["track"].get(i) in tracks]
        if STAGES[stage].get("series_only"):
            ids = [i for i in ids if self.is_series(i)]
        return ids

    def is_series(self, imdb_id):
        return self.info(imdb_id)["type"] == "series"

    def is_episode(self, imdb_id):
        return self.info(imdb_id)["type"] == "episode"

    def dossier(self, imdb_id):
        return self.settings.dossiers / f"{imdb_id}.md"

    def upstream(self, stage):
        """The stages to approve before this one."""
        if self.settings.first_stage == "enrich" and stage in ("enrich", "scope"):
            return [] if stage == "enrich" else ["enrich"]
        return UPSTREAM[stage]

    def is_double(self, imdb_id):
        return self.info(imdb_id)["double_coded"]

    def codings(self):
        """Where the practitioners and warnings coders read the settled facts and judgements."""
        return self.path / "codings"

    def agents(self, stage, role=None):
        return [a for a in self.state["agents"].get(stage, []) if role is None or a["role"] == role]

    def out_dir(self, agent):
        return self.path / agent["stage"] / agent["name"]

    def output(self, agent, imdb_id):
        if agent["stage"] == "enrich":
            return self.settings.dossiers / f"{imdb_id}.enrichment.md"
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
            p = self.settings.dossiers / f"{imdb_id}.enrichment.md"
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
        elif stage == "split":
            p = None
            if imdb_id in self.split_compare().get("agreed", []):
                a = self.agent_for("split", imdb_id)
                p = a and self.output(a, imdb_id)
            else:
                a = self.agent_for("split", imdb_id, "adjudicator")
                p = a and self.output(a, imdb_id)
        elif stage == "practitioners":
            a = self.agent_for("practitioners", imdb_id, "adjudicator")
            p = a and self.output(a, imdb_id)
        elif stage == "warnings":
            p = self.path / "warnings/settled" / f"{imdb_id}.warnings.json"
        elif stage == "derived":
            p = self.path / "derived" / f"{imdb_id}.derived.json"
        else:
            raise ValueError(stage)
        return Path(p) if p and Path(p).exists() else None

    def split_compare(self):
        p = self.path / "split/compare.json"
        return load_json(p) if p.exists() else {}

    def flags(self):
        p = self.path / "tags_adj/flags.json"
        return load_json(p) if p.exists() else {}

    def derive_errors(self):
        p = self.path / "derived/report.json"
        return {i: r["errors"] for i, r in (load_json(p) if p.exists() else {}).items() if r["errors"]}


# ------------------------------------------------------------------------------------- checks

def check_scope_file(data, imdb_id) -> list[str]:
    errs = []
    need = ["imdb_id", "agent", "in_scope", "fields", "groups", "nature_nurture", "storylines",
            "reason", "evidence", "doubts"]
    errs += [f"missing key {k}" for k in need if k not in data]
    if errs:
        return errs
    if "relevance" in data:
        errs.append("relevance is given for each field, not for the work")
    if data["imdb_id"] != imdb_id:
        errs.append(f"imdb_id {data['imdb_id']} is not {imdb_id}")
    errs += check_fields_list(data["fields"], "fields")
    if errs:
        return errs
    groups, driving = set(data["groups"]), driving_fields(data["fields"])
    if (data["in_scope"] == "yes") != bool(groups or driving):
        errs.append("in_scope must be yes exactly when a field drives the story or groups is not empty")
    if groups == {"forensics"}:
        errs.append("forensics never stands alone")
    errs += check_settled_part(data) + check_identification(data["fields"], groups)
    if data["in_scope"] == "yes" and not data["evidence"]:
        errs.append("no evidence for a work in scope")
    return errs


def check_settled_part(data) -> list[str]:
    """What a checker's file and a ruling both say: groups, stance and storylines, and the genetic field."""
    groups, driving = set(data["groups"]), driving_fields(data["fields"])
    errs = [f"unknown groups {sorted(groups - GROUPS)}"] if groups - GROUPS else []
    if data["nature_nurture"] not in STANCES:
        errs.append(f"nature_nurture {data['nature_nurture']!r}")
    elif (data["nature_nurture"] == NA) == ("nature_nurture" in groups):
        errs.append("nature_nurture must be set exactly when the group is")
    errs += check_genetic_field(data["fields"], groups)
    for s in data["storylines"]:
        where = f"storyline {s.get('label')!r}"
        errs += [f"{where}: no {k}" for k in ("label", "episodes", "content") if k not in s]
        line_errs = check_fields_list(s.get("fields"), where)
        errs += line_errs
        if not line_errs:
            errs += [f"{where}: {f} drives a storyline and not the series"
                     for f in driving_fields(s["fields"]) if f not in driving]
    return errs


def driving_fields(records) -> tuple[str, ...]:
    return SF.sort_fields(r["field"] for r in records if SF.is_driving(r))


def format_driving(records) -> str:
    """The fields that drive a story, with their relevance only."""
    return SF.format_fields({**r, "identification": "no"} for r in records if SF.is_driving(r))


def genetic_relevance(records, groups) -> str:
    """How relevant the genetic or eugenic content is, as the genetics sheets define it: the relevance of
    the genetic field; not_applicable to a work in neither group."""
    if not {"genetics", "eugenics"} & set(groups):
        return NA
    return next(r["relevance"] for r in records if r["field"] == SF.Field.GENETIC)


def identified_by_dna(records) -> str:
    return "yes" if any(r["identification"] == "yes" for r in records) else "no"


def check_fields_list(records, where) -> list[str]:
    if not isinstance(records, list):
        return [f"{where}: no list of fields"]
    errs = [e for r in records for e in SF.check_field_record(r, where)]
    if errs:
        return errs
    names = [r["field"] for r in records]
    return [f"{where}: {f} twice" for f in SF.sort_fields(names) if names.count(f) > 1]


def check_genetic_field(records, groups) -> list[str]:
    """The genetic field against the groups (scope sheet §4.2 to §4.4)."""
    errs = []
    drives = SF.Field.GENETIC in driving_fields(records)
    if groups & {"genetics", "eugenics"} and not any(r["field"] == SF.Field.GENETIC for r in records):
        errs.append("genetics or eugenics: genetic must be among the fields")
    if "nature_nurture" in groups and not drives:
        errs.append("nature_nurture: genetic must drive the story")
    return errs


def check_identification(records, groups) -> list[str]:
    if identified_by_dna(records) == "yes" and (groups or SF.Field.GENETIC not in driving_fields(records)):
        return ["identification yes only when genetic drives the story and the work is in no group"]
    return []


def people_of(run, imdb_id):
    """The people the practitioners step codes in a work, from its settled facts and judgements."""
    return PR.find_people(load_json(run.settled("facts", imdb_id)), load_json(run.settled("judgements", imdb_id)))


def check_units_of(run, imdb_id, facts) -> list[str]:
    """A series' fact units against its settled split (facts sheet §2, "settled split")."""
    sp = run.settled("split", imdb_id) if run.is_series(imdb_id) else None
    if sp is None:
        return []
    split = SL.parse_split(load_json(sp))
    return [f"{imdb_id}: {e}" for e in SL.check_units(split, facts["units"], facts["coding_basis"])]


def check_fields_of(run, imdb_id, facts) -> list[str]:
    """The fields of a fact coding against the settled scope: the same fields drive the work, as relevant. In a
    series each unit is driven by some of them, each of them drives a unit, and a unit may give a field another
    relevance than the series has. Other fields may be added as mentions."""
    sc = run.settled("scope", imdb_id)
    if sc is None:
        return [f"{imdb_id}: the scope is not settled"]
    settled = load_json(sc)["fields"]
    drives, listed = driving_fields(settled), format_driving(settled)
    whole = [r for r in facts["fields"] if r["unit"] == NA]
    units = [r for r in facts["fields"] if r["unit"] != NA]
    errs = [f"{imdb_id}: {f} drives a unit; settled: {listed}"
            for f in driving_fields(units) if f not in drives]
    if units:
        errs += [f"{imdb_id}: {f} drives no unit; settled: {listed}"
                 for f in drives if f not in driving_fields(units)]
        if identified_by_dna(units) != identified_by_dna(settled):
            errs.append(f"{imdb_id}: identification is {identified_by_dna(units)} in the units; "
                        f"settled: {identified_by_dna(settled)}")
    if whole or not units:
        coded = format_driving(whole)
        if coded != listed:
            errs.append(f"{imdb_id}: the fields that drive the story are {coded}; settled: {listed}")
        if identified_by_dna(whole) != identified_by_dna(settled):
            errs.append(f"{imdb_id}: identification is {identified_by_dna(whole)}; "
                        f"settled: {identified_by_dna(settled)}")
    return errs


def check_evidence(run, path, imdb_id) -> list[str]:
    """An enrichment file and the dossier it goes with."""
    dossier, text = run.dossier(imdb_id), path.read_text(encoding="utf-8")
    if not dossier.exists():
        return [f"no dossier {dossier.name}"]
    errs = []
    if DOSSIER_SECTION not in dossier.read_text(encoding="utf-8"):
        errs.append(f"{dossier.name} has no section '{DOSSIER_SECTION}'")
    needed = (USUAL, THE_SERIES) if run.is_episode(imdb_id) else (USUAL,)
    return errs + [f"no section '{s}'" for s in needed if s not in text]


def check_file(stage, path, imdb_id, fill=False, run=None) -> list[str]:
    path = Path(path)
    if not path.exists():
        return ["missing"]
    if stage == "enrich":
        return check_evidence(run, path, imdb_id)
    if stage == "facts":
        errs = vc.process(path, fill).errors
        if errs or run is None:
            return errs
        facts = load_json(path)
        return check_units_of(run, imdb_id, facts) + check_fields_of(run, imdb_id, facts)
    try:
        data = load_json(path)
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"]
    errs = [f"null at {p}" for p in vc.find_nulls(data)]
    if stage == "scope":
        errs += check_scope_file(data, imdb_id)
    elif stage == "split":
        errs += SL.check_split(data, imdb_id, SL.read_episode_ids(run.settings.dossiers / "episodes"))
    elif stage == "practitioners":
        errs += PR.check_coding(data, imdb_id, people_of(run, imdb_id))
    elif stage == "warnings":
        errs += WC.check_coding(data, WC.read_facts(run.settled("facts", imdb_id)))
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
        series = [i for i in ids if run.is_series(i)]
        singles = [i for i in ids if i not in series]
        new = [i for i in singles if stage == "enrich" and not run.dossier(i).exists()]  # more work: smaller batches
        # series coded for one or a few known episodes can share an agent too
        led = [i for i in series if stage == "enrich" and run.info(i)["leads"]]
        chunks = (batches(new, NEW_DOSSIERS) + batches([i for i in singles if i not in new], cfg["batch"])
                  + batches(led, NEW_DOSSIERS) + [[i] for i in series if i not in led])
        agents = []
        for b, chunk in enumerate(chunks, 1):
            for c in range(1, cfg["coders"] + 1):
                model = cfg["models"][c - 1]
                if stage == "enrich" and chunk[0] in series:
                    model = cfg["series_model"]
                agents.append({"name": f"{stage}-b{b:02d}-c{c}", "stage": stage, "role": "coder",
                               "coder": c, "batch": b, "model": model, "works": chunk})
        if cfg.get("double"):  # a second, independent coder for the double-coded works (curator, 2026-12-21)
            dbl = [i for i in ids if run.is_double(i)]
            dchunks = batches([i for i in dbl if i not in series], cfg["batch"]) + [[i] for i in dbl if i in series]
            for b, chunk in enumerate(dchunks, 1):
                agents.append({"name": f"{stage}-d{b:02d}-c2", "stage": stage, "role": "coder", "coder": 2,
                               "batch": f"d{b:02d}", "model": cfg["models"][0], "works": chunk})
        run.state["agents"][stage] = agents
        return agents
    # adjudicators: the coders' batches (conflicts, judgements), or new batches of the works that
    # need one (tags_adj: flagged works; revise: works with derivation errors, one round each time)
    if stage in ("conflicts", "judgements", "practitioners", "warnings"):
        if any(a["role"] == "adjudicator" for a in existing):
            return [a for a in existing if a["role"] == "adjudicator"]
        adjs = [{"name": f"{stage}-b{b:02d}-adj", "stage": stage, "role": "adjudicator", "coder": "adjudicator",
                 "batch": b, "model": cfg["models"][-1], "works": a["works"]}
                for b, a in sorted({a["batch"]: a for a in existing if a["role"] == "coder"}.items())]
        run.state["agents"][stage] = existing + adjs
        return adjs
    if stage == "split":  # the series whose two splits differ, one adjudicator each, added as they differ
        adjs = [a for a in existing if a["role"] == "adjudicator"]
        have = {a["works"][0] for a in adjs}
        new = [{"name": f"split-adj-{i}", "stage": stage, "role": "adjudicator", "coder": "adjudicator",
                "batch": len(adjs) + b, "model": cfg["models"][-1], "works": [i]}
               for b, i in enumerate(sorted(set(run.split_compare().get("differ", {})) - have), 1)]
        run.state["agents"][stage] = existing + new
        return adjs + new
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
    out = {"dossier": run.dossier(imdb_id)}
    enr = run.settings.dossiers / f"{imdb_id}.enrichment.md"
    if enr.exists():
        out["enrichment, to be completed" if stage == "enrich" else "enrichment"] = enr
    if stage in ("conflicts", "judgements", "tags_adj", "revise", "warnings"):
        out["facts"] = run.settled("facts", imdb_id)
    if stage in ("judgements", "revise"):
        out["conflicts"] = run.settled("conflicts", imdb_id)
    if role == "adjudicator" and stage in ("conflicts", "judgements", "split"):
        for c in range(1, STAGES[stage]["coders"] + 1):
            a = run.agent_for(stage, imdb_id, "coder", c)
            out[f"{stage} analyst {c}"] = run.output(a, imdb_id)
    if stage == "tags_adj":
        out["tagger"] = run.output(run.agent_for("tags", imdb_id), imdb_id)
    if stage == "revise":
        out["judgements"] = run.settled("judgements", imdb_id)
    return out


def requires(run, agent, imdb_id) -> dict:
    """Settled files a stage needs that its prompt does not list."""
    out = {}
    if agent["stage"] in ("facts", "conflicts", "judgements", "practitioners", "warnings", "revise") \
            and run.is_series(imdb_id):
        out["split"] = run.settled("split", imdb_id)
    if agent["stage"] == "practitioners":
        out["facts"] = run.settled("facts", imdb_id)
        out["judgements"] = run.settled("judgements", imdb_id)
    if agent["stage"] == "warnings" and agent["role"] == "adjudicator":
        for c in (1, 2):
            a = run.agent_for("warnings", imdb_id, "coder", c)
            out[f"warnings analyst {c}"] = a and run.output(a, imdb_id)
    if agent["stage"] == "practitioners" and agent["role"] == "adjudicator":
        for c in (1, 2):
            a = run.agent_for("practitioners", imdb_id, "coder", c)
            out[f"practitioners analyst {c}"] = a and run.output(a, imdb_id)
    return out


def blockers(run, agent) -> list[str]:
    why = []
    tmpl = TEMPLATE[(agent["stage"], agent["role"])]
    if not (run.settings.prompts / f"{tmpl}.md").exists():
        why.append(f"no prompt template {tmpl}.md")
    for up in run.upstream(agent["stage"]):
        if not run.state["approved"].get(up):
            why.append(f"stage {up} not approved")
    for i in agent["works"]:
        for label, p in {**inputs_for(run, agent, i), **requires(run, agent, i)}.items():
            if p is None:
                why.append(f"{i}: no settled {label}")
            elif label == "dossier":
                if not p.exists() and agent["stage"] != "enrich":
                    why.append(f"{i}: no dossier")
            elif not label.startswith("enrichment"):
                kind = label.split()[0] if label.split()[0] in SUFFIX else (
                    "tags" if label == "tagger" else label)
                if check_file(kind, p, i, run=run):
                    why.append(f"{i}: {label} not ready ({rel(p)})")
    return why


def extra_lines(run, agent, imdb_id) -> list[str]:
    if agent["stage"] == "tags_adj":
        return [f"    - `{f['tag']}`: tagger {f['tagger']}, rule {f['rule']} (basis: {f['basis']})"
                for f in run.flags().get(imdb_id, [])]
    lines = []
    if agent["stage"] == "revise":
        lines += [f"    - {e.splitlines()[0]}" for e in run.derive_errors().get(imdb_id, [])]
    if agent["stage"] in STORYLINE_STAGES and run.is_series(imdb_id):
        lines.append("    - " + SL.format_storylines(SL.parse_split(load_json(run.settled("split", imdb_id)))))
    return lines


def field_lines(run, agent, imdb_id) -> list[str]:
    """The settled fields of a work, for the prompts."""
    if agent["stage"] not in FIELD_STAGES:
        return []
    before_facts = agent["stage"] in ("split", "facts")
    if run.is_series(imdb_id) and not before_facts:
        records = load_json(run.settled("facts", imdb_id))["fields"]
        units = list(dict.fromkeys(r["unit"] for r in records))
        texts = [("" if u == NA else f"{u}: ") + SF.format_fields(r for r in records if r["unit"] == u) for u in units]
        return ["    - fields: " + ("; ".join(texts) or SF.NO_FIELD)]
    path = run.settled("scope", imdb_id)
    if path is None:
        raise ValueError(f"{imdb_id}: no settled scope, so its fields are not known")
    scope = load_json(path)
    lines = ["    - fields: " + SF.format_fields(scope["fields"])]
    if scope["storylines"]:
        lines.append("    - fields of its storylines: " + "; ".join(
            f"{s['label']} ({', '.join(s['episodes'])}): {SF.format_fields(s['fields'])}" for s in scope["storylines"]))
    return lines


def scope_of_work_lines(run, agent, imdb_id) -> list[str]:
    """What of a title is coded, when it is not the whole of it; and where to look for it."""
    stories, leads = run.info(imdb_id)["stories"], run.info(imdb_id)["leads"]
    if agent["stage"] == "enrich":
        lines = []
        if stories != RS.ALL_STORIES:
            lines.append(f"    - find and write only the episodes with a story on this field: {stories}")
        if leads:
            lines.append(f"    - leads, to be checked (there may be other episodes): {'; '.join(leads)}")
        return lines
    if run.is_episode(imdb_id):
        return ["    - a single episode: only what happens in it is coded; what its enrichment says "
                "under \"The series\" is context, not evidence"]
    if stories != RS.ALL_STORIES:
        return ["    - of this series, only the episodes that have a dossier are coded"]
    return []


def mirror_codings(run, imdb_id, stages):
    """Copy a work's settled facts (and judgements) to <run>/codings/<id>/, where the practitioners
    and warnings coders and their checks read them."""
    for stage in stages:
        write_json(run.codings() / imdb_id / f"{stage}.json", load_json(run.settled(stage, imdb_id)))


def works_lines(run, agent) -> list[str]:
    """The {WORKS} block."""
    stage, lines = agent["stage"], []
    for i in agent["works"]:
        if stage == "warnings":
            facts = WC.read_facts(run.codings() / i / "facts.json")
            lines.append(WC.format_works([(i, run.info(i)["title"], facts)], Path(rel(run.codings())),
                                         Path(rel(run.settings.dossiers))))
        else:
            files = "; ".join(f"no dossier yet: write it, `{rel(p)}`" if k == "dossier" and not p.exists()
                              else f"{k} `{rel(p)}`" for k, p in inputs_for(run, agent, i).items() if p is not None)
            lines.append(f"- {i} — {run.info(i)['title']} — {files}")
        if stage == "practitioners":
            people = PR.format_people(PR.find_people(load_json(run.codings() / i / "facts.json"),
                                                     load_json(run.codings() / i / "judgements.json")))
            lines.append("    " + people.replace("\n", "\n    "))
        lines += scope_of_work_lines(run, agent, i) + field_lines(run, agent, i) + extra_lines(run, agent, i)
    return lines


def write_practitioner_disagreements(run, agent) -> Path:
    first = [load_json(run.output(run.agent_for("practitioners", i, "coder", 1), i)) for i in agent["works"]]
    second = [load_json(run.output(run.agent_for("practitioners", i, "coder", 2), i)) for i in agent["works"]]
    rows = PR.list_disagreements(first, second)
    path = run.out_dir(agent) / "disagreements.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["imdb_id", "participant", "unit", "trait", "coder1", "coder2",
                                          "evidence1", "evidence2"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return path


def warnings_pair(run, imdb_id):
    """The two warnings coders' files of a work, each checked against its settled facts."""
    out = []
    for c in (1, 2):
        a = run.agent_for("warnings", imdb_id, "coder", c)
        path = a and run.output(a, imdb_id)
        if not path or not path.exists():
            raise ValueError(f"{imdb_id}: no file of warnings coder {c}")
        data = load_json(path)
        errs = WC.check_coding(data, WC.read_facts(run.settled("facts", imdb_id)))
        if errs:
            raise ValueError(f"{imdb_id}: the file of warnings coder {c} fails the check: " + "; ".join(errs[:3]))
        out.append(data)
    return tuple(out)


def write_warning_cases(run, agent) -> int:
    """The adjudicator's cases.md, and cases.json (which entry each case id names, checked at the
    merge); the number of works with cases."""
    works = [(i, run.info(i)["title"], *warnings_pair(run, i)) for i in agent["works"]]
    cases = [c for i, _, a, b in works for c in WA.find_cases(i, a, b)]
    path = run.out_dir(agent) / "cases.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(WA.format_cases(works) + "\n", encoding="utf-8")
    write_json(run.out_dir(agent) / "cases.json", dict(WA.make_case_keys(cases)))
    return len({c.case_id.rsplit("-", 1)[0] for c in cases})


def render(run, agent) -> str:
    text = (run.settings.prompts / f"{TEMPLATE[(agent['stage'], agent['role'])]}.md").read_text()
    fill = {"AGENT": agent["name"], "WORKS": "\n".join(works_lines(run, agent)), "N": str(len(agent["works"])),
            "OUTDIR": rel(run.out_dir(agent)), "RUN": rel(run.path), "CODINGS": rel(run.codings()),
            "IDS": " ".join(agent["works"]), "SHEETS": rel(run.settings.sheets),
            "DOSSIERS": rel(run.settings.dossiers)}
    if agent["stage"] == "practitioners" and agent["role"] == "adjudicator":
        fill["FIRST"] = rel(run.out_dir(run.agent_for("practitioners", agent["works"][0], "coder", 1)))
        fill["SECOND"] = rel(run.out_dir(run.agent_for("practitioners", agent["works"][0], "coder", 2)))
        fill["DISAGREEMENTS"] = rel(write_practitioner_disagreements(run, agent))
    for k, v in fill.items():
        text = text.replace("{" + k + "}", v)
    return text


# ---------------------------------------------------------------------------------- scope step

def compare_scope(a, b):
    """What the two checkers' files differ in: groups, stance, the relevance of the fields that drive the
    story, and the fields of the episodes both of them put in a storyline. A field that only one of them lists,
    as a mention, is no question, and neither is an episode that only one of them lists."""
    why = []
    if set(a["groups"]) != set(b["groups"]):
        why.append(f"groups: {sorted(a['groups'])} / {sorted(b['groups'])}")
    if a["nature_nurture"] != b["nature_nurture"]:
        why.append(f"nature vs nurture: {a['nature_nurture']} / {b['nature_nurture']}")
    first, second = format_driving(a["fields"]), format_driving(b["fields"])
    if first != second:
        why.append(f"relevance: {first} / {second}")
    elif identified_by_dna(a["fields"]) != identified_by_dna(b["fields"]):
        why.append(f"identification: {identified_by_dna(a['fields'])} / {identified_by_dna(b['fields'])}")
    first, second = fields_by_episode(a["storylines"]), fields_by_episode(b["storylines"])
    why += [f"fields of {e}: {', '.join(first[e]) or 'none'} / {', '.join(second[e]) or 'none'}"
            for e in sorted(first.keys() & second.keys()) if first[e] != second[e]]
    return why


def fields_by_episode(storylines):
    """The fields that drive the storylines each episode belongs to."""
    fields = {}
    for s in storylines:
        for e in s["episodes"]:
            fields.setdefault(e, set()).update(driving_fields(s["fields"]))
    return {e: SF.sort_fields(names) for e, names in fields.items()}


def merge_fields(first, second):
    """The fields of two checkers who agree on those that drive: the first's, and the second's others."""
    records = {r["field"]: r for r in [*second, *first]}
    return [records[f] for f in SF.sort_fields(records)]


def cmd_scope_compare(run):
    questions, agreed, doubts, missing = {}, [], [], []
    for i in run.ids():
        a1, a2 = run.agent_for("scope", i, "coder", 1), run.agent_for("scope", i, "coder", 2)
        if not a1 or not a2 or check_file("scope", run.output(a1, i), i) or check_file("scope", run.output(a2, i), i):
            missing.append(i)
            continue
        A, B = load_json(run.output(a1, i)), load_json(run.output(a2, i))
        why = compare_scope(A, B)
        if why:
            questions[i] = {"why": why, "A": A, "B": B}
        else:
            agreed.append(i)
            if A["doubts"] or B["doubts"]:
                doubts.append((i, A["doubts"] + B["doubts"]))
    write_json(run.path / "scope/compare.json", {"agreed": agreed, "questions": sorted(questions),
                                                  "missing": missing})
    md = [f"# Scope check: questions for the curator ({len(questions)} works)", "",
          f"{len(agreed)} works agreed; {len(missing)} not ready.", ""]
    for i, q in questions.items():
        A, B = q["A"], q["B"]
        md += [f"## {run.info(i)['title']} ({i})", "", "Differences: " + "; ".join(q["why"]), ""]
        for tag, d in (("Checker A", A), ("Checker B", B)):
            md += [f"**{tag}:** fields: {SF.format_fields(d['fields'])}; groups {d['groups']}, stance {d['nature_nurture']}. {d['reason']}"]
            md += [f"- {x}" for x in d["evidence"][:4]]
            md += [f"- doubt: {x['question']} ({x['scenes']}); chose {x['chose']}" for x in d["doubts"]]
            md += [f"- storyline {s_['label']}: {SF.format_fields(s_['fields'])} "
                   f"({s_['content']})" for s_ in d["storylines"]]
            md.append("")
    if doubts:
        md += ["## Agreed, with doubts the checkers raised", ""]
        for i, ds in doubts:
            md += [f"- {run.info(i)['title']} ({i}): " + " | ".join(f"{x['question']} → {x['chose']}" for x in ds)]
    (run.path / "scope/questions.md").write_text("\n".join(md) + "\n")
    print(f"{len(agreed)} agreed, {len(questions)} questions, {len(missing)} not ready; see {rel(run.path / 'scope/questions.md')}")


def track_of(groups, fields):
    groups, driving = set(groups), driving_fields(fields)
    if not groups:
        return "full" if driving else "out"
    if groups <= {"nature_nurture", "forensics"} and driving == (SF.Field.GENETIC,) \
            and identified_by_dna(fields) == "no":
        return "tags_only"
    return "full"


def check_ruling(imdb_id, ruling):
    """A ruling says everything that is settled; it may set the identification against the sheet's rule."""
    missing = [k for k in ("groups", "nature_nurture", "fields", "storylines", "decided_by", "note")
               if k not in ruling]
    errs = [f"no {k}" for k in missing] or check_fields_list(ruling["fields"], "fields")
    if not errs:
        errs = check_settled_part(ruling)
        if ruling["decided_by"] not in DECIDERS:
            errs.append(f"decided_by {ruling['decided_by']!r} is not curator or session")
    if errs:
        raise ValueError(f"{imdb_id}: ruling: " + "; ".join(errs))


def cmd_scope_settle(run, rulings_path=None, dry_run=False):
    """Settle the scopes in `<run>/scope/settled/` and set each work's track. No entry is touched."""
    cmp = load_json(run.path / "scope/compare.json")
    rulings = load_json(rulings_path) if rulings_path else {}
    for i, r in rulings.items():
        if i not in run.ids():
            raise ValueError(f"{i}: a ruling for a work that is not in the run")
        check_ruling(i, r)
    unresolved = [i for i in cmp["questions"] + cmp["missing"] if i not in rulings]
    if unresolved:
        print(f"unresolved ({len(unresolved)}): {' '.join(unresolved)}")
    for i in run.ids():
        if i in rulings:
            d, source, note, fields = rulings[i], rulings[i]["decided_by"], rulings[i]["note"], rulings[i]["fields"]
        elif i in cmp["agreed"]:
            d, second = (load_json(run.output(run.agent_for("scope", i, "coder", k), i)) for k in (1, 2))
            source, note, fields = "agreed", "", merge_fields(d["fields"], second["fields"])
        else:
            continue
        track, relevance = track_of(d["groups"], fields), genetic_relevance(fields, d["groups"])
        if dry_run:
            print(f"{i} ({source}): {SF.format_fields(fields)}; groups {sorted(d['groups'])} → track {track}")
            continue
        write_json(run.path / "scope/settled" / f"{i}.scope.json", {
            "imdb_id": i, "fields": fields, "groups": sorted(d["groups"]), "relevance": relevance,
            "nature_nurture": d["nature_nurture"], "storylines": d["storylines"], "source": source, "note": note,
            "checkers": [rel(run.output(run.agent_for("scope", i, "coder", k), i)) for k in (1, 2)]})
        run.state["track"][i] = track
    if dry_run:
        return
    if not unresolved:
        run.state["approved"]["scope"] = f"settled {date.today()}"
    run.save()
    tracks = [run.state["track"].get(i, "unresolved") for i in run.ids()]
    print({t: tracks.count(t) for t in sorted(set(tracks))})


# --------------------------------------------------------------------------------- tags step

def cmd_tag_flags(run):
    import derive_tags as DT
    tl = load_json(run.settings.sheets / "B/tag_list.json")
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


# ------------------------------------------------------------------------------- split, warnings

def cmd_split_compare(run):
    """Compare the two splitters of every series: agreed (the first splitter's split is settled) or
    differ (an adjudicator settles it)."""
    agreed, differ, missing = [], {}, []
    for i in run.on_track("split"):
        a1, a2 = run.agent_for("split", i, "coder", 1), run.agent_for("split", i, "coder", 2)
        if not a1 or not a2 or check_file("split", run.output(a1, i), i, run=run) \
                or check_file("split", run.output(a2, i), i, run=run):
            missing.append(i)
            continue
        why = SL.compare_splits(SL.parse_split(load_json(run.output(a1, i))), SL.parse_split(load_json(run.output(a2, i))))
        if why:
            differ[i] = list(why)
        else:
            agreed.append(i)
    write_json(run.path / "split/compare.json", {"agreed": agreed, "differ": differ, "missing": missing})
    for i, why in differ.items():
        print(f"{i} {run.info(i)['title']}: " + "; ".join(why))
    if missing:
        print("not ready: " + " ".join(missing))
    print(f"{len(agreed)} agreed, {len(differ)} differ, {len(missing)} not ready"
          + ("; render --stage split --role adjudicator" if differ else ""))


def merge_warnings(run, imdb_id):
    """A work's settled warnings (JSON), from its two coders and its adjudicator's decisions."""
    first, second = warnings_pair(run, imdb_id)
    cases = WA.find_cases(imdb_id, first, second)
    if not cases:
        return WA.make_settled_json(WA.merge_work(imdb_id, first, second, {}, "warnings agreed"))
    adj = run.agent_for("warnings", imdb_id, "adjudicator")
    dp = adj and run.out_dir(adj) / "decisions.json"
    if not dp or not dp.exists():
        raise ValueError(f"{imdb_id}: {len(cases)} cases and no decisions.json")
    decisions = WA.parse_decisions(load_json(dp), rel(dp))
    batch = [c for i in adj["works"] for c in WA.find_cases(i, *warnings_pair(run, i))]
    WA.check_decision_ids(decisions, {c.case_id for c in batch})
    kp = run.out_dir(adj) / "cases.json"
    if not kp.exists() or {k: v for k, v in load_json(kp).items() if k.rsplit("-", 1)[0] == imdb_id} \
            != dict(WA.make_case_keys(cases)):
        raise ValueError(f"{imdb_id}: the cases changed since cases.md was written; render the adjudicator again")
    return WA.make_settled_json(WA.merge_work(imdb_id, first, second, decisions, adj["name"]))


def settle_warnings(run, imdb_id):
    """(the merged warnings or None, the errors): one place for `check` and `warnings-merge`."""
    try:
        settled = merge_warnings(run, imdb_id)
    except (ValueError, TypeError) as exc:  # malformed files or decisions: the work's error, shown to the caller
        return None, [str(exc)]
    errs = list(WC.check_coding(settled, WC.read_facts(run.settled("facts", imdb_id))))
    return (None, [f"{imdb_id}: the merged file fails the check: " + "; ".join(errs[:3])]) if errs else (settled, [])


def cmd_warnings_merge(run):
    n, bad = 0, 0
    for i in run.on_track("warnings"):
        path = run.path / "warnings/settled" / f"{i}.warnings.json"
        path.unlink(missing_ok=True)  # never leave an earlier merge in place
        settled, errs = settle_warnings(run, i)
        if errs:
            bad += 1
            print("; ".join(errs))
            continue
        write_json(path, settled)
        n += 1
    print(f"{n} works settled in {rel(run.path / 'warnings/settled')}; {bad} with errors")
    return 1 if bad else 0


# ------------------------------------------------------------------------------------- settle

def rules_version(run):
    """The last commit of the sheets, prompts and code, marked when they have changes since; `uncommitted`
    when no commit has them."""
    paths = [rel(run.settings.sheets), rel(run.settings.prompts), rel(HERE)]

    def ask_git(*args):
        return subprocess.run(["git", "-C", str(ROOT), *args, "--", *paths],
                              capture_output=True, text=True, check=True).stdout.strip()

    version = ask_git("log", "-1", "--format=%h %cs")
    if not version:
        return "uncommitted"
    return version + (" with uncommitted changes" if ask_git("status", "--porcelain") else "")


def cmd_settle(run, allow_errors=False):
    errors = run.derive_errors()
    if errors and not allow_errors:
        sys.exit(f"derivation errors in {len(errors)} works; fix them (revise) or pass --allow-errors")
    version, n, skipped = rules_version(run), 0, 0
    for i in run.ids():
        track = run.state["track"].get(i)
        if track in (None, "out"):
            continue
        files = {"scope": run.settled("scope", i), "tags": run.settled("tags", i)}
        if track == "tags_only":  # nature versus nurture only: no portrayal, but its AC-H1 answer (curator, 2026-12-22)
            files.update({s: run.settled(s, i) for s in ("facts", "conflicts")})
        if track == "full":
            files.update({s: run.settled(s, i) for s in ("facts", "conflicts", "judgements", "derived",
                                                        "practitioners", "warnings")})
            if run.is_series(i):
                files["storylines"] = run.settled("split", i)
        gaps = [s for s, p in files.items() if p is None]
        if gaps:
            print(f"{i}: not settled ({', '.join(gaps)}); skipped")
            skipped += 1
            continue
        if track == "full":  # the practitioners must match the final judgements (a reviser may change them)
            errs = PR.check_coding(load_json(files["practitioners"]), i, people_of(run, i))
            if errs:
                print(f"{i}: practitioners do not match the settled judgements ({errs[0]}); skipped")
                skipped += 1
                continue
        d = run.settings.codings / i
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
    print(f"{n} works settled into {rel(run.settings.codings)}; {skipped} skipped")


# --------------------------------------------------------------------------------------- main

def cmd_status(run):
    print(f"approved: {json.dumps(run.state['approved'])}")
    tracks = [run.state["track"].get(i, "unresolved") for i in run.ids()]
    print("tracks: " + json.dumps({t: tracks.count(t) for t in sorted(set(tracks))}))
    for stage in STAGES:
        ags = run.agents(stage)
        if not ags:
            continue
        files = [(a, i) for a in ags for i in a["works"] if not (stage == "warnings" and a["role"] == "adjudicator")]
        ok = sum(not check_file(stage if stage != "tags_adj" else "tags", run.output(a, i), i, run=run) for a, i in files)
        print(f"  {stage:11s} {len(ags):3d} agents, {ok}/{len(files)} files valid")
    if run.flags():
        print(f"  flagged tags in {len(run.flags())} works")
    if (run.path / "derived/report.json").exists():
        print(f"  derivation errors in {len(run.derive_errors())} works")


def cmd_init(path, works_file, first_stage):
    path = Path(path).resolve()
    if (path / "works.json").exists():
        sys.exit(f"{path}/works.json exists")
    works = RS.parse_works(load_json(works_file))
    write_json(path / "works.json", {"settings": RS.make_settings(path, first_stage), "works": works})
    (path / "launch.md").write_text(f"# Launch log: {path.name}\n\n| agent | model | date | result |\n|---|---|---|---|\n")
    print(f"{len(works)} works in {rel(path)}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["init", "render", "check", "approve", "scope-compare", "scope-settle",
                                        "split-compare", "warnings-merge", "tag-flags", "derive",
                                        "check-derivation", "settle", "status"])
    ap.add_argument("--run", required=True)
    ap.add_argument("--works-file", help="init: JSON list of the works")
    ap.add_argument("--first-stage", choices=RS.FIRST_STAGES, help="init: enrich when works have no dossier")
    ap.add_argument("--stage", choices=list(STAGES))
    ap.add_argument("--role", choices=["coder", "adjudicator"])
    ap.add_argument("--agent", help="check: only this agent's files")
    ap.add_argument("--note", default="")
    ap.add_argument("--rulings")
    ap.add_argument("--files")
    ap.add_argument("--fill", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--allow-errors", action="store_true")
    a = ap.parse_args(argv)
    if a.command == "init":
        if not a.works_file or not a.first_stage:
            ap.error("init needs --works-file and --first-stage")
        return cmd_init(a.run, a.works_file, a.first_stage)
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
            if ag["stage"] in ("practitioners", "warnings"):
                for i in ag["works"]:
                    mirror_codings(run, i, ("facts", "judgements") if ag["stage"] == "practitioners" else ("facts",))
            if ag["stage"] == "warnings" and ag["role"] == "adjudicator" and not write_warning_cases(run, ag):
                print(f"{ag['name']}: no cases (the coders agree); warnings-merge settles its works")
                continue
            (run.out_dir(ag) / "scratch").mkdir(parents=True, exist_ok=True)
            (outdir / f"{ag['name']}.md").write_text(render(run, ag))
            print(f"{ag['name']} ({ag['model']}): {rel(outdir / (ag['name'] + '.md'))}")
    elif a.command == "check":
        bad = 0
        for ag in run.agents(a.stage):
            if a.agent and ag["name"] != a.agent:
                continue
            for i in ag["works"]:
                if a.stage == "warnings" and ag["role"] == "adjudicator":
                    errs = settle_warnings(run, i)[1]
                else:
                    errs = check_file(a.stage if a.stage != "tags_adj" else "tags", run.output(ag, i), i, a.fill,
                                      run=run)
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
    elif a.command == "split-compare":
        cmd_split_compare(run)
    elif a.command == "warnings-merge":
        return cmd_warnings_merge(run)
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
