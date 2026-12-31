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

**Applied 2026-12-21** (sheet and format draft 3, the coder prompt, `code/warning_coding.py` with tests, `code/codings_tables.py`,
the pipeline's count of 28): every decision below. The trial's stored `works/codings/*/warnings.json` were corrected to
match: `emphasis` dropped from all 356 entries, D2 to D1 in tt1216520 and tt0289658, `other` to B10 in tt6045840
"Inheritance"; all 98 pass `warning_coding.py check`. Re-run: D1 13 to 15 works, D2 5 to 3, other 6 to 5, B10 1; no
family share moved. Done 2026-12-21 (`runs/codification/b10_search/`): the B10 search of the other trial works added, by the curator's decision, B10 to Stargate Atlantis "Retrovirus" (beside its B5: two harms) and Heroes "Chandra's list" and "Fugitives"; the lures in Heroes "Coyote Sands" and "Shanti virus" are not B10. Earlier note: the B10 search of the other trial works (one agent, or B10 left out of the comparison),
and moving `warnings_trial/adjudicate.py` into `code/` (for the CLI session).

What coders and adjudicators found unclear, most often first:
- `emphasis`: no threshold between "makes a point of" and a danger that fills the plot (alpha 0.67, the lowest field).
  **Decided by the curator (2026-12-21): remove the field**, to apply before batch 2: W1's mention and the row of
  §2 in `warnings.md`, `warnings_format.md`, the prompts, `code/warning_coding.py` (field list), `code/codings_tables.py`
  (column) and their tests. No analysis uses it. Dropped from the trial's stored `warnings.json` too (the values stay in
  `runs/codification/warnings_trial/`); no reviser pass needed.
- W7, one chain, one entry: when the same beings suffer several harms (B3, B4, B5 and A6 in one project; A5 or A7 beside A1).
  **Decided by the curator (2026-12-21): write W7 as coders already apply it**, to apply before batch 2: each different
  kind of harm gives its own entry, even when the sufferers are the same (Manticore's children: soldiers B3, flawed A6,
  property B4); one entry only when a single harm fits two warnings by its means (blood taken to make soldiers is B3,
  not also B6). Matches the trial's coding: no reviser pass.
- `sufferers`: "the largest that fits" against the specific values (made beings who are also test subjects; women made to bear children).
  **Decided by the curator (2026-12-21): altered people are `made_beings`**, to apply before batch 2: anyone made or
  genetically altered by people is `made_beings`, even when experimented on; `subjects` is for people tested, treated
  or used without being changed, and for women made to bear children. To compare the batches, `made_beings` and
  `subjects` are merged in both (the trial settled them both ways: Vonotek in *Painkiller Jane* `subjects`, the uncle
  in *The Addams Family 2* `made_beings`); no reviser pass.
- `weight`: against the unit or against the whole series (the adjudicators used the unit).
  **Decided by the curator (2026-12-21): judge against the storyline** (the unit) in a series coded in units; a film or
  a series without units as a whole. Matches the trial's settled warnings: no reviser pass.
- A3 or A4 for a released germ that strikes only carriers of a gene (settled as A4).
  **Decided by the curator (2026-12-21): A4 only, the more specific warning**, to apply before batch 2 (§3 of
  `warnings.md`): a germ or weapon aimed at the carriers of a gene is A4, not also A3. Matches the trial: no reviser pass.
- D2 for neighbours who shun a child, or a parent who wants a child's gene removed without rejecting the child.
  **Decided by the curator (2026-12-21): D2 is rejection by the family or relatives only**, to apply before batch 2
  (§3 of `warnings.md`); rejection by neighbours, strangers or society, from shunning to violence, is D1. Two trial
  entries move from D2 to D1, corrected directly: the neighbours in *Womb* (tt1216520) and the protesters at the
  couple's home (tt0289658).
  **Decided by the curator (2026-12-21): a new warning, B10, "Genetics will be used to make people normal by removing
  what makes them who they are"** (a "cure" pressed or forced on a natural or made difference that is not an illness:
  *Black Lightning*, "Inheritance"; the mutant cure of the *X-Men* films), to apply before batch 2 (§4 list and §3,
  against D2: a relative who rejects the child is D2, one who wants the child "fixed" is B10). The curator prefers a
  better coding to an exact comparison: the trial's warnings need a targeted reviser pass for B10 only (works with
  such a cure; the one trial "other" entry of this kind becomes B10), or the comparison leaves B10 out.
