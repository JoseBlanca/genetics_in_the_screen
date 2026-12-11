# The 100-work study: handoff (prepared 2026-12-11)

For a fresh session that will run the study. Read this first, then `../pilot/HANDOFF.md` (status of
the codebook after the pilot) and `../pilot/results.md` (what the pilot found). Project rules are in
`CLAUDE.md`: run Python with `uv run`; agents never commit; each agent gets its own folder; the
curator decides methodology (ask before changing the codebook, the rulings or the rubric); never
read or commit `source_data/` (copyrighted books); never touch `/Users/jose/webs/web_jblanca`.

## Status (2026-12-11, night): stages 1 and 1b run; stage 2 restarts from scratch, not launched

- **Stage 1** ran on the 22 validation works; **stage 1b** re-tested the revised rules on the 10
  works then marked `double_coded` (`stage1/results.md`, `stage1b/results.md`). The curator revised
  the documents after each (`pilot/rulings.md`, "After stage 1" and "After stage 1b"). Committed.
- **Decision (curator, 2026-12-11): restart.** Every coding so far follows an earlier draft, and
  every round was used to revise the documents. Stage 2 recodes everything with the current
  documents, frozen for the whole run: `2_facts.md` draft 11, `3_judgements.md` draft 8,
  `6_tensions.md` draft 11, `pilot/tension_sheet.md` and `pilot/tension_format.md` as committed.
  The computed rules (`pilot/compute_tensions.py`) stay frozen at the pilot version: a recall
  check only; the adjudicated tensions are the measurement.
- **Problems found during the run go on a list for after it**; the documents are not changed
  mid-run. Only a serious problem stops the run: then fix it and recode the works it affects.
- **The plan is `stage2/plan.md`** (made by `plan_stage2.py`, seed 20261212); see "Stage 2" below.
  It waits for the curator's review of the list.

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

## Stage 2 (restart; after the curator's go-ahead)

- **Works (119):** the 77 new works of `works.json` (the 10 of stage 1b included), the 20 pilot
  works and the 22 validation works, each coded once by an A agent (A1–A12, about 10 each).
- **Reliability:** a new random draw of 10 new works that no round has used and no document names
  (the old `double_coded` works were used up by stage 1b). They are coded a second time by B1 and
  B2 (5 each). This is the reliability reported for the final documents. `works.json` keeps its
  `double_coded` field as the record of the stage 1b draw.
- **Stage 1b works:** their single A coding is compared with their stage 1b codings (A and B),
  which tests the post-1b changes at no extra cost (`compare.py` with the old folders as `--b`).
- **Named works (33):** works named as examples in a document the agents read are marked `ex` in
  the plan. Their codings are part of the dataset but are not out of sample.
- **Tension analysts:** six batches of about 20 works (`T1-b1` … `T1-b6`, `T2-b1` … `T2-b6`), each
  adjudicated by `J-b1` … `J-b6` once both of its analysts have finished.
- **Folders:** `stage2/<agent>/`. Prompts unchanged, with `{STAGE}` = `stage2`, the works from
  `stage2/plan.json`, and for the adjudicators `{TA1}`/`{TA2}` = `T1-bN`/`T2-bN`.
- **Order and pace:** waves of about six agents. The coders and the analysts are independent, so
  waves can mix them; each adjudicator follows its batch's two analysts.
- **Afterwards:** validate; run `pilot/compute_tensions.py` on every coding; run `compare.py` on the
  reliability works (A agents' folders against B1, B2) and on all tensions (T1-bN, T2-bN against
  J-bN); write `stage2/results.md` beside stage 1b; collect the agents' feedback into one ranked
  list for the curator.
- **Cost:** 129 codings (26k output tokens each in the pilot) + 238 analyses (11k) + 6
  adjudications: about 6M tokens.

## Files

| File | What it is |
|---|---|
| `select_works.py` | the stratified draw (seeded, reproducible) |
| `plan_stage2.py` | the stage 2 restart: reliability draw and batches → `stage2/plan.json`, `plan.md` |
| `works.json`, `works.md` | the validation, development and new works; the proposed sample for the curator |
| `prompts/coder.md` | fact coder and judgement analyst (copy of the pilot prompt with study paths) |
| `prompts/tension_analyst.md` | tension analyst (copy of the pilot prompt with study paths) |
| `prompts/adjudicator.md` | new: settles T1 against T2 from the dossier, with a reason per decision |
| `stage1/`, `stage2/` | agent outputs (created by the run) |

The agents read the coding documents in `agents/codification/` and the pilot files they need
(`pilot/rulings.md`, `pilot/format.md`, `pilot/tension_sheet.md`, `pilot/tension_format.md`);
these stay where they are. The rules (`pilot/compute_tensions.py`, `pilot/tension_rules.md`) are
frozen for stage 1.
