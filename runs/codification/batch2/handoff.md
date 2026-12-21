# Batch 2: handoff to the coding session (2026-12-21)

For the session that runs the coding of batch 2 (step 5 of `runs/codification/plan_before_batch2.md`).
The curator gives the go. This note holds no pilot results on purpose: the batch is a replication and
is coded blind to them. Coders must not read this file.

## Read first

1. `CLAUDE.md` and `docs/HANDOFF.md`: project rules (uv, `update_entry.py`, `webget.py`, agents never
   commit, each agent its own scratch folder, the curator decides methodology).
2. `runs/codification/plan_before_batch2.md`: the plan; steps 1 to 4 are done.
3. `docs/codification_pipeline.md`: the steps (0 scope check, 1 enrichment, 2 facts, 3 conflicts,
   4 judgements, 5 tags, 5b practitioners, 5c warnings, 6 derivation, 7 curator spot-check), who does
   each, the checks between them, blindness, and "Rule changes during a run".
4. `runs/codification/pending_problems.md`: open items (below).
5. `.claude/skills/coding/SKILL.md` before writing or changing any code; give it to every agent that
   writes code. Review code with the `reviewing-code` skill.

## The works

- `runs/codification/batch2/works.md` (readable) and `works.json` (`works`: imdb_id, title, year, type,
  groups, `double_coded`, `inclusion_probability`). 100 works, approved by the curator 2026-12-21.
- Drawn by `draw_works.py`, seed 20261221, from the entries committed at 901dcf78. Same design as the
  trial: eugenics and nature-nurture works drawn 3 times as often, early decades over-sampled, one work
  per series. No work before 1960 was left, so those places went to 1960-1989.
- Mix: 63 films, 24 episodes, 13 series; 29 with eugenics or nature-nurture; 5 thin dossiers.
- **20 works are double-coded** (`double_coded`): a second, independent facts coder and a second tagger
  (the curator, 2026-12-21); only the first coder's facts feed the later passes. Conflicts, judgements,
  practitioners and warnings already have two coders on every work. There are no held-out works this time.
- `inclusion_probability` is for weighting the later analyses (1/p); the coding does not use it.
- Only committed entries were used. Another session has added about 237 uncommitted entries and
  dossiers: leave them alone, and do not code them.

## How the trial was run (to copy)

- Driver: `code/codify.py`, the production driver (never yet run on real works; it lacks the
  practitioners and warnings stages and the double-coding). `code/run_passes.py` is the trial's
  driver, kept as history. The trial's folder, `runs/archive/codification_trial100/`,
  shows the layout: `plan.json`, `state.json`, `prompts/`, `rendered/`, one folder per stage and agent,
  and `launch.md`, the log of every agent launched (model, date, result). Make a new run folder for
  batch 2 (for example `runs/codification/batch2/`) and keep the same layout.
- Prompt templates: `docs/agent_docs/prompts/` (scope, enrich, facts, conflicts, judgements, tags,
  practitioners, warnings, their adjudicators, reviser). Sheets: `docs/agent_docs/sheets/` (sheet B is
  the chosen one; frozen for the run).
- Batches of 5 works per agent (10 for tags); a series is a batch of its own, in every stage.
- Models as in the pipeline table: Opus for scope, facts, conflicts, judgements, practitioners,
  warnings and adjudicators; Sonnet for enrichment of single works and for the tagger.
- Settled codings go to `works/codings/` with `settle`; then `uv run code/codings_tables.py`.

## Open before the first coder starts (from `pending_problems.md`)

Code and checks:
- `code/validate_coding.py` does not check `placed_after` (must name 0 or an earlier action).
- A `changes` record on a list field is written three ways: fix one in `facts_format.md` and check it.
- `participants.csv` gives only the starting origin: add a column for an origin changed in the story.
- `code/practitioners.py` accepts an empty folder and silently overwrites duplicates.
- Move the warnings adjudication merge script (`runs/codification/warnings_trial/adjudicate.py`) into
  `code/` with tests.
- Two trial codings to check: Godzilla's origin in *Godzilla vs. King Ghidorah*, and Sylar in *Heroes*
  (altered in action 36 with no `changes` record).

For the prompts (wording, not new rules):
- The facts prompt should say plainly that the destruction of the lab or project is its own `halt`
  act; coders left it out in about half the stories that have it.
- Warnings sheet notes (section "The warnings sheet, for the next batch"): these need the curator's
  decision before they change the sheet; ask, one problem at a time, with plot context and a
  recommendation.

## Rules while the coders run

- Blindness: coders read only their sheets, the dossiers, enrichment, sources and their inputs; never
  `works/entries/`, `works/codings/`, `results/`, `source_data/`, `docs/theory/`, `docs/rulings.md`,
  other agents' folders, or the web.
- **Commit subjects name no work and no ruling** while coders run: coders see the recent git log.
- New rule problems go to `pending_problems.md`, not into the sheets.
- Questions for the curator: plain language, one problem at a time, plot context, a recommendation,
  no field names or agent IDs; only recurring problems that change values.
- Never delete `cache/opus/` (the subtitle zip).
- Download only through `code/webget.py`.
- Watch the token budget; launch agents in waves and log each one in `launch.md`.

## After the coding (not for the coders)

- The replication analyses (pilot pies, practitioner kinds, plot groups) are run by the analysis
  session. The plot moves are marked by a separate reading pass on the stories, after the coding; the
  coding needs nothing extra for it.
