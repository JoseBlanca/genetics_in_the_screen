# The 100-work study: handoff (prepared 2026-12-11; stage 3 prepared 2026-12-12)

For a fresh session that will run the study. Read this first, then `../pilot/HANDOFF.md` (status of
the codebook after the pilot) and `../pilot/results.md` (what the pilot found). Project rules are in
`CLAUDE.md`: run Python with `uv run`; agents never commit; each agent gets its own folder; the
curator decides methodology (ask before changing the codebook, the rulings or the rubric); never
read or commit `source_data/` (copyrighted books); never touch `/Users/jose/webs/web_jblanca`.

## Stage 3 has run (2026-12-12)

All 8 agents finished; the blindness check is clean. The results and the points for the curator are
in `stage3/results.md` (§5); the launch log is `stage3/launch.md` and the problems raised during the
run are in `stage3/run_problems.md`. The next step is the curator's decisions on `stage3/results.md`
§5. Nothing is running. The section below is kept as the record of how the run was launched.

## Record: how stage 3 was launched, the check run (prepared 2026-12-12)

Everything is decided, written and committed; nothing is running. The next session launches stage
3, monitors it, analyses it and reports to the curator. **Do not change the coding documents, the
tension sheet or the rules during the run**: problems go on a list for afterwards (only a problem
that makes the coding impossible stops the run; ask the curator first).

**Why:** after stage 2 the curator revised the documents (`stage2/results.md` §6, all points
decided; `pilot/rulings.md`, "After stage 2"). Stage 3 checks the revisions on a small set before
they are used on the rest of the corpus. The curator's reading of six stage 2 works already agreed
with the revised rules in all six (`stage2/curator_reading.md`).

**The frozen documents:** `1_foundations.md` (Units revised), `2_facts.md` draft 13,
`3_judgements.md` draft 10, `6_tensions.md` draft 13, `pilot/tension_sheet.md`,
`pilot/tension_format.md`, `pilot/format.md`, `pilot/rulings.md`, as committed.
`pilot/compute_tensions.py` stays frozen and is not run in stage 3.

**The plan:** `stage3/plan.md` and `plan.json`, made by `plan_stage3.py` (seed 20261214).
- 23 works, all coded in stage 2, so every coding has a before and after. They are in four groups:
  - **target (13):** stage 2 went wrong in a way a revision addresses;
  - **units (3):** *Stargate SG-1*, *Stargate Atlantis*, *One Piece*;
  - **compliance (3):** works the documents now cite as worked readings;
  - **control (4):** works where everything agreed and nothing should change.
- Coders A1 (8 works), A2 (9) and A3 (6) code each work once. B1 and B2 code 10 of them again for
  reliability: nine out-of-sample target works and *Stargate SG-1*.
- T1 and T2 read all 23 works; J adjudicates.
- 8 agents in all.

**Steps:**
1. Render the prompts: `uv run agents/codification/study/render_prompts.py --stage stage3 --scratch
   <this session's scratchpad> --out <scratchpad>/prompts3`.
2. Create `stage3/<agent>/` for each agent before launching it. Keep a launch log in
   `stage3/launch.md` (agent, task id, result) and `stage3/agents.json` (agent -> task id, for the
   blindness check).
3. Launch all seven of A1–A3, B1, B2, T1 and T2 at once: `general-purpose` agents, with
   `run_in_background: true` and the file's text as the prompt. Launch J when T1 and T2 are both
   done.
4. As each agent finishes, run `uv run agents/codification/study/stage3/run_scripts/check_coder.py
   agents/codification/study/stage3/<A or B agent> agents/codification/study/stage3/plan.json`. It
   checks:
   - files, nulls and directions;
   - action orders are unique (new);
   - in a series coded in units, that each unit has `kind` and that the units pool as
     `1_foundations.md` says (new).

   Relay each agent's summary to the curator briefly.
5. **Lessons from stage 2:**
   - Six agents hit the usage limit. Resume the **same** agent (SendMessage) from its own files.
   - A coder cut off by a safety classifier is resumed with: keep the `central_conflict` sentences
     unchanged, code at plot level, and skip a work only if it still cannot be done.
   - Agents filled required fields with helper defaults. Ask them to record any default in
     `doubts`.
   - Check that temporary files stay in each agent's own scratch folder; the prompts now say so.
