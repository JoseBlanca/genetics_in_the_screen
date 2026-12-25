# The trial: handed to the first session (not for coders)

The curator, 24 Dec 2026: the coding of the medical trial belongs to the first session. This replaces, for the trial, point 6 of
`runs/medical/decisions.md`. The second session had started gathering its evidence at about 18:00 and stopped it the same day. Nothing was coded.

**Where it stands**
- `run_a` (36 new works), stage `enrich`: agents b11, b12 and b14 finished and pass the program's check; their reports have not been read yet.
  b13 (tt0330251) was stopped half-way and has to be run again; b01 to b10 were not started.
- `run_b` (20 genetics works again), stage `enrich`: nothing started. The files are copies of the old dossiers, to be completed.
- Everything is rendered. No stage is approved.
- `run_c` (199 assisted reproduction works) is not part of the trial: the second session goes on gathering its evidence.

**To go on**
- What each run is: `runs.md`. Models: b11 to b14 of `run_a` and b04 to b08 of `run_b` opus, the others sonnet.
- Launch: `runs/codification/batch4/run_waves.sh runs/shared/run_a enrich MODEL AGENT...` (`WAVE`, `MAX_FIVE_HOUR`).
- Program: `uv run runs/shared/code/codify.py`, never `code/codify.py`, for every stage, and so not `run_two_steps.sh`.
- Order: enrich; scope, `scope-compare`, `scope-settle`; split, `split-compare`; facts and tags; conflicts; judgements; practitioners and
  warnings, `warnings-merge`, `tag-flags`, `tags_adj`; `derive`, `revise` if there are errors; `settle` (into `runs/shared/codings/`).
- Coders must be launched headless: agents launched from inside a session receive the curator's messages.

**Still to do before the trial's numbers are used**
- Done 25 Dec: the independent review of `runs/shared/code`, findings fixed (`review_2026-12-25.md`). The tables and the agreement scripts do not read results by field yet.
- Open points on the rules: `runs/shared/sheets/CHANGES.md`. To change a sheet, edit `runs/shared/sheets_build/`.
- Done 25 Dec: the ruling on germs used as weapons is in `sheets/B/judgements.md` §9.
