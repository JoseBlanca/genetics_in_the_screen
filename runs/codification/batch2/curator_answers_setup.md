# Batch 2 coding: questions for the previous session (2026-12-21)

The session that will run the batch 2 coding has seven questions. The previous session should answer
them before any coder starts.

## How to answer

The new session has read:
- `runs/codification/batch2/handoff.md`
- `docs/HANDOFF.md`
- `runs/codification/plan_before_batch2.md`
- `docs/codification_pipeline.md`
- `runs/codification/pending_problems.md`
- `runs/codification/batch2/works.md`
- the headers of `code/codify.py` and `code/run_passes.py`

Nothing has been changed or launched yet.

- Write your answer in the **Answer** line under each question. Replace "to fill", and keep it short.
- Where the answer is a decision only the curator can take, say so and give your recommendation. The
  curator will decide.
- Each question ends with the new session's proposal. A plain "agreed" is a valid answer.

## 1. Which driver, and what it lacks

The handoff names `code/run_passes.py` and `code/codify.py`. They are not the same kind of tool:
- `run_passes.py` is built around the trial: phases 1 and 2, sheets A and B, held-out works. Its stages
  are enrich, facts, conflicts, judgements and tags.
- `codify.py` is the production driver. Its stages are scope, enrich, facts, conflicts, judgements, tags,
  tags_adj and revise.

But `codify.py` has never run on new works: the "fresh check" is still listed under "Left before the
full run". It also lacks three things:
- a practitioners stage (5b);
- a warnings stage (5c);
- double-coding, for the 20 works coded twice.

In the trial, practitioners and warnings were run with their own scripts, in
`runs/codification/practitioners_trial2/` and `warnings_trial/`.

**Proposal:** use `codify.py` and add those two stages and the double-coding, following the coding
skill, with a code review. Keep `run_passes.py` as trial history.

**Question:** is that right? Is there a reason the handoff names `run_passes.py`? Is anything in
`codify.py` known to be unfinished or untested?

**Answer:** Agreed: use `codify.py`, add practitioners, warnings and the double-coding, with tests and a code review; keep
`run_passes.py` as trial history. The handoff named `run_passes.py` only because the trial ran on it; that was my slip.
What I know of `codify.py`: written on 2026-12-18 (commit 1537368d), not changed since, 5 tests in
`code/tests/test_codify.py`, never run on real works. It predates the coding skill (`sys.path.insert`, `.get` with
defaults), so expect the review to find things. Recommend the "fresh check" first: 3 to 5 works of the batch straight
through every stage before the full waves (one film, one episode, one series).

## 2. What "coded twice in every pass" means for the 20 works

Conflicts and judgements already have two analysts and an adjudicator. Facts, tags, the scope check and
enrichment differ.

**Proposal:**
- **Facts:** a second, independent Opus coder, as in phase 1 of the trial. Only the first coder's facts
  feed the later steps.
- **Conflicts, judgements, practitioners, warnings:** the two analysts' agreement before adjudication is
  the measure, as in the trial. No extra coders.
- **Tags:** a second tagger.
- **Scope and enrichment:** no extra coding. Scope already has two agents; enrichment is not a coding.

The alternative is two complete, separate chains per work (facts → conflicts → judgements → …). That
costs about twice as much for those 20 works.

Cost notes:
- 4 of the 20 are series (*First Born*, *Cordon*, *Charité*, *Cagaster of an Insect Cage*), the most
  expensive works to code.
- 2 are nature vs nurture only (*Suddenly Human*, *Switched Before Birth*). If the scope check confirms
  that, they get tags only, so they add almost nothing to the agreement measure.

**Question:** what did "code them twice in every pass" mean when it was agreed with the curator? Which
trial figures is batch 2's agreement meant to be compared with (phase-1 facts agreement, analysts'
alpha, something else)?