6. **After the run:**
   - Check blindness: `uv run agents/codification/study/stage3/run_scripts/blindness.py
     agents/codification/study/stage3`. Stage 3 agents must not read `stage2/`: the same works'
     old codings are there.
   - Run the usual measures:
     `uv run agents/codification/study/compare.py --plan agents/codification/study/stage3/plan.json
     --a agents/codification/study/stage3/A1 agents/codification/study/stage3/A2
     agents/codification/study/stage3/A3 --b agents/codification/study/stage3/B1
     agents/codification/study/stage3/B2 --analysts agents/codification/study/stage3/T1
     agents/codification/study/stage3/T2 --reference agents/codification/study/stage3/J --titles
     data/titles --title "Study stage 3" --out agents/codification/study/stage3/comparison_tables.md`.
     Leave out `--computed`; if compare.py insists on it, extend it rather than running the frozen
     rules.
   - Run the before-and-after comparison: `uv run agents/codification/study/compare_check.py --plan
     agents/codification/study/stage3/plan.json --titles data/titles --out
     agents/codification/study/stage3/check_tables.md`.
7. **Write `stage3/results.md`.** For each revision, say whether it worked:
   - **directions by purpose:** *Dual*, *The Witch: Part 2*, *Limitless*;
   - **practitioners by their genetic work:** *Hobbs & Shaw*, which the curator says is negative;
     *Children of Auron*; Egghead in *One Piece*;
   - **biological agents against drugs:** *Warning Sign*, *NightMan*;
   - **units and pooling;**
   - **the tension sheet:** adjudications per work against stage 2's 27 on the same works (12
     presence, 7 answer, 3 mode, 3 number, 2 centrality), and the use of `no_ending`;
   - **the controls** are unchanged;
   - **reliability:** direction α and judgement α beside stage 2's (0.75 and 0.76).

   Collect the agents' feedback into one ranked list. **Report to the curator and stop.**

**Cost:** about 33 codings (about 26k output tokens each) + 46 tension analyses (11k) + 1
adjudication: about 1.4M tokens.

## Stage 2 has run (2026-12-11, evening)

All 32 agents finished. The results, the ranked feedback and the points for the curator are in
`stage2/results.md`; the launch log is `stage2/launch.md`. The next step is the curator's decisions on
`stage2/results.md` §6. Decided so far (`3_judgements.md` draft 10; `pilot/rulings.md`, "After stage 2"): point 1
(directions by purpose), point 3 (practitioners by their genetic work, not their character) and
point 6 (a MacGuffin counts; register does not weigh). Point 2 (minimum weight) is declined: the tier rule and the `mixed` threshold stay.
Points 4, 5 and 8–10 are decided too (`2_facts.md` draft 13, `6_tensions.md` draft 13, the tension
sheet and format, `1_foundations.md` Units, `pilot/format.md`, the prompts). Point 7: the curator
read the six works in `stage2/curator_reading.md`: all six agree with the revised rules (2026-12-12).
Nothing is running. The section below is kept as the record of how the run
was launched.

## Record: how stage 2 was launched (state on 2026-12-11, end of day)

Everything is decided, written and committed; nothing is running. The next session launches stage
2, monitors it, analyses it and reports to the curator. **Do not change the coding documents, the
tension sheet or the rules during the run**: problems go on a list for afterwards (only a problem
that makes the coding impossible stops the run; ask the curator first).

**How we got here** (details in the files named):
- Stage 1 (22 validation works) and stage 1b (10 new works) ran: `stage1/results.md`,
  `stage1b/results.md`. The curator revised the documents after each.
- A first stage 2 launch was **stopped** after 4 coders and 2 tension batches had finished
  (`stage2_stopped/`, kept as evidence; not data). Its problems and the curator's decisions on each
  are in `stage2_stopped/open_issues.md` and `../pilot/rulings.md`, "After the stopped stage 2 run".
  The main change: **the direction of each judged element toward genetics is the analyst's
  judgement** (one question, one line of reason), no longer a closed list of rules; the score
  stays mechanical. Also new: a required `analyst_reading`, series coded in units, and the other
  fixes listed there.