- C4: how serious a family quarrel over a test or a donor must be.
  **Decided by the curator (2026-12-21):** C4 counts when the genetic act or test leaves a family tie broken or confused
  in a way the story follows (someone disowned or leaving home, kept from knowing their kin, or not knowing what they
  are to each other); a quarrel that blows over in the scene does not. A guide for the coder's judgement in each case,
  not a mechanical test (W10: a doubt when unsure). To apply before batch 2 (§3 of `warnings.md`); no reviser pass.
- The prompt: say what to read of a long series' episode dossiers, and that a series without units needs none.
- The adjudication now works on a file of cases and a merge script (`warnings_trial/adjudicate.py`, about 60,000 tokens an
  adjudicator): move it into `code/` with tests before batch 2.

## Code and checks, before the next batch (from step 3, 2026-12-20)

- `code/validate_coding.py` does not check `placed_after`: it must name 0 or an earlier action.
- The value of a `changes` record on a list field is written in three ways (`["human", "animal"]`,
  `human, animal`, `human`): say one way in the format and check it.
- `participants.csv` gives the origin at the start only, so beings altered in the story count as `natural` there:
  add a column for the change. **Done 2026-12-22:** `origin_end`, `origin_changed_at`.
- Origins to check in the codings: *Godzilla vs. King Ghidorah* (Godzilla is `altered` from the start, though
  radiation changes him in action 5) and *Heroes* (Sylar is altered in action 36 with no `changes` record). **Checked 2026-12-22:** both now `natural` with a change to `altered` (after 5 and 36).
- Coders often leave out the destruction of the laboratory or the project (about half of the stories that have
  it), though the sheet asks for it as its own `halt`: say it in the prompt. **Applied 2026-12-21** (facts prompt, step 2).

## Storylines (curator, 2026-12-21)

**Applied 2026-12-21** to the wording: `facts.md` §2 (rows "storylines" and "settled split") and the facts prompt (the
settled storylines are the units; the `halt` line of "Code and checks"). Not done, for the CLI session: the split step
itself (prompts for the two splitters and the adjudicator, a stage in `code/codify.py`, the settled list in the facts,
conflicts, judgements, practitioners and warnings prompts, and its place in `docs/codification_pipeline.md`).

- **The storyline is the unit of the analyses** (a film, an episode or an unsplit series is one storyline; a
  series coded in units has one per unit). Decided for the analysis phase only; the coding already works per
  storyline. Every storyline of every drawn work is coded, as now.
- **The split of a series into storylines is agreed before the rest of the coding** (decided; how is still open).
  Trial evidence, three series whose facts were coded twice: *Stargate Atlantis* 8 and 8 units, identical;
  *Clone High* the same two arcs, but a different stand-alone episode (GESH against Homecoming); *Painkiller Jane*
  the same four units, one coder adding a fifth that groups the "Neuro-of-the-week" episodes (against the rule:
  each stand-alone genetic episode is a unit). The rule (`facts.md` §2) has no threshold for a stand-alone
  episode and does not say when a long arc is split or two arcs merged. To settle with the curator, one at a time.
- **Decided by the curator (2026-12-21), the split step:** after enrichment, two agents split each series into
  storylines blind, from the enrichment's table of genetic stories; a script compares; an independent agent (not the
  curator) settles the differences. Every later coder gets the settled list. Films and episodes are one storyline.
- **Decided by the curator (2026-12-21), stand-alone episodes:** an episode is a storyline of its own when a genetic
  act or claim drives its plot (without it the episode tells another story); a scene or a line is not enough. Similar
  stand-alone episodes are never grouped. But a story that continues across several episodes is one storyline, all
  its episodes in it: the canonical case is *The X-Files*, whose mythology episodes are one storyline and each
  stand-alone monster episode with a genetic plot its own.
- **Decided by the curator (2026-12-21), where a storyline ends:** a storyline continues while its central conflict
  does (the same beings, project or threat, the same struggle unsettled); when that conflict ends and a new one starts,
  it is a new storyline, even with the same characters. *The X-Files* mythology is one storyline; *Heroes* keeps its
  six (one threat per season); in *Dark Angel* the project hunting its escapees and the breeding cult are two.

## From the batch-2 fresh check (2026-12-21)

