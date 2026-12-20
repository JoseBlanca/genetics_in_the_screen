# Rule changes waiting for the next batch

The coder sheets are frozen (curator, 2026-12-18); changes are collected here and applied together
(`docs/codification_pipeline.md`, "Rule changes during a run"). The trial's list, all ruled, is
`runs/archive/codification_trial100/compare/pending_problems.md`.

1. **Remove the eight trait slots from the facts sheet** (decided by the curator, 2026-12-20; to
   apply in the batch). `fixation`, `attitude_to_own_work`, `warmth`, `mental_state`, `manner`,
   `practical_sense`, `life_outside_work` and `method` move to the practitioners sheet
   (`docs/agent_docs/sheets/practitioners/`), so that they are coded once. Facts coders filled them
   for about 5% of scientists in the trial. Touches `facts.md`, `facts_format.md`, the fact
   validator and `code/codings_tables.py` (the `warmth` column of participants).

2. **A doubtful expertise in the facts** (data, not a rule; from the practitioners dry run,
   2026-12-20). *Triptych* (tt20565150): Federico Trujano, Aleida's father, is coded `clinician`,
   `authority`; the practitioners coder found nothing in the enrichment or the dossier to support it.
   To check when *Triptych*'s facts are next revised.

3. **People the judgements' list may lack or misplace** (data; from the practitioners trial,
   2026-12-20): *Mouse* (tt13634792), two mothers who had their fetuses tested; *Heroes* (tt0813715),
   Angela Petrelli, Kaito Nakamura, Thompson and Linderman; *Riverdale*, Charles Smith; *Stargate
   Atlantis* (tt0374455), the original Beckett is listed for "Michael's hybrids", where the Beckett on
   screen is the clone; *Guilty Crown* (tt2122656), Saeko is listed under Part 1 but
   appears only in E20, in Part 2. To check when these works' judgements are next revised.

4. **A warnings step** (decided by the curator, 2026-12-20; to add in the batch). Everything for it
   is here; nothing else needs to be looked up.
   - **Sheet:** `docs/agent_docs/sheets/warnings/warnings.md` and `warnings_format.md` (draft 2). Coded
     from the dossier, the enrichment and the fact coding: each danger the work attaches to genetics,
     as one of 27 warnings of a closed list, or `other` with a general sentence.
   - **Origin and decisions:** the open reading of the 98 trial works and the curator's decisions,
     `runs/codification/warnings/decisions.md`; the list's counts, `runs/codification/warnings/grouping/counts.md`.
   - **Test of draft 1:** `runs/codification/warnings/sheet_test/summary.md` (77% of warnings found by
     both coders); draft 2 has the clarifications from it.
   - **Before the batch:** draft 2's two rules (one chain, one entry; B or D by motive) are confirmed
     by the curator (2026-12-20). Write the prompt (model: `runs/codification/warnings/sheet_test/prompt.md`), a validator
     in `code/` and a `warnings.csv` table in `code/codings_tables.py`; code the 98 trial works with two
     coders and an adjudicator, as the other steps.
   - **After the batch:** a new warning joins the list only when `other` entries show it in many works;
     check which warnings the fact coding already recovers (through `acts`).