**The frozen documents for the run:** `1_foundations.md`, `2_facts.md` draft 12, `3_judgements.md`
draft 9, `6_tensions.md` draft 12, `pilot/tension_sheet.md`, `pilot/tension_format.md`,
`pilot/format.md`, `pilot/rulings.md`, as committed. The computed tension rules
(`pilot/compute_tensions.py`) stay frozen at the pilot version: a recall check only.

**The plan:** `stage2/plan.md` and `plan.json` (made by `plan_stage2.py`, seed 20261213). 119
works; coders A1–A12 (about 10 works each); B1 and B2 code the 10 reliability works a second time;
tension batches b1–b6 (about 20 works each), each read by `T1-bN` and `T2-bN` and then adjudicated
by `J-bN`.

**Steps:**
1. Render the prompts: `uv run agents/codification/study/render_prompts.py --scratch <this
   session's scratchpad> --out <scratchpad>/prompts`. Each file is one agent's full prompt.
2. Create `stage2/<agent>/` for each agent before launching it, and keep a launch log in
   `stage2/launch.md` (agent, wave, result).
3. Launch `general-purpose` agents with `run_in_background: true`, the file's text as the prompt,
   about six at a time. As each finishes, check its files parse, log it, and launch the next. Launch
   `J-bN` as soon as both `T1-bN` and `T2-bN` are done. Suggested order: A1–A4 with T1-b1 and T2-b1
   first, then alternate coders and analyst pairs so the adjudicators can start early.
4. **Lessons from the stopped run:**
   - A coder's response may be cut off by a safety classifier on works about bioweapons or
     eugenic killing (it happened to A4). Resume the **same** agent (SendMessage) with: keep the
     `central_conflict` sentences unchanged, code at plot level with no technical detail, and
     skip a work only if it still cannot be done, saying so in `feedback.md`. The prompt already
     asks for plot-level coding.
   - Agents wrote helper scripts into the shared scratchpad; the prompts now give each agent its
     own `<scratchpad>/<agent>/`.
   - Relay each agent's summary to the curator briefly as it finishes (derived portrayals, main
     problems), and keep a running list of the problems for the results.
5. **Before the analysis, extend `compare.py`** for the new fields:
   - `direction` on each judgement: agreement between A and B on matched elements (α and %
     identical), overall and by element kind;
   - `analyst_reading` against the derived `overall_portrayal`: how often they differ, per coder,
     with the works listed (these go to the curator);
   - series coded in units (`unit` on actions and judgements, `derived_by_unit`): match by unit;
   - the stage 1b works: compare their stage 2 A coding with the stage 1b A and B codings.
6. **After the run:** validate every file (no nulls; terms in the documents); check blindness from
   the agents' tool calls as in stages 1 and 1b; run `compute_tensions.py` on every coding; run
   `compare.py` on the reliability works (A agents against B1, B2) and on the tensions (T1-bN,
   T2-bN against J-bN); compare the derived portrayal with the site's (`data/titles/`, excluding
   `pending` and `not_evaluated`); write `stage2/results.md` with each figure beside stage 1b's;
   collect the agents' feedback into one ranked list. **Report to the curator and stop.**

**Cost:** about 129 codings (about 26k output tokens each) + 238 tension analyses (11k) + 6
adjudications: about 6M tokens.

## What the curator decided (2026-12-11)

- **Expand the coding to about 120 works, in two stages**, so that the analysis steps after the
  coding (clusters, typical plots, scientist types, tensions over time) can start.
- **Stage 1 is the gate:** the validation set (22 works) is coded and analysed first. The curator
  sees the results before stage 2 starts. If a fix failed, the coding instructions are corrected
  before stage 2, not the codings afterwards.
- **Stage 2:** the 77 new works plus the 20 pilot works re-coded with the revised documents (as a
  development set: their pilot codings follow the old rules).
- **Double coding only where reliability is measured:** all of stage 1, and 10 of the new works.
  Everything else gets one coder. The tension analysts work on every work twice (T1 and T2), and
  an adjudicator settles their disagreements: the adjudicated tensions are the measurement; the
  computed rules are a check.
