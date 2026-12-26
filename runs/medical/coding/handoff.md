# The medical works: the second session's half (not for coders)

Set up by the first session, 26 Dec 2026. The 198 different works of the two lists (practitioners, medical scientists) were split at
random in two halves of 99 (`split_works.py`, seed in `halves.json`). First session: `runs/shared/run_h`. **Second session:
`runs/shared/run_i`.** `halves.json` says which list a work is in: coders must never see it, nor be told that there are two lists.

**Read first:** `runs/medical/decisions.md` (13 is the last), `runs/shared/sheets/CHANGES.md` §6, `runs/shared/trial/runs.md`.

**The rules are frozen.** Neither session changes `runs/shared/sheets`, `sheets_build`, `prompts` or `code` while the works are coded. Write doubts
down in your run's folder; if a program fault stops you, tell the curator, so that both sessions fix it once.

**Steps.** Program: `uv run runs/shared/code/codify.py`, never `code/codify.py`.
1. Evidence: 33 agents, sonnet, already rendered. `runs/codification/batch4/run_waves.sh runs/shared/run_i enrich sonnet AGENT...`
   (names in `state.json`). Then `check --stage enrich`, read the agents' questions and thin cases, `approve --stage enrich --note ...`.
2. Scope: `render --stage scope`, launch (opus), `check`, `scope-compare`, settle the differences in `run_i/scope/rulings.json`,
   `scope-settle --rulings ...`. Decide the clear ones; bring the curator only the unclear ones. A passing mention of genetics puts a work in
   the group genetics (decision 13, point 8). Medicine and medical research are separate fields; a work may have both.
3. `render --stage split`. The works are films and single episodes: if it says there are none, `approve --stage split --note "no series"`.
4. The rest in one go: `RUNNER=runs/codification/batch4/run_waves.sh MAX_FIVE_HOUR=70 runs/shared/trial/run_chain.sh runs/shared/run_i`.
   It stops at the first stage with a problem and can be started again.
5. If `derive` gives errors, `revise`; then `settle` (into `runs/shared/codings/`).

**Cost:** about 25 to 27 million tokens for the trial's 36 works, so some 70 million for 99. Nothing is analysed until both halves are settled.
