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

Curator's go-ahead for phase-1 enrichment: 2026-12-16 (rulings, Dossier enrichment 7–8).

Templates ready: `facts`, `enrich` (the brief: `docs/agent_docs/enrich_dossiers.md`; series one
agent each, Opus; other works in fives, Sonnet). Still to write: `conflicts`,
`conflicts_adjudicator`, `judgements` (after the scientist description is added to the judgements
sheets), `tags`.

| Agent | Model | Launched | Result |
|---|---|---|---|
| enri-p1-b01-c1 | sonnet | 2026-12-16 | done: 5 files, 1 page fetched, all dialogue matches; Virus: MM-88 made by genetic manipulation (dossier said accidental); thin sources for She Demons, Miss Beautiful, Dobie Gillis; no questions |
| enri-p1-b02-c1 | sonnet | 2026-12-16 | done: 5 files, 5 pages fetched, all dialogue matches; Accidental Spy: Anthrax II made by an unnamed American biochemist, Park the middleman; question: does The Accidental Spy belong (engineered anthrax only)? |
| enri-p1-b03-c1 | sonnet | 2026-12-16 | done: 5 files, 6 pages fetched, all dialogue matches; Kevin: no genetic content found (only a critic's "bad seed"); dossier errors in Another World, Deep Blue Sea 2, Mommy's Little Princess, "8"; no questions |
| enri-p1-b04-c1 | sonnet | 2026-12-16 | done: The Red Virgin; dossier wrongly said no eugenic element (dialogue and reviews show it); no questions |
| enri-p1-b05-c1 | opus | 2026-12-16 | done: series file + 8 episode dossiers, 17 pages fetched, all 13 episodes' dialogue matches; dossier mixes in the 2023 revival; questions: 5 episodes without dossiers |
| enri-p1-b06-c1 | opus | 2026-12-16 | done: series file + 9 episode dossiers, 4 pages fetched, all 22 episodes' dialogue matches (series-level OPUS file is S1E14); questions: 5 borderline episodes without dossiers |
| enri-p1-b07-c1 | opus | 2026-12-16 | done (~35 min): series file + 10 episode dossiers, 4 pages fetched, all episode dialogue matches (series-level OPUS file is ep. 4); its question (full dossiers for arc-only episodes) is already answered by ruling 7: yes |
| enri-p1-b08-c1 | opus | 2026-12-16 | done: series file + 20 episode dossiers (agent split into 4 forks), 3 pages fetched; ep. 1 file is the Theatrical Cut (dialogue wanted), series-level file a recap special; questions: Theatrical Cut, Special |