- **No analysis plan written in advance.** The analyses are exploratory and the curator does not
  want to be constrained by a pre-registered plan. Do not write one; `4_analysis.md` is not a
  blocker for this study.

## Before launching: points for the curator

1. **The validation set has changed since it was chosen** (the script and lists already apply the
   proposal below; ask the curator to confirm before stage 1):
   - *Conviction* (tt1244754) and *CSI* (tt0247082) are forensics-only, hence out of scope since
     the curator's ruling of 2026-12-11 (they have no scope group). Dropped.
   - *Stargate SG-1* "Fragile Balance" no longer has its own entry: it was merged into the series
     entry *Stargate SG-1* (tt0118480). Proposed: code the series instead. It also replaces CSI as
     the test of the anthology rule (eleven genetics episodes in one dossier).
   - *The Fly* is the 1986 film (tt0091064); *Lilo & Stitch* is the 2002 film (tt0275847).
   - So stage 1 has 22 works, and the new works are 77 (22 + 77 = 99, plus the 20 pilot works).
2. **Validation works used as examples.** `1_foundations.md` and `2_facts.md` still use some
   validation works as examples (*GATTACA*, *Lorenzo's Oil*, *The Island* and others). This was left
   open after the pilot. A coder who has read an example about a work may code it more
   consistently than a new one. Options: leave it and note it, or replace those examples with
   works outside the study before stage 1. (The new works were drawn so that none is named in the
   coding documents.)
3. **The new works** are in `works.md` (and `works.json`): a proposal for the curator to review.
   Any work can be replaced; rerunning `select_works.py` with another seed gives another draw.

## The new works: how they were drawn

`select_works.py` (seed 20261211) writes `works.json` and `works.md`.

- **Population:** titles with a dossier, not documentaries, in scope (at least one scope group).
  That is 1,215 works after exclusions.
- **Excluded:** the pilot works; the validation works; every work named in the coding documents
  (by IMDb id, or by its title in italics); and every work coded in earlier rounds (`round2/`,
  `prototype_test/`, `proposal_*`, ignoring scratch folders).
- **One work per series:** an episode is skipped when its series, or another episode of it, is
  already in the study, the pilot or the drawn sample.
- **Strata:** decade bins, with the early decades over-sampled: the target is 12 before 1960, 15
  for 1960–1989, 25 for 1990–2009 and 25 for 2010 on. Only 9 eligible works exist before 1960, so
  the deficit passed to 1960–1989, which got 18.
- **Within a bin,** the draw follows the bin's mix of type (film, episode, series) and prominence
  (plot theme, mention, or no genetics group: eugenics or nature/nurture only).
- **Result:**
  - 45 films, 25 episodes, 7 series;
  - 60 plot themes, 7 mentions, 10 with no genetics group.
- **Portrayal** was not used as a stratum: most of the sample is still `pending` on the site. Its
  mix is listed in `works.md`.
- **Reliability subset:** 10 works drawn at random from the 77 are marked `double_coded`.

## Stage 1: the gate (22 works)

### Agents (all `general-purpose`, `run_in_background: true`, in parallel)

Prompts are in `prompts/`. Substitute the placeholders and pass only the text below the `---` line.
Outputs go to `study/stage1/<agent>/`.

| Agent | Prompt | Works |
|---|---|---|
| A1, B1 | `coder.md` | tt0007558 tt0160056 tt0077269 tt0091064 tt0096320 tt0104756 tt0708767 tt2234222 |
| A2, B2 | `coder.md` | tt0751137 tt0119177 tt0275847 tt0289043 tt0399201 tt1017460 tt0118480 |
| A3, B3 | `coder.md` | tt1078588 tt1318514 tt1334260 tt2331143 tt3316960 tt3967856 tt8589698 |
| T1, T2 | `tension_analyst.md` | all 22 |
| J1 | `adjudicator.md`, `{TA1}` = T1, `{TA2}` = T2 | all 22, **after** T1 and T2 finish |

The heavy series (Orphan Black, Stargate SG-1) are in different batches. In the pilot an agent
handled 10 works; these batches are 7 or 8, because the series dossiers are long. Some subagents
cannot write `feedback.md` (the harness refuses): the prompts tell them to put it in their final
message, so save it yourself. Note that `.gitignore` ignores any folder named `review`.

### After stage 1

1. **Validate** every JSON file: it parses; vocabulary spot checks; the minimum set is present.
   `pilot/compare.py` has the validation code.
2. **Run the computed rules unchanged** (they are frozen as revised after the pilot; this is their
   out-of-sample test):
   `uv run agents/codification/pilot/compute_tensions.py agents/codification/study/stage1/A1 agents/codification/study/stage1/A2 agents/codification/study/stage1/A3 agents/codification/study/stage1/B1 agents/codification/study/stage1/B2 agents/codification/study/stage1/B3 --out agents/codification/study/stage1/computed`
3. **Compare.** `pilot/compare.py` hard-codes the pilot's folders (A1, A2, B1, B2, T1, T2). Copy it
   to `study/compare.py` and take the folders as arguments: coders A = A1–A3, B = B1–B3. Add J1 as
   the reference for the computed tensions, alongside T1 against T2. Keep the pilot's measures,
   so the two runs can be compared directly.
4. **Write `study/stage1/results.md`**, as the pilot's `results.md`, and set each figure beside the
   pilot's. The points to watch (from `pilot/HANDOFF.md`):
   - whether the weak slots agree better: `affiliation` (α 0.56 in the pilot), `patients` (0.52),
     `instigator`, `known_at_start`, `practice_at_end`, `defies`;
   - whether the evidence change (dialogue may be quoted) fills the portrayal traits and `method`;
   - whether the derived portrayal still matches the site (compare only now, after coding;
     the coders never see `data/titles/`);
   - whether the judgements look anchored on the coder's own facts (if so, separate the judgement
     analyst from the coder for stage 2);
   - **the computed rules out of sample:** precision and recall against J1. In sample, after the
     revision, they were P 0.52 and R 0.65. A large drop means the rules were fitted to the pilot;
   - the adjudicator's feedback: which disagreements recur, and what in the sheet causes them;
   - the anthology rule on Stargate SG-1;
   - new tensions, and `central_conflict` sentences that fit no tension.