- **Facts, trait of a concealed or revealed origin.** Cordon (facts coder d02-c2): the cover-up and the reveal that the virus is lab-made have no trait value for "where it came from"; the coder used `identity` and proposes a value `origin`. Facts coder b02-c1, independently, used `not_stated` for the same actions: the two coders disagree only because the list lacks the value. **Decided by the curator (2026-12-22):** new trait value `origin`, only on discover, reveal and conceal; in `facts.md` and `validate_coding.py`. The pilot and batch 2 keep their codes until a later revision.
- **Enrichment, episode dossiers when the genetic premise is only backstory.** Cordon (enrich-b02-c1): "the premise is genetic, so every episode gets a dossier" gave 20 episode dossiers, of which 4 (1.2, 1.3, 1.10, 2.10) carry genetics; both splitters read the series as one storyline. Decided by the curator (2026-12-21): when the genetics is only backstory, dossiers for the episodes with genetic content plus the first and last of each arc; written into `enrich_dossiers.md`.
- **Scope checkers and episode dialogue.** The scope prompt lists dialogue through `code/enrich_context.py`, which shows only whether an episode has dialogue, not its path; episodes only in the corpus zip were unread (Cordon 2.4, 2.5, 2.6, 2.9; extracted by the session). Before the main run's scope check, extract the episode dialogue of the series (`code/subtitle_corpus.py get`).
- **Prompts without the driver's check.** The conflicts and judgements coders are told to check their references with a script of their own; the driver's check (`uv run code/codify.py check --run {RUN} --stage <stage> --agent {AGENT}`) is not in their prompts, so they do not run the validator. Add it before the main run.
- **Practitioners list.** Cordon (practitioners-b02-c2): Degelin of TradiPharma, who arranges the cure from Tyl's blood, is not on the list (the list comes from the judgements' scientists). Check against the judgements sheet's "Also judged" before the main run. **Checked 2026-12-22:** the settled facts fold Degelin, Singh and the spokeswoman into the participant TradiPharma (TP), a practitioner (creator_and_deployer); nothing lost but Degelin by name.

- (batch-2 main scope, curator 2026-12-21) DS9 "The Quickening": the curator first ruled it out, then confirmed
  that a weaponised pathogen counts as genetics even when the episode never frames it as genetic; settled
  as genetics, relevant. The sheet's rule stands. Also: Tamala 2010 and Medical Investigation "Progeny" ruled
  out, Greystoke nurture, and Class of Nuke 'Em High 3 nature vs nurture (twins reared apart, even as parody).

## From the batch-2 feedback review (2026-12-22)

Digests of all agents' feedback: `runs/codification/batch2/feedback_review/` (scope_enrich_split, facts_tags,
conflicts, judgements, practitioners_warnings). Decided so far:
- **Judgements carry-over** (curator 2026-12-22): a pole cites only what it stands for (conflicts sheet
  `pole_cites`); an act, relation or abstract cited on both poles of a decided MT carries nothing and is judged
  from the facts (judgements §4; `derive_common.carried_value`, tested); a celebrated compromise's act →
  `endorsed` (§5). Batch 2 keeps its values; re-deriving batch 2 would now report carried_value mismatches
  where both poles cite an element. Borderline left: Platinum Data's DNA registry (`contested`).
- **Practitioners disagreements** now list differing `changes` (`practitioners.list_disagreements`); in batch 2
  the adjudicators settled all 14 works with change differences (13 recorded, The Quickening by the capacity
  decision). The agreement statistics still leave changes out.
- Subtitle files: the enrichers' match verdicts are not written back to `opus_meta.json` (all 572 `pending`);
  The Quickening and Resident Evil: Afterlife hold other titles' dialogue (not used in any coding).
