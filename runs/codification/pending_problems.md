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

5. **An origin value for beings people altered** (decided by the curator, 2026-12-20; to apply in the
   batch). `origin` in the facts sheet (§4.1) gains `altered`: the being began as nature made it and a
   person's act changed its body or genome later, on purpose or by accident (whether on purpose is
   coded on the act). `engineered` stays for beings designed from the start; `natural` then means never
   changed by people. Found by the plot analysis (`runs/plots/coding_gaps/`): of 118 beings a person's
   act changes in body or genome, 68 are coded `natural`, `not_applicable`, and the same act gives
   `engineered` to one patient and `natural` to the others (*Painkiller Jane*, tt0866432: Jane and the
   Neuros trial subjects). The curator's reason: a natural mutant and a human creation must never be
   confused, since the project studies what people believe of the scientists who use genetics.
   Touches `facts.md` §4.1, `facts_format.md`, the fact validator and `code/codings_tables.py` if it
   lists the values; the trial codings keep their values until they are revised.

6. **Making a germ is always its own act** (decided by the curator, 2026-12-20; to apply in the batch).
   An exception to S4 ("preparation merges into the act it prepares") in `facts.md`: making a virus or
   other microbe is always coded as its own `create`, with the microbe as `product`, even when it is
   made only to be used at once. Making beings is unchanged. Found by the plot analysis
   (`runs/plots/coding_gaps/`): the making was folded into its use in *Guilty Crown* (tt2122656, the
   enhanced Apocalypse virus inside the injection) and *Stargate Atlantis* (tt0374455, the clone
   Beckett's engineered phage inside the treatment), so no coded act says a germ was made.

7. **A made being that carries out harm on orders is a co-agent** (decided by the curator, 2026-12-20;
   to apply in the batch). An exception to §5.3 of `facts.md` ("a subordinate who only executes
   (henchman, set-on dog) is not coded"): when the one who carries out the act is a made or altered
   being, it is coded as a co-agent beside whoever ordered it. Ordinary henchmen and animals stay
   uncoded. Found by the plot analysis (`runs/plots/coding_gaps/`): *Karate-Robo Zaborgar* (tt1645048,
   the made giant's crushing of the Diet coded on its maker alone) and *Black Lightning* (tt6045840,
   the convict metas' attack coded on those who sent them).

8. **A warning raised after the work began** (decided by the curator, 2026-12-20; to apply in the
   batch). `defies: warning` in `facts.md` §5.5 also covers an objection raised after the work began,
   when the work then goes on; it is marked on the act that continues, and a continuation that would
   merge into the first act (S3) is coded as its own act. This matches the curator's ruling for the
   plot moves (`runs/plots/reading/definitions.md`, warning_ignored). Found by the plot analysis
   (`runs/plots/coding_gaps/`): *Street Fighter* (tt0111301, Dhalsim's protest after the first
   soldier is made) and *Nemesis* (tt14444722, "Salmon": the father's objection, then Kazuo's secret
   continuation).

9. **A trait value for kinship** (decided by the curator, 2026-12-20; to apply in the batch). `trait`
   in `facts.md` §5.4 gains `kinship`: a test or deduction of a family tie (parentage, siblings). The
   neighbouring values are narrowed: `ancestry` is descent from a people, a line or a species;
   `identity` is who someone is (an impostor, a clone). Touches `facts.md`, `facts_format.md`, the fact
   validator and `code/codings_tables.py` if it lists the values. Found by the plot analysis
   (`runs/plots/coding_gaps/`): *The Addams Family 2* (tt11125620, Wednesday's parentage test coded
   `identity`) and *V* (tt1307824, "Hybrid": a scan of a half-alien baby coded `ancestry`).

## Status (2026-12-20, step 1 of `plan_before_batch2.md`)

Applied: items 1, 5, 6, 7, 8 and 9 in `facts.md` (traced `[new: pending N]`), `facts_format.md`,
`facts_notes.md`, the MT appendix of sheet B (regret for the work now read from the dossier),
`code/validate_coding.py` (the eight traits are an error; `altered`, `kinship` listed) and
`code/codings_tables.py` (no `warmth` column). Item 4: prompts `docs/agent_docs/prompts/warnings.md`
and `warnings_adjudicate.md`, `code/warning_coding.py` (list, check, agree), `warnings.csv` and the
works' `n_warning_entries` in `code/codings_tables.py`, and the step in `docs/codification_pipeline.md`.

For step 2 (revising the trial): drop the eight traits from every stored `facts.json`; recode
`origin` for altered beings, germs made inside another act, made beings acting on orders, late
warnings and kinship tests; check the data of items 2 and 3; code the warnings of the 98 works.
For step 3: `code/analysis/plot_moves.py` reads `origin` (`MADE_ORIGINS`) and `trait` (`ancestry`,
`identity`), and needs `altered` and `kinship`.

Found by the code review (2026-12-20): the tag derivation read only `identity` and `ancestry` for DNA
identification; `kinship` added to it in `code/codification/derive_tags.py` (a kin test was
`identity` before item 9). Decided by the curator (2026-12-20), and applied: `altered` beings count as made in the
derivation (`derive_tags.MADE_ORIGINS`, for `engineered_pathogens`; `derive_common.PRODUCT_ORIGINS`,
for a practitioner's `deployer` role). Both lists hold every made origin but `natural`.
Before settling the warnings of step 2: run `code/warning_coding.py check` on the adjudicators'
folders, since `codings_tables.py` reads the stored `warnings.json` without checking it.

Decided by the curator (2026-12-20), and applied to `facts.md` §4.1 and to the store: `altered` is only for altered
genetics. Technological implants that make cyborgs do not count (Dark Angel's Red Series, Khalil in Black Lightning,
Jackal and Hyena in Gargoyles: `natural`). Applied by the same rule, by the session: a forced sex-change operation
(Sexmission), shrinking (Wild, Wild Planet), accelerated growth (two in V), and Lyta in Babylon 5 (one line,
"what the Vorlons did to me", that names no change of her genes).
A being changed back to normal stays `altered` (curator, 2026-12-20; the store already has it so).

## The warnings sheet, for the next batch (from step 2, 2026-12-20; 314 of 380 entries found by both coders)

Not applied; for the curator with the next change of the sheets. What coders and adjudicators found unclear, most often first:
- `emphasis`: no threshold between "makes a point of" and a danger that fills the plot (alpha 0.67, the lowest field).
- W7, one chain, one entry: when the same beings suffer several harms (B3, B4, B5 and A6 in one project; A5 or A7 beside A1).
- `sufferers`: "the largest that fits" against the specific values (made beings who are also test subjects; women made to bear children).
- `weight`: against the unit or against the whole series (the adjudicators used the unit).
- A3 or A4 for a released germ that strikes only carriers of a gene (settled as A4).
- D2 for neighbours who shun a child, or a parent who wants a child's gene removed without rejecting the child.
- C4: how serious a family quarrel over a test or a donor must be.
- The prompt: say what to read of a long series' episode dossiers, and that a series without units needs none.
- The adjudication now works on a file of cases and a merge script (`warnings_trial/adjudicate.py`, about 60,000 tokens an
  adjudicator): move it into `code/` with tests before batch 2.

## Code and checks, before the next batch (from step 3, 2026-12-20)

- `code/validate_coding.py` does not check `placed_after`: it must name 0 or an earlier action.
- The value of a `changes` record on a list field is written in three ways (`["human", "animal"]`,
  `human, animal`, `human`): say one way in the format and check it.
- `participants.csv` gives the origin at the start only, so beings altered in the story count as `natural` there:
  add a column for the change.
- Origins to check in the codings: *Godzilla vs. King Ghidorah* (Godzilla is `altered` from the start, though
  radiation changes him in action 5) and *Heroes* (Sylar is altered in action 36 with no `changes` record).
- Coders often leave out the destruction of the laboratory or the project (about half of the stories that have
  it), though the sheet asks for it as its own `halt`: say it in the prompt.