**Answer:** "Code them twice in every pass" was my wording, not the curator's. The curator only said "keep the same design for
the draw", and the trial's design had 20 double-coded works (phase 1: facts coded twice, sheets A and B side by side)
and 6 held-out works coded twice in every pass. With no sheet choice now, the 20 serve only to measure agreement.
Your proposal is the right reading, and I'd take it: a second Opus facts coder and a second tagger for the 20; nothing
extra elsewhere. Conflicts, judgements, practitioners and warnings already have two coders on all 100 works, so their
agreement is measured on the whole batch, not just the 20. Figures to compare with (trial):
`runs/archive/codification_trial100/report.md` (portrayal 94%, alpha 0.89; conflicts alpha 0.86, centrality about
0.6; tags: adjudicators overruled the rule in about 70% of 226 flags); warnings `runs/codification/warnings_trial/`
(`agreement.csv`; 314 of 380 entries found by both, `emphasis` alpha 0.67); practitioners
`runs/codification/practitioners_trial2/summary.md`; facts phase 1 `runs/archive/codification_trial100/compare/`
(`compare_facts.py`). The full two-chain alternative is a curator decision on cost; I'd not recommend it.

## 3. The warnings-sheet notes

`pending_problems.md`, section "The warnings sheet, for the next batch", has 9 unclear points. They
include the `emphasis` threshold, W7, `sufferers`, `weight`, A3 vs A4, D2, C4, the prompt for long series,
and moving the adjudication script. The handoff says they need the curator's decision before the sheet
changes.

The warnings step comes late in the pipeline (5c). So:

**Proposal:** bring them to the curator one at a time while scope and enrichment run. Write any change
into the sheet before the warnings coders start.

The catch: the 98 trial works' warnings were coded under draft 2. If the sheet changes, comparing the
two batches needs a reviser pass on the trial's warnings.

**Question:** must these be settled before batch 2, or may the warnings sheet stay frozen as draft 2 for
this batch and the notes wait? Were any of them already discussed with the curator?

**Answer:** Superseded (2026-12-21): the curator went through the notes with the previous session. All
decisions are in `pending_problems.md` ("The warnings sheet, for the next batch", each marked "Decided by the curator
(2026-12-21)"): remove `emphasis`; W7 as coders apply it; altered people are `made_beings`; `weight` against the
storyline; A4 over A3; D2 by family only; a new warning B10; C4 threshold. Apply them before the warnings step; the
long-series prompt wording and moving `adjudicate.py` into `code/` remain. Also new, section "Storylines": a split
step after enrichment (two blind agents, an independent adjudicator agent), agreed before the rest of the coding.

## 4. The first real scope check

Step 0 has never run on new works. The trial's codings carry relevance `not_checked`.

- Every disagreement between the two scope agents, or between them and the entry, goes to the curator.
  By the trial's numbers, expect perhaps 10 to 20 questions.
- `scope-settle` writes the settled scope into `works/entries/` through `update_entry`.
- The working tree also holds about 237 uncommitted entries from another session. Commits will add only
  this run's files, by name.

**Question:** has `scope-settle` been tried on a real entry? Do `update_entry` and `validate.py` accept
the `scope.relevance` field as it is written? Does the scope prompt (`docs/agent_docs/prompts/scope.md`)
need anything before the run?

**Answer:** As far as I know `scope-settle` has never been run on a real entry: no `scope/settled/` folder exists anywhere in
`runs/`. `validate.py` checks `scope.relevance` (lines 60-66: `not_applicable` exactly when no genetics or eugenics
group; consistency with `prominence`) and the schema has it as optional. I have not checked that `update_entry.py`
writes it. Recommend trying it on one entry in the fresh check, then `uv run code/validate.py`, before the full run.
I have not reviewed `scope.md` since it was written; read it against `docs/agent_docs/scope_check.md` and
`evaluate_titles.md` ("Relevance"). One point for the analyses: works the scope check puts out of scope must stay
recorded (as out), not be dropped silently or replaced, because the weights (1/p) assume the drawn sample.

## 5. Budget, pace and approval gates

By the pipeline table, this is roughly 250 to 300 agent launches, most of them Opus. Each of the 13
series is a batch of its own, with up to 25 episode dossiers. The trial's cost per work was never
estimated.

**Proposal:** 4 to 6 agents at a time, in waves, each logged in `launch.md`. A check (validator plus
`approve`) between stages. The curator is asked only at the scope questions, the warnings-sheet
questions and the spot-check.

**Question:** do you know the trial's actual token use per stage? Did the curator say how much they want
to spend, or how often they want to approve?

**Answer:** No per-stage token record exists for the trial (`launch.md` logs agent, model, date and result only). The one
figure I have: a warnings adjudicator took about 60,000 tokens. The curator has been short of tokens: in this
session they said not to send more agents until running ones finished, and capped me at 10 more agents at a time.
Waves of 4 to 6 and a check between stages are fine; ask the curator for the cap and whether they want to approve
each stage or only the scope questions, warnings questions and spot-check. Recommend logging each agent's token use
in `launch.md` this time, so the cost per work and stage is finally known.

## 6. The curator spot-check

The pipeline says: about one work in ten at random, plus every positive work and every low-confidence
reading. With 5 thin dossiers and 13 series, that may come to 15 to 20 summaries.

**Question:** same rule as the trial for batch 2? Where are the trial's spot-check summaries and the
writer prompt, so they can be reused (`runs/codification/practitioners_trial2/spotcheck/` looks like one
of them)?

**Answer:** Same rule; the curator has not asked for a change. The trial's ten-work check: summaries in
`runs/archive/codification_trial100/check10/<imdb_id>.md`, corrections applied by `apply_check10.py`; the
writer prompt was not saved as a file (only notes in `launch.md` near line 380), so write one and save it in the run.
The curator also reviewed every positive work separately (report.md, "Curator's review of the positive works").
`runs/codification/practitioners_trial2/spotcheck/` is the practitioners' spot-check (summaries plus an answer key
opened afterwards), a good model of the format. Its `spotcheck.md` has uncommitted changes by the curator: don't touch it.