5. **Report to the curator and stop.** Propose fixes; change nothing in the codebook, the rulings,
   the sheet or the rules without the curator's decision. Stage 2 starts only after the curator
   has seen stage 1.

## Stage 2 (restart)

See "Start here" above. Reliability: 10 new works drawn at random from those not coded in stage
1b, not named in any coding document and not cited in `stage2_stopped/open_issues.md` (the wider
pool, curator 2026-12-11). Works named as examples in a document the agents read are marked `ex` in
the plan: their codings are data, but not out of sample. `works.json` keeps its `double_coded` field
as the record of the stage 1b draw.

## Files

| File | What it is |
|---|---|
| `select_works.py` | the stratified draw (seeded, reproducible) |
| `plan_stage2.py` | the stage 2 restart: reliability draw and batches → `stage2/plan.json`, `plan.md` |
| `render_prompts.py` | the stage 2 prompts, one file per agent, from the plan and `prompts/` |
| `stage2_stopped/` | the stopped first launch of stage 2 and `open_issues.md` (the curator's decisions) |
| `works.json`, `works.md` | the validation, development and new works; the proposed sample for the curator |
| `prompts/coder.md` | fact coder and judgement analyst (copy of the pilot prompt with study paths) |
| `prompts/tension_analyst.md` | tension analyst (copy of the pilot prompt with study paths) |
| `prompts/adjudicator.md` | new: settles T1 against T2 from the dossier, with a reason per decision |
| `stage1/`, `stage2/` | agent outputs (created by the run) |

The agents read the coding documents in `agents/codification/` and the pilot files they need
(`pilot/rulings.md`, `pilot/format.md`, `pilot/tension_sheet.md`, `pilot/tension_format.md`);
these stay where they are. The rules (`pilot/compute_tensions.py`, `pilot/tension_rules.md`) are
frozen for stage 1.
