# Batch 4: hand-off to the second coding session (2026-12-23)

For a session that codes batch 4 on **another account**, in this same folder, while a first session codes
batch 3. Coders must not read this file. The curator approved the list (`works.md`) on 2026-12-23: the coding
can start.

## Before anything: the account

Agents run on the account of the session that launches them. Batch 3's session uses
`CLAUDE_CONFIG_DIR=/Users/jose/analyses/film_and_genetics/.claude`; this one must use another folder. Never log
in or out in batch 3's folder: it would change the account under the running coders.

Check at the start: `echo $CLAUDE_CONFIG_DIR` (not the project's `.claude`) and `claude auth status` (ask the
curator whether it is the account they mean). `run_waves.sh` and `usage_now.sh` here refuse to run with batch 3's folder.

## Read first

1. `CLAUDE.md`, `docs/HANDOFF.md`.
2. `docs/codification_pipeline.md` and the docstring of `code/codify.py` (the driver; all its commands).
3. `runs/codification/batch2/handoff.md`, sections "How the trial was run" and "Rules while the coders run"; its open
   items are done.
4. `runs/codification/pending_problems.md`, from "From the batch-2 feedback review" on.

## Two sessions in one folder

| Shared | Rule |
|---|---|
| Sheets, prompts, `code/`, `docs/` | **Frozen for both batches.** Do not change them. A rule problem goes to `runs/codification/batch4/pending.md` (create it), not to `pending_problems.md`, which batch 3's session writes. If something blocks you, ask the curator, who tells both sessions. |
| git | One branch, one index. Commit only when the curator asks. Before staging, `git diff --cached --quiet` must succeed (nothing of the other session's is staged); add by explicit path, never `git add -A` or `git commit -a`; commit at once. If `.git/index.lock` exists, wait; do not delete it. No push. Leave every other change in the tree alone. |
| Commit subjects | No titles and no rulings: coders of both batches see the log. |
| `works/entries`, `works/dossiers`, `works/codings` | Touch only batch 4's works. No work or series is in both batches. |
| `uv run code/codings_tables.py` | Rebuilds tables from every coding: run it only when the curator says that both batches are settled. |
| `cache/usage/` | Batch 4 writes `batch4.json`. Do not trust `rate_limits.json`: both sessions write it. |
| `cache/opus/`, `cache/` | Never delete anything. |
| Processes | Stop only what you started. The other session's coders are also `claude -p` processes: match on `batch4`. |
| `/Users/jose/webs/web_jblanca` | Never edit. |

## The works

100 works (`works.md`, `works.json`), drawn by `draw_works.py`, seed 20261224, from the entries at a9d4343a, with the design
of batches 2 and 3. 61 films, 22 episodes, 17 series; 20 double-coded. Thin dossiers (under 3 KB), to look at
first after the enrichment: tt1469217, tt2200779, tt1663662, tt4288674, tt12637626.

## Running it

1. The draw is approved and committed: do not run `draw_works.py` again (`works.json` md5
   06788b5df94b56364114767f7f840390).
2. `runs/codification/batch4/prepare_run.sh` (about a minute): the run folder `main/`, the double-coded marks, the episodes'
   dialogue and the scope prompts. Tested on 2026-12-23: 68 scope agents. tt6917250 has no episode dialogue.
3. Per stage: `codify.py render`, then the agents, `check`, read some of the output, `approve`, next stage.
   `runs/codification/batch4/run_waves.sh runs/codification/batch4/main STAGE MODEL AGENT…` launches blind headless sessions 5 at
   a time, waits above 85% of the 5-hour window and stops after a wave with a failure. Agent names and models are in
   `main/state.json`. Run it in the background under `caffeinate -i`, its output to `main/waves_STAGE.log`.
   Agents launched from the session itself are not blind: always use the launcher.
4. Order: scope → enrich (Sonnet; Opus for series) → split → facts → tags → conflicts → judgements → practitioners → warnings
   → derivation and settle. In conflicts, judgements, practitioners and warnings, an adjudicator follows the two coders.
5. Cost: batch 2 used 63 million new tokens, about 27% of a week of its account. Main stages in
   `runs/codification/batch2/main/costs.md`. Batch 3 so far: scope 4.5M, enrichment 7.4M.

## Scope differences

- `codify.py scope-compare`, then decide the clear differences yourself from `evaluate_titles.md` ("Scope") and earlier
  rulings, also where the checkers differ, and bring the curator **only the truly unclear ones** (the curator, 2026-12-23),
  in plain language, with a line of plot and a recommendation. Where both checkers agree against the entry, follow
  them unless you think they are wrong.
- `main/scope/rulings.json`: `{id: {groups, relevance, nature_nurture, storylines, note, decided_by}}`. `decided_by` is
  `curator` only for what the curator ruled, `session` for your own decisions. Never record yours as the curator's.
- Try `scope-settle --dry-run` first. Settle everything before rendering the enrichment: it is planned once.
- Batch 3's decisions, as precedents: `runs/codification/batch3/main/scope/rulings.json`.

## With the curator

Use they/them. Plain language, no field names or agent ids; numbered decisions with a recommendation. The
curator decides methodology: ask before anything that changes a rule. Their email is private.

## Afterwards

- Batch 4 is **the first regular batch** (the curator, 2026-12-23): once settled, its codings can go into the analyses, and
  problems found later can be fixed then. Batch 3 is the test: its results are not analysed until the kinds of scientist
  and the plot outlines are fixed, so leave it out of any analysis. This session codes; it analyses only if the curator asks.
- Do not weight batch 4 with its `p` alone when batches are pooled: each `p` is relative to what the earlier batches left.