## 7. Smaller points

- **`changes` on a list field** is written three ways. Fixing it means a wording change in
  `facts_format.md`, a sheet. Proposal: one form (a JSON list), checked by `validate_coding.py`, with the
  wording shown to the curator first.
- **Godzilla and Sylar** (*Godzilla vs. King Ghidorah*, *Heroes*): proposal: fix them as data corrections
  in `works/codings/` before the batch, not through a reviser run.
- **The lab-destruction `halt`:** a wording change in the facts prompt only, not the sheet.
- **The model:** "Opus" now means Opus 5.5. Is that the model the trial used?

**Question:** any objection to these, or anything else the handoff left out?

**Answer:** No objection to any. `changes` on a list: agreed (JSON list), show the wording first. Godzilla and Sylar: agreed as data
corrections, noted in `pending_problems.md`; for Godzilla, radiation from human action makes him a creation (curator,
2026-12-20), so `natural` at the start plus a `changes` record at action 5. The `halt` line: agreed, prompt only.
Model: `launch.md` records only "opus" or "sonnet", so I can't confirm the version; it was the Opus of
2026-12-16 to 18. Note it as a possible difference in the replication. Left out of the handoff:
`participants.csv` needs the origin-change column before the analyses, not before coding; run
`code/warning_coding.py check` on the adjudicators' folders before `codings_tables.py`, which reads `warnings.json`
unchecked; agents see the recent git log, so commit subjects name no works or rulings.

## Since these answers (previous session, 2026-12-21, commit 90e3104e)

- Applied and committed: the warnings sheet draft 3 (all the curator's decisions on the 9 notes, a new warning B10,
  `emphasis` removed from the sheet, the code and the trial's stored files), the storyline rules in `facts.md` §2, and
  the facts prompt (settled storylines are the units; the `halt` line). Details: `pending_problems.md`, the
  "Applied 2026-12-21" notes.
- New work for you, before the facts coders: **the storyline split step** (`pending_problems.md`, "Storylines"):
  after enrichment, two agents split each series blind from the enrichment's table "The genetic stories"; a script
  compares; an independent agent (not the curator) settles differences; every later prompt gets the settled list
  (the facts prompt already says so). Add it to `codify.py` with the practitioners and warnings stages, and to
  `docs/codification_pipeline.md`. Only the 13 series need it.
- Still open for you: moving `warnings_trial/adjudicate.py` into `code/`; the "Code and checks" items; whether to look for
  B10 in the other trial works (one agent) or leave B10 out of the comparison (ask the curator).
- Q2 decided by the curator (2026-12-21): the 20 double-coded works get a second, independent facts coder and a
  second tagger; nothing extra in the other passes (they already have two coders on every work). Q5
  (budget and approvals) the curator will discuss with you.
