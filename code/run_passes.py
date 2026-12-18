"""Driver of the codification passes for a trial or a run: plan, render prompts, check, gate.

Agents are launched by the Claude session, not by this script: it plans the batches, writes each
agent's prompt once its inputs are ready and the stage before it is approved, checks what the
agents wrote, and reports where every work stands. The session launches each rendered prompt as a
background agent with the model the plan names, and logs it in `<trial>/launch.md`.

    uv run code/run_passes.py plan    --trial runs/archive/codification_trial100
    uv run code/run_passes.py status  --trial runs/archive/codification_trial100
    uv run code/run_passes.py render  --trial … --stage facts --phase 1     # → <trial>/rendered/…
    uv run code/run_passes.py check   --trial … --stage facts --phase 1 [--fill]
    uv run code/run_passes.py approve --trial … --stage facts --phase 1 --note "curator, 2026-12-17"
    uv run code/run_passes.py choose  --trial … --sheet A                   # after phase 1

Phases (tmp/context.md, "The 100-work trial"): phase 1 codes the double-coded works with both
sheets, A and B, in every pass that has two (two coders per sheet), to choose between them;
phase 2 codes the other works with the chosen sheet, one coder per pass (conflicts always two
analysts and an adjudicator; judgements too from phase 2, curator 2026-12-18), except the held-out works, the final test, coded twice in every
pass in batches of their own.

Stages, in order, each with a gate (`approve`) before the stages that read it:
    enrich → facts → conflicts → judgements;  enrich → tags;  then the derivations (a script).
A stage's prompt template is `<trial>/prompts/<stage>.md` (`<stage>_adjudicator.md` for an
adjudicator); a stage whose template does not exist yet cannot be rendered.

Revision (`revise`): after a sheet change, one reviser per adjudicator of the chosen sheet (conflicts
or judgements) brings the settled codings into line with the new rules
(`prompts/<stage>_reviser.md`; output in the adjudicator's folder name with `-rev` for `-adj`). For
conflicts, `approve-revision` then makes the judgements read the revised codings instead of the
adjudicated ones; for judgements it records the revised codings as the settled ones
(`revised_judgements` in the state).

Folders: enrichment goes next to the dossier, `works/dossiers/<id>.enrichment.md` (and episode
dossiers in `works/dossiers/episodes/`, docs/agent_docs/enrich_dossiers.md); otherwise
`<trial>/<stage>/<agent>/` for each agent's output (`<stage>/<track>/<agent>/` for the
passes with sheets A and B), `<trial>/rendered/<stage>/<agent>.md` for the prompts, and
`<trial>/state.json` for gates and the chosen sheet.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))

import validate_coding as vc  # noqa: E402

DOSSIERS = ROOT / "works/dossiers"  # enrichment is written next to the dossier
STAGES = ("enrich", "facts", "conflicts", "judgements", "tags")
UPSTREAM = {"enrich": [], "facts": ["enrich"], "conflicts": ["facts"], "judgements": ["conflicts"],
            "tags": ["enrich"]}
TRACKED = {"conflicts", "judgements", "tags"}  # passes with sheets A and B
SUFFIX = {"enrich": "enrichment.md", "facts": "facts.json", "conflicts": "conflicts.json",
          "judgements": "judgements.json", "tags": "tags.json"}
DEFAULTS = {
    # batch size (works per agent) and models: coder 1, coder 2 (phase 1); the adjudicator
    "batch": {"enrich": 5, "facts": 5, "conflicts": 5, "judgements": 5, "tags": 10},
    "models": {"enrich": ["sonnet"], "enrich_series": "opus", "facts": ["opus", "sonnet"], "conflicts": ["opus", "opus"],
               "conflicts_adjudicator": "opus", "judgements": ["opus", "opus"],
               "judgements_p1": ["opus", "sonnet"], "judgements_adjudicator": "opus",
               "tags": ["sonnet", "haiku"]},
}


def rel(p: Path) -> str:
    """A path as the agents see it: relative to the project root when inside it."""
    try:
        return str(Path(p).resolve().relative_to(ROOT))
    except ValueError:
        return str(p)


# ------------------------------------------------------------------------------------- plan

def batches(ids: list[str], n: int) -> list[list[str]]:
    return [ids[k:k + n] for k in range(0, len(ids), n)]


def make_plan(trial: Path, batch=None, models=None) -> dict:
    works = json.loads((trial / "works.json").read_text())["works"]
    # spread types and decades over batches: the draw's order is by year
    phase_ids = {1: [w["imdb_id"] for w in works if w["double_coded"]],
                 2: [w["imdb_id"] for w in works if not w["double_coded"]]}
    held = [w["imdb_id"] for w in works if w.get("held_out")]
    series = {w["imdb_id"] for w in works if w.get("type") == "series"}
    batch = {**DEFAULTS["batch"], **(batch or {})}
    models = {**DEFAULTS["models"], **(models or {})}
    agents = []
    for phase, ids in phase_ids.items():
        for stage in STAGES:
            n_coders = 2 if (phase == 1 and stage in ("facts", "conflicts", "judgements", "tags")) else 1
            if stage == "enrich":
                n_coders = 1
            tracks = ["A", "B"] if (stage in TRACKED and phase == 1) else (["chosen"] if stage in TRACKED else [None])
            if phase == 1 and stage in ("conflicts", "judgements"):
                # phase 1 redone on the chosen sheet as it stands, by the phase-2 team (curator 2026-12-18)
                tracks = tracks + ["chosen"]
            # a series, with its episode dossiers, gets an agent of its own in every stage; in
            # phase 2 the held-out works go in batches of their own and are coded twice (not enriched)
            twice = (lambda i: 2) if (phase == 2 and stage != "enrich") else (lambda i: 1)
            films = [i for i in ids if i not in series]
            if phase == 2 and stage != "enrich":
                chunks = [(c, 1) for c in batches([i for i in films if i not in held], batch[stage])] + \
                         [(c, 2) for c in batches([i for i in films if i in held], batch[stage])]
            else:
                chunks = [(c, 1) for c in batches(films, batch[stage])]
            chunks += [([i], twice(i) if i in held else 1) for i in ids if i in series]
            for b, (chunk, times) in enumerate(chunks, 1):
                for track in tracks:
                    adjudicated = stage == "conflicts" or (stage == "judgements" and (phase == 2 or track == "chosen"))
                    k = 2 if adjudicated else n_coders  # always two analysts (judgements: curator 2026-12-18)
                    for c in range(1, max(k, times if stage != "enrich" else 1) + 1):
                        name = f"{stage[:4]}-p{phase}-b{b:02d}" + (f"-{track}" if track else "") + f"-c{c}"
                        model = (models[stage] if track == "chosen" else models.get(f"{stage}_p{phase}", models[stage]))[c - 1]
                        if stage == "enrich" and chunk[0] in series:
                            model = models["enrich_series"]
                        agents.append({"name": name, "stage": stage, "phase": phase, "batch": b,
                                       "track": track, "coder": c, "model": model, "works": chunk})
                    if adjudicated:
                        name = f"{stage[:4]}-p{phase}-b{b:02d}" + (f"-{track}" if track else "") + "-adj"
                        agents.append({"name": name, "stage": stage, "phase": phase, "batch": b,
                                       "track": track, "coder": "adjudicator",
                                       "model": models[f"{stage}_adjudicator"], "works": chunk})
    plan = {"trial": rel(trial), "batch": batch, "models": models,
            "phases": {str(k): v for k, v in phase_ids.items()}, "agents": agents}
    return plan


def load(trial: Path):
    plan = json.loads((trial / "plan.json").read_text())
    sp = trial / "state.json"
    state = json.loads(sp.read_text()) if sp.exists() else {"approved": {}, "chosen_sheet": "undecided"}
    return plan, state


def save_state(trial: Path, state: dict):
    (trial / "state.json").write_text(json.dumps(state, indent=1, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------------------------- folders

def track_name(agent, state):
    t = agent["track"]
    return state["chosen_sheet"] if t == "chosen" else t


def out_dir(trial: Path, agent: dict, state: dict) -> Path:
    t = track_name(agent, state)
    d = trial / agent["stage"]
    if t:
        d = d / t
    return d / agent["name"]


def output(trial, agent, state, imdb_id) -> Path:
    if agent["stage"] == "enrich":  # next to the dossier (curator, 2026-12-16)
        return DOSSIERS / f"{imdb_id}.enrichment.md"
    suffix = SUFFIX[agent["stage"]]
    return out_dir(trial, agent, state) / f"{imdb_id}.{suffix}"


def primary(plan, stage, phase, imdb_id, track=None, adjudicator=False):
    """The agent whose output the next stage reads for a work: coder 1 (facts, phase-1
    judgements), the adjudicator (conflicts, phase-2 judgements)."""
    for a in plan["agents"]:
        if a["stage"] == stage and a["phase"] == phase and imdb_id in a["works"] and \
                (track is None or a["track"] == track) and \
                (a["coder"] == "adjudicator" if adjudicator else a["coder"] == 1):
            return a
    return None


# -------------------------------------------------------------------------------- checking

def check_file(stage: str, path: Path, fill=False) -> list[str]:
    """Errors in one output file (empty: ready for the next stage)."""
    if not path.exists():
        return ["missing"]
    if stage == "enrich":
        return [] if path.read_text().strip() else ["empty"]
    if stage == "facts":
        return vc.process(path, fill).errors
    # other passes: parse and no null, until validate_coding.py covers them
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"]
    return [f"null at {p}" for p in vc.find_nulls(data)]


def inputs_for(trial, plan, state, agent, imdb_id) -> dict:
    """The files an agent reads for a work, besides the sheet: {label: path}."""
    phase, track = agent["phase"], agent["track"]
    out = {"dossier": ROOT / "works/dossiers" / f"{imdb_id}.md"}
    enr = primary(plan, "enrich", phase, imdb_id)
    if enr and agent["stage"] != "enrich":
        out["enrichment"] = output(trial, enr, state, imdb_id)
    if agent["stage"] in ("conflicts", "judgements"):
        f = primary(plan, "facts", phase, imdb_id)
        out["facts"] = output(trial, f, state, imdb_id)
    if agent["coder"] == "adjudicator" or (agent["coder"] == "reviser" and agent["stage"] == "conflicts"):
        for a in plan["agents"]:
            if a["stage"] == agent["stage"] and a["phase"] == phase and a["track"] == track and \
                    imdb_id in a["works"] and a["coder"] != "adjudicator":
                out[f"{agent['stage']} analyst {a['coder']}"] = output(trial, a, state, imdb_id)
    if agent["coder"] == "reviser" or agent["stage"] == "judgements":
        c = primary(plan, "conflicts", phase, imdb_id, track, adjudicator=True)
        if agent["coder"] == "reviser" and agent["stage"] == "conflicts":
            out["conflicts adjudicated"] = output(trial, c, state, imdb_id)
        elif state.get("revised", {}).get(str(phase)):
            out["conflicts"] = output(trial, reviser(c), state, imdb_id)
        else:
            out["conflicts"] = output(trial, c, state, imdb_id)
    if agent["coder"] == "reviser" and agent["stage"] == "judgements":
        j = primary(plan, "judgements", phase, imdb_id, track, adjudicator=True)
        out["judgements adjudicated"] = output(trial, j, state, imdb_id)
    return out


def reviser(adj: dict) -> dict:
    """The reviser of an adjudicator (same stage, works and track)."""
    return dict(adj, name=adj["name"].removesuffix("-adj") + "-rev", coder="reviser")


def template(agent: dict) -> str:
    """The prompt template's name: the stage, or `<stage>_adjudicator`, or the reviser's."""
    if agent["coder"] == "reviser":
        return f"{agent['stage']}_reviser"
    return f"{agent['stage']}_adjudicator" if agent["coder"] == "adjudicator" else agent["stage"]


def blockers(trial, plan, state, agent) -> list[str]:
    """Why an agent cannot be rendered yet (empty: it can)."""
    why = []
    phase = str(agent["phase"])
    stage = agent["stage"]
    tmpl = template(agent)
    if not (trial / "prompts" / f"{tmpl}.md").exists():
        why.append(f"no prompt template prompts/{tmpl}.md")
    if agent["track"] == "chosen" and state["chosen_sheet"] == "undecided":
        why.append("sheet A or B not chosen yet (choose)")
    for up in ([] if agent["coder"] == "reviser" else UPSTREAM[stage]):
        if not state["approved"].get(phase, {}).get(up):
            why.append(f"stage {up} of phase {phase} not approved")
    for i in agent["works"]:
        for label, p in inputs_for(trial, plan, state, agent, i).items():
            if label == "dossier":
                if not p.exists():
                    why.append(f"{i}: no dossier")
            elif check_file(label.split()[0] if label != "enrichment" else "enrich", p):
                why.append(f"{i}: {label} not ready ({rel(p)})")
    return why


# ---------------------------------------------------------------------------------- render

def render(trial, plan, state, agent) -> str:
    tmpl = template(agent)
    text = (trial / "prompts" / f"{tmpl}.md").read_text()
    titles = {w["imdb_id"]: w["title"] for w in json.loads((trial / "works.json").read_text())["works"]}
    lines = []
    for i in agent["works"]:
        ins = inputs_for(trial, plan, state, agent, i)
        files = "; ".join(f"{k} `{rel(p)}`" for k, p in ins.items() if p.exists() or k != "enrichment")
        lines.append(f"- {i} — {titles.get(i, i)} — {files}")
    sheet = track_name(agent, state) or ""
    fill = {"AGENT": agent["name"], "WORKS": "\n".join(lines), "N": str(len(agent["works"])),
            "OUTDIR": rel(out_dir(trial, agent, state)), "SHEET": sheet,
            "SHEETDIR": f"docs/agent_docs/sheets/{sheet}" if sheet else "docs/agent_docs/sheets"}
    for k, v in fill.items():
        text = text.replace("{" + k + "}", v)
    return text


# ------------------------------------------------------------------------------------- main

def select(plan, stage, phase):
    return [a for a in plan["agents"] if a["stage"] == stage and a["phase"] == phase]


def cmd_status(trial, plan, state):
    print(f"chosen sheet: {state['chosen_sheet']}; approved: {json.dumps(state['approved'])}")
    for phase in (1, 2):
        print(f"\nphase {phase} ({len(plan['phases'][str(phase)])} works)")
        for stage in STAGES:
            ags = select(plan, stage, phase)
            done = ok = total = 0
            ready = 0
            for a in ags:
                errs = [check_file(stage, output(trial, a, state, i)) for i in a["works"]]
                total += len(errs)
                done += sum(e != ["missing"] for e in errs)
                ok += sum(not e for e in errs)
                ready += not blockers(trial, plan, state, a) and any(e for e in errs)
            gate = "approved" if state["approved"].get(str(phase), {}).get(stage) else "open"
            print(f"  {stage:11s} {len(ags):3d} agents  files {done}/{total} written, {ok} valid;"
                  f"  {ready} agents ready to launch;  gate {gate}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["plan", "status", "render", "check", "approve", "choose",
                                        "revise", "check-revision", "approve-revision"])
    ap.add_argument("--trial", required=True)
    ap.add_argument("--stage", choices=STAGES)
    ap.add_argument("--phase", type=int, choices=[1, 2])
    ap.add_argument("--fill", action="store_true")
    ap.add_argument("--sheet", choices=["A", "B"])
    ap.add_argument("--note", default="")
    ap.add_argument("--force", action="store_true", help="plan: overwrite an existing plan")
    args = ap.parse_args(argv)
    trial = (ROOT / args.trial).resolve() if not Path(args.trial).is_absolute() else Path(args.trial)

    if args.command == "plan":
        if (trial / "plan.json").exists() and not args.force:
            print("plan.json exists (use --force to redo it; outputs are keyed by agent name)")
            return 1
        plan = make_plan(trial)
        (trial / "plan.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
        from collections import Counter
        c = Counter((a["phase"], a["stage"]) for a in plan["agents"])
        for k in sorted(c):
            print(f"phase {k[0]} {k[1]:11s} {c[k]} agents")
        return 0

    plan, state = load(trial)
    if args.command == "status":
        cmd_status(trial, plan, state)
        return 0
    if args.command == "choose":
        state["chosen_sheet"] = args.sheet
        save_state(trial, state)
        print(f"phase 2 uses sheet {args.sheet}")
        return 0
    if not (args.stage and args.phase):
        ap.error("--stage and --phase are needed")
    ags = select(plan, args.stage, args.phase)
    if args.command in ("revise", "check-revision", "approve-revision"):
        if args.stage not in ("conflicts", "judgements"):
            ap.error("revision is for the conflicts and judgements stages")
        # only the chosen sheet's settled codings are revised (phase 1 also has track A)
        ags = [reviser(a) for a in ags if a["coder"] == "adjudicator"
               and track_name(a, state) in (None, state["chosen_sheet"])]
        args.command = {"revise": "render", "check-revision": "check"}.get(args.command, args.command)
        if args.command == "approve-revision":
            # works recoded outside the driver (state "replaced_works": id -> folder) are skipped
            replaced = state.get("replaced_works", {})
            bad = [(a["name"], i) for a in ags for i in a["works"]
                   if i not in replaced and check_file(args.stage, output(trial, a, state, i))]
            if bad:
                print(f"cannot approve: {len(bad)} files missing or not valid, e.g. {bad[:3]}")
                return 1
            key = "revised" if args.stage == "conflicts" else "revised_judgements"
            state.setdefault(key, {})[str(args.phase)] = args.note or "approved"
            save_state(trial, state)
            print(f"phase {args.phase}: the revised {args.stage} are the settled ones"
                  + (" (the judgements read them)" if args.stage == "conflicts" else ""))
            return 0

    if args.command == "render":
        dest = trial / "rendered" / args.stage
        dest.mkdir(parents=True, exist_ok=True)
        n = 0
        for a in ags:
            why = blockers(trial, plan, state, a)
            if why:
                print(f"{a['name']}: blocked: {'; '.join(dict.fromkeys(why))}")
                continue
            if all(not check_file(a["stage"], output(trial, a, state, i)) for i in a["works"]):
                print(f"{a['name']}: done already")
                continue
            out_dir(trial, a, state).mkdir(parents=True, exist_ok=True)
            (out_dir(trial, a, state) / "scratch").mkdir(exist_ok=True)
            p = dest / f"{a['name']}.md"
            p.write_text(render(trial, plan, state, a))
            n += 1
            print(f"{a['name']}: model {a['model']}: {rel(p)}")
        print(f"{n} prompts rendered")
        return 0

    if args.command == "check":
        bad = 0
        for a in ags:
            for i in a["works"]:
                errs = check_file(a["stage"], output(trial, a, state, i), args.fill)
                if errs:
                    bad += 1
                    print(f"{a['name']} {i}: {len(errs)} errors: {'; '.join(errs[:3])}{' …' if len(errs) > 3 else ''}")
        print(f"{sum(len(a['works']) for a in ags)} files, {bad} not valid")
        return 1 if bad else 0

    if args.command == "approve":
        bad = [(a["name"], i) for a in ags for i in a["works"]
               if check_file(a["stage"], output(trial, a, state, i))]
        if bad:
            print(f"cannot approve: {len(bad)} files missing or not valid, e.g. {bad[:3]}")
            return 1
        state["approved"].setdefault(str(args.phase), {})[args.stage] = args.note or "approved"
        save_state(trial, state)
        print(f"stage {args.stage} of phase {args.phase} approved")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
