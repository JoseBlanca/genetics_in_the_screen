# Judgements loop, round 1: launch log

2026-12-15. Sheets as used: `sheets_used/A`, `sheets_used/B` (as written in round 0, with
`intervention_outcome` moved to the coder). Works: the 4 anchors and the 9 works of conflicts
round 1 (`../works.json`), 13 in all. Input: the shared fact codings and the settled conflicts in
`../conflicts/`. Prompts: `prompts/<agent>.md`. Each coder has its own scratch folder.

| Agent | Sheet | Model | Status |
|---|---|---|---|
| A1 | A | default (Opus) | launched |
| A2 | A | default (Opus) | launched |
| B1 | B | default (Opus) | launched |
| B2 | B | Sonnet | launched |
| scripts | — | default (Opus) | launched: `derive_A.py`, `derive_B.py`, `derive_common.py`, `compare_judgements.py` |