- **Made germs** (curator 2026-12-22): a germ the story calls developed is made; a natural germ researchers develop as a weapon counts as made too. Written into `facts.md` (biological agent row). The two *Pandemic* coders (b09 genetic, d02 not, 14 actions) split on this; the settled coding is b09's.
- **Cures against made germs** (curator 2026-12-22): judged by themselves, ordinary medicine unless the story makes the cure genetic; in `facts.md`.
- **Scope, central vs relevant** and **eugenics definition** (curator 2026-12-22): written into `evaluate_titles.md` (Relevance; groups table) and `scope_check.md`.
- **Nature vs nurture** (curator 2026-12-22): inherited identity counts; "choice, not blood" sides with nurture; in `evaluate_titles.md`.
- **Machine-made doubles** (curator 2026-12-22): a clone like any other; no special rule, coders judge (Infinity Pool stays a mention). General: the curator does not want the sheets to list special cases; only recurrent problems get wording.
- **Practitioners capacity** (curator 2026-12-22): what genetic work is, and doer-and-orderer → `scientist`; in `practitioners.md`.
- **Practitioners organisation** (curator 2026-12-22): heads/independent/coerced clarified; `not_applicable` allowed for capacity `other` on organisation, attitude_to_own_work, overreach (sheet, format, `practitioners.py`, tested).
- **Remorse and redemption** (curator 2026-12-22): need the person shown after the harm; silence → `not_shown` for both; harm on their orders counts; in `practitioners.md`.
- **Practitioners endings** (curator 2026-12-22): mixed fates read by what follows from their deeds; sources stopping early → `not_shown`; in `practitioners.md`.
- **Warnings pairs** (curator 2026-12-22): five frequent pairs written into `warnings.md` §3.
- **Conflicts K7** (curator 2026-12-22): ordered test for splitting a wrong; scenes alone no longer split; in `B/conflicts.md`.
- **Conflicts MV outcome** (curator 2026-12-22): ordered rule, "also impunity" dropped; no new value; in `B/conflicts.md`.
- **Conflicts citations** (curator 2026-12-22): citation minimum in `B/conflicts.md`; the adjudicator merges citation-only differences without a record (`conflicts_adjudicator.md`).
- **Judgements, will-less antagonists** (curator 2026-12-22): `unmarked`, the maker or releaser judged in its place; in `B/judgements.md` §6.
- **Judgements directions** (curator 2026-12-22): the coded purpose decides between D5/D5b/D6; in `B/judgements.md` D5.
- **Judgements `expertise`** (session, 2026-12-22, mechanical): the format now asks for the fact coding's list, copied (44 coders hesitated); nothing checks the type and `codings_tables.cell` joins lists.
- **Splits, shared episodes** (curator 2026-12-22): an episode may be in two storylines; `storylines.py` (tested), `split.md`, `facts.md` §2.
- **Splits, seasons** (curator 2026-12-22): a season break, new villain or new aim does not split while the same threat is unsettled; `facts.md` §2.
- **Facts S8** (curator 2026-12-22): about 15 actions per season for a storyline over several seasons.
- **Facts, gene-changing experiments** (curator 2026-12-22): two actions, `use` and `modify`; `facts.md` hard cases.
- **Facts, releases** (curator 2026-12-22): a made germ's release genetic (`biologic`), a made creature's not; `facts.md` hard cases.
- **Tags** (curator 2026-12-22): escape, human_experimentation, made germs and mutation-plus-breeding clarified in `B/tags.md`.
- **Settled by the session as clear readings** (curator's instruction, 2026-12-22; marked [R 2026-12-22] in the sheets):
  judgements J4 (asked before J2; one kind act is not redemption), `contested` vs `unmarked`, `weighs_people_first`,
  fates (who gets one, entries named); practitioners `overreach`, `attitude_to_own_work`, `mental_state` (scenes over a
  label, P5), `fixation` (unrelated → `not_shown`), `works_with`; warnings `how`, `sufferers`, `framing`, A7 makers,
  A2 vs A3, entries in long serials; conflicts "playing God" lines, `claimed_good`, victims and violators, K5 granting.
- **Tag rules on infections** (known, trial item 16): not a clean code fix (hits also come from `by_heredity` actions
  and debatable Charité cases); left to the tag adjudicator (batch 2: rule kept 25 times, tagger 153).
- **Portrayal** (curator 2026-12-22): a cure repairing the same practice's harm, or a side use with no result, does not make it `mixed`; `B/judgements.md` §10. Batch 2 kept (The Fly II, Tekken may be affected in a revision).
- **AC-H1** (curator 2026-12-22): only for someone the work treats as a person, made monsters included (Stitch); a creature not treated as a person, or how a power was made, opens no entry. `B/conflicts.md`. Batch 2 kept; check its AC-H1 entries for monsters and powers before the what_makes_us analysis.
- **AC-H1, restated** (curator 2026-12-22, later the same day): made or inherited does not matter; what counts is whether the story deals with what made the person who they are and takes a stance (Stitch, made: an entry; Paul in *Dune*, bred for a destiny: an entry; Khan: an entry). A power's origin used only as premise, stated and never at issue, opens no entry, made or inherited. Replaces the clause "how a power was made is the premise". `B/conflicts.md` AC-H1 row reworded. The targeted revision's 110 AC places are re-judged against it (`runs/codification/revision_1222/ac_rejudge/`) before settling. Then (curator, same day): a eugenic programme the story deals with is an entry on nature even about future people (*The Very Idea*, *Picnic on the Grass*: kept); a passing line no scene takes up is no entry (*Tekken*, *Origin*: removed).
- **NV source `made`** (curator 2026-12-22): a made threat with no maker shown; `B/conflicts.md`. No code reads NV `source` yet.
- **Warnings, rescue harm** (curator 2026-12-22): a harm the work presents as a rescue is not entered (W6b). Batch 2 kept (Daleks tt0562872 and others may hold such entries).
- **Nature-nurture works get facts and conflicts** (curator 2026-12-22): the `tags_only` track (nature versus nurture only, decision 32) now also runs the facts and conflicts stages, for its AC-H1 answer (what makes us); still no judgements, practitioners, warnings or portrayal. `code/codify.py` (STAGES, settle). Batch 2's five such works, coded with tags only, are coded in `runs/codification/nn_batch2/`. The pilot coded its six through conflicts already.

## From batch 3 (2026-12-23)

- **Mislabelled subtitle file.** `tt0708447` (*Star Trek* "Space Seed", not in this batch): the corpus dialogue is another episode's
  (Khan is never named). Do not quote it.
- **Khan** (curator 2026-12-23): eugenics wherever he appears, since he was created to improve the human being; the rule's example stands as written.
- **Primal Rage** (curator 2026-12-23): genetics, although the film blames a synthetic protein: from its makers' perspective it is genetics.
- **Facts, consent of someone changed by a germ, a bite or an accident.** The two coders of the double-coded works split between
  `no_one` and `unaware` (sometimes `not_applicable`) when no person acts on the patient (*Primal Rage*, *Prophecy*, *The Amazing Spider-Man*,
  *The Cassandra Crossing*); they also split between `not_stated` and `overridden` or `coerced` in *Sanctuary*. Agreement on the consent of
  the main acts: alpha 0.64 (94 cells, 19 works), against 0.86 to 0.90 in batch 2 (47 cells, 14 works); 0.69 with the first confusion
  merged. The other facts agree as in batch 2 or better, but for `social_axis` (0.57 against 0.90; 16 of 19 works agree). Figures:
  `runs/codification/batch3/compare_double.py`. The rule to clarify, after the batch: facts.md §5.6. Open.

## From batch 6 (2026-12-24)

- **Facts, a change of `narrative_role` in a series coded in units.** Both coders of *Utopia* wrote its value as `[{"unit", "value"}]`, as the
  trait itself is written, and `codify.py check` lets it through, but `derive_common.narrative_roles` fails on it (a list in a set). The
  session changed the two values to the plain `antagonist` (`facts-b28-c1`, `facts-d08-c2`). After the batches: say it in
  `facts_format.md` and make the check refuse it.
- **Judgements sheet, §3 against §4 (batch 6, 24 Dec):** the reviser of the derivation errors reports that the two sections disagree on whether
  the acts and relations a WK entry cites carry a value; it caused three of the four errors of the batch (*ReGenesis*, *Grain*). Not checked
  against the sheet yet. Report: `batch6/main/revise/rev-r1-b01/feedback.md`.

## From the medical works (2026-12-27)

- **Beings made from dead bodies** (curator 2026-12-26, decision 15 of `runs/medical/decisions.md`): using corpses is not genetics, unless the story puts it in genetic
  terms. The shared sheets are corrected (`runs/shared/sheets/CHANGES.md` section 7); the genetics sheets still say the opposite. To change before the next genetics batch:
  `docs/agent_docs/sheets/facts.md` (row `technique`: "bodies from corpses" as an example of `none`; such a `create` gets `not_applicable`), the example of *Flesh for
  Frankenstein* in `sheets/B/judgements_appendix_directions.md`, and `docs/theory/` 2_facts.md (the same example) and 3_judgements.md. Open.
  No settled coding needs redoing. Checked on 2026-12-27 in `works/codings/`: the beings of origin `assembled`, the acts with technique `none`, and the acts of making or
  changing that mention the dead. The nearest cases: *Ben 10* (the revived mammoth: the story's machine works on genes and cells, so genetic) and *Godzilla vs. King
  Ghidorah* (the cyborg made from the monster's remains: technique `none`, but judged as machine engineering, direction 0, so it counts for nothing).

## From the pilot on made beings (2026-12-28)

- **Warnings, weapon and property (B3 and B4)** (curator, 2026-12-28; to apply before the next batch). Being made as a weapon and being treated as property are
  independent and can coexist. Enter both when the evidence supports both: (a) the being is made or changed as a weapon or soldier; (b) it is treated as property, as a
  disposable resource, or as something whose existence is entirely at the disposal of somebody else (owned, sold, claimed, kept as stock, ordered destroyed when no longer
  wanted). Being commanded as a soldier is not enough for ownership. Do not infer ownership from the purpose it was made for; do not leave B4 out because B3 is
  entered. Goes in `docs/agent_docs/sheets/warnings/warnings.md` §3 (a pair "B3, B4", and the pair "B4, B5", which now decides by purpose: "B4 when the beings were made
  in order to be used") and in the shared sheets. Effect on nine works and two open questions (one harm under two warnings; beings made for another reason and owned later):
  `runs/being_pilot/weapon_or_property.md`. Open: whether settled works are recoded.
- **Ownership, appropriation, control** (curator, 2026-12-28; with the rule above). Two warnings for one being need evidence of **two distinct violations**, not one harm seen twice.
  *Ownership*: treated as property, somebody claims to possess, transfer, exploit or dispose of it (B4). *Appropriation*: something that belongs to the being is taken or used without
  its authorisation: its body, organs, genetic material, capacities (B6). *Control*: its agency is overridden or restricted (no warning of its own; the conflict MV-freedom).
  They can coexist and none implies another. A bodily takeover is appropriation and loss of autonomy; ownership only when a claim of possession or disposal is shown. No new categories
  if the present ones hold these.
- **Ownership after the making** (curator, 2026-12-28): B4 counts whatever the being was made for, also when it is claimed later or by somebody who did not make it. This replaces "made in order to
  be used" in the pair "B4, B5". Creator and owner may be different agents; the acts of the facts say who.
- **Warnings, the word "people" in B4** (curator, 2026-12-28): kept. The pilot does not show that "living beings" codes better; nor does it show that the word has no
  effect, since both trial sheets offered `animal` as a victim (`runs/being_pilot/README.md` §5).

## From the psychiatrists' works (2026-12-29)

Raised by the coders of `runs/shared/run_r`, none ruled; examples, counts and the lesser ones are in `runs/shared/run_r/doubts.md`.

1. **Facts:** how much of a crime plot belongs to the psychiatric story when a therapy only starts it or shares its people.
2. **Warnings:** no shared sentence for someone declared mad to be silenced, for a dangerous patient misjudged or released, or for harm to those who treat.
3. **Warnings:** consent "never stated" for people locked up, which read literally takes out forced treatment.
4. **Conflicts, AC-H1:** whether a mental illness is `nature`, and whether "ill, so not responsible" is an account of what someone is.
5. **Scope and facts:** a psychiatrist who experiments on patients: `psychiatric` alone, or research too.
6. **Scope:** "therapist" with no profession stated. The curator keeps such works out of both lists; the sheet puts them in psychology.
7. **Derived tag `dystopia`:** its rule fires on ordinary commitment; the adjudicators overruled it in all 25 cases.

## From the psychologists' works (2026-12-30)

Raised by the coders of `runs/shared/run_u`, none ruled; examples, counts and the lesser ones are in `runs/shared/run_u/doubts.md`. The problems of the psychiatrists' works came up again.

1. **Warnings:** no sentence for controlling people's minds or using psychology as a weapon; the existing ones name genetics.
2. **Warnings:** what counts as a serious harm when somebody is deceived and not injured.
3. **Judgements:** arguing against bad practice scores as if it were against the field; so does a criminal practitioner, for some coders and not for others.
4. **Judgements:** which elements to list beyond the minimum, and what the "main act" of a field is.
5. **Judgements sheet:** J3 says that `no_ending` carries nothing, §4 carries `condemned` for a violation.
6. **Practitioners:** `method` does not suit therapists, `balanced` has no definition, and `capacity` is unclear for lay helpers.
7. **Derived tags** `nature_nurture`, `human_experimentation` and `dystopia`: the adjudicators overruled the rule every time (6, 5 and 4).
8. **Program:** `code/webget.py` is said to fail on addresses with letters outside ASCII (not tested).
