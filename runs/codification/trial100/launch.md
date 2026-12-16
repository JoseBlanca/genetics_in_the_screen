# The 100-work trial: launch log

Plan: `tmp/context.md` ("The 100-work trial"), `docs/theory/trial_plan.md`. Works: `works.md`
(drawn by `draw_works.py`, seed 20261216; approved by the curator 2026-12-16). Driver:
`code/run_passes.py` (plan, status, render, check, approve, choose); plan `plan.json`, state
`state.json`. Prompt templates: `prompts/<stage>.md`.

- Phase 1: the 20 double-coded works, sheets A and B side by side (two coders per sheet), facts
  coded twice. Then the curator chooses the sheet (`choose`).
- Phase 2: the other 80 with the chosen sheet, one coder per pass (conflicts: two analysts and an
  adjudicator); the 6 held-out works coded twice in every pass, in batches of their own.
- Stages, each with a gate: enrich → facts → conflicts → judgements; enrich → tags; derivations.

Templates ready: `facts`, `enrich` (the brief: `docs/agent_docs/enrich_dossiers.md`; series one
agent each, Opus; other works in fives, Sonnet). Still to write: `conflicts`,
`conflicts_adjudicator`, `judgements` (after the scientist description is added to the judgements
sheets), `tags`.

| Agent | Model | Launched | Result |
|---|---|---|---|
| (none launched: the curator asked to wait, 2026-12-16) | | | |
