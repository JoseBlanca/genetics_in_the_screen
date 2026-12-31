# R002: common-rule validation. Design, fixed before any coding

2026-12-29. Kept away from the coders. The question: how much of the distance between genetics and the other fields comes from the rules our sheets gave the coders?

## Sample (`sample.csv`, drawn by `draw.py`, seed 20261230)

- **100 works, 120 units.** A unit is one work and one field.
- **Field samples: 16 works for each of five fields**, a simple random draw from the works behind each bar of the proposed figure: natural history, clinical medicine, medical research, psychiatry, genetics (as a whole).
- **Pairs: 20 works coded for both clinical medicine and genetics**, drawn at random from the 63 of `within_pairs.csv` that are not in a field sample. They are enriched, so they never enter the field estimates.
- Drawn without reading any portrayal: `draw.py` reads only identifiers, prominence, weight, medium, year, genre and source, and records them with the trial status.
- **The five fields are my reading** of "five fields" in the approval: those named in priorities 3 and 4 of R001. Applied knowledge of nature is left out, and so is psychology, still being coded.
- **Excluded:** works that cannot be found with a portrayal in the settled data (they are not behind a bar). From the pairs: works in a field sample, and works of a trial run (there are none). In the genetics sample, works of the 100-work trial of v1 are eligible, because they are behind the published bar; they are marked, and the result is repeated without them.

## Evidence, the same as the first time

Each packet holds the dossier and the enrichment the first coders read, and the settled list of acts. Taken out: every judgement, portrayal, conflict entry and tag, and the slots that only one of the two act formats has. The packet names the acts that belong to the field, so the limits of the field do not move.

## Two sheets

- **A, the common rule** (`sheet_a.md`): one text for every field. All harm that comes from the activity counts, whatever the intention and whether or not anybody is blamed; so does every benefit; acting on somebody against their will counts against, unless the work presents it as right; `mixed` when the smaller side is at least about a third.
- **A2, the lenient common rule**: the second value of the same sheet, leaving out the harm that the work blames on nobody.
- **B, the original rules** (`sheet_b.md`): the portrayal paragraph and the tables of the two original sheets, genetics from its own, the rest from the shared one. Traces, film titles and the rows on applied nature are removed. It leaves out the element-by-element judgements and the conflict entries that the first coders also had.
- B is used on 8 of the 16 works of each field sample (40 units, drawn at random).

## Coding

- Opus, headless, blind, two coders per unit, a third reader when either value differs. Different coders for A and B. Units of several fields in random order in each batch; no coder has both units of a paired work, so the two fields are judged apart.
- The coders are not told of earlier values, of any comparison between fields, of pairs or of the question. They do see the project's CLAUDE.md, which names the project but no result.
- **Pilot:** 8 units outside the sample, both sheets. After it the sheets may be made clearer; no rule changes sense after the main round starts.

## Analysis, fixed now

1. **Transitions** for the same units: settled value against A, A2 and, on the 40, B.
2. **Main figure: the change in the share negative** (A minus settled) by field, and the change in the distance genetics minus each field. Estimate for each full field: its settled share plus the mean change in its sample. Intervals: 95% bootstrap over works (10,000, seed 20261232), fields apart. With no change at all in a field the bootstrap has no width, so the counts are always shown. The same for the share positive.
3. **Rule or coder?** On the 40 units: settled against B is the noise of judging again with a leaner procedure; B against A, by different coders with the same evidence, is the rule. Agreement of the two coders within each sheet beside it.
4. **Pairs:** cross-tab of medicine and genetics under the settled values, A and A2; how many are better for each side. Repeated for works with and without shared acts.
5. **Sensitivity:** each first coder alone; without the works coded in a trial; central works only when there are enough.
6. **The 63-work comparison** is audited apart, with existing data only: by source, trial status, shared acts and prominence.

**What would count as what.** If the distance under A is near the settled one, the rules do not explain it. If it shrinks clearly under both A and A2, they explain that part. If it shrinks under A but not A2, the answer depends on whether unblamed harm should count, which is a choice of method for Jose.

**Limits known in advance.** 16 works per field give wide intervals. All coders are the same model. The dossiers were gathered with instructions that differ by field. Genetics is judged on whole series, other fields often on episodes.

## Cost

Approved: about 9 million tokens. Expected: 7 to 8.5 million. The run stops for a decision if it would pass 10.

## Amendments

- **2026-12-29, before the main round.** One of the 20 pairs, *The Last Chance* (tt3570210), was also in v1's 100-work trial for genetics. The pair uses its later coding, by other coders (`run_i`), so it stays; `sample.csv` says "no" for the coding, and the audit of the 63 marks the work.
- **2026-12-29, before the main round.** `analyse.py` and its tests were written before any answer of the main round existed.
- **2026-12-29, after the pilot, before the main round.** Pilot: 8 units, both sheets, the two coders gave the same values in all 8 (`pilot/compare.csv`). Sheet A was made clearer in five places, for every field alike: harm done to practitioners by others; good against bad practice; a single practitioner; what counts as a notable benefit; `against_will` is about people. Sheet B was not touched.
- **2026-12-29, 20:15, before any result was computed** (code review). The two tables of settled values are copied to `baseline/`, since another session rewrites them; they were checked to be the same as at the draw. A `cannot_tell` leaves only the comparison it belongs to, not all of them. Harm, benefit and will are marked when the coders differ and no third reader decided. The cross-tab of the pairs and the codes are written to files. In `sample.csv`, `source` for tt0706806 and tt1054832 carries the old wrong label; they come from the list of medical scientists. The draw for genetics leaves out works already drawn for another field.
- **2026-12-29, 20:15, before any result was computed** (code review). The change in points and the change in distance, named above as the main figure, now have their own intervals (`changes.csv`). Unknown values stop the program.

# Second round: more psychiatry (fixed 2026-12-29, 21:10, before its draw and coding)

Jose, 2026-12-29: "let's try that to see what happens". The first round left the distance between psychiatry and genetics open: 24 points by one estimate, 11 by the other.

- **Sample:** 32 more works, a simple random draw from the 76 psychiatric works not yet used (seed 20261235, `draw_psych.py`, no portrayal read). With the first 16, 48 of 93. Half of the 32 are also judged with sheet B.
- **Coding:** as before, with the same frozen sheets, prompts and checks. One difference: every unit is psychiatric, so the coders see one field only. The new 32 are therefore also shown apart from the first 16.
- **Main estimate, fixed now:** the *weighted* one (`posthoc.py`), over the 48. The difference estimator beside it. Distance from genetics with the 16 genetics works of the first round, whose uncertainty stays.
- **Rule or coder:** on the 8 + 16 works with both sheets, how many become negative with the common rule and not with the original one, and the reverse.
- **What would count as what:** more negative works under A than under B in the same works means that the rule moves psychiatry. More negative under A than originally, but not more than under B, means judging again does.
- Expected cost: about 2.6 million tokens.

# Human reading (fixed 2026-12-29, before any answer)

Approved by Jose, 2026-12-29. Form: `../human/reading_form.html`; key: `human_key.json`; made by `build_human.py` (seed 20261237).

- **Cases:** 20 of the 80 field-sample units, 4 per field, drawn at random among works not named in the reports. The reader has the same files, acts and common rule as the coders.
- **Main comparison:** the human value against the settled common-rule value: agreement in four values and in negative or not, with exact 95% intervals. Beside it, human against each coder, coder against coder on the same 20, and human against the original value.
- **Read by hand:** every disagreement, and whether it goes one way in genetics and the other way elsewhere. With 4 works per field this can only be described, not tested.
- **The human is not the truth.** A difference may come from the rule, missed evidence, or a real difference of reading.
- **What it cannot show:** whether the files tell the works faithfully. If the reader is Jose, who knows the question and the totals, the blindness is partial, and the report says so.
- Cases done are used even if not all are finished.

# Joint account of psychiatry with the R001 session (agreed 2026-12-29)

Its sheet (`runs/psychiatry_split/`) counts unblamed harm, as sheet A does, but does not say that acting against somebody's will counts against psychiatry. A difference between its values and ours may come from that rule, so the comparison is shown apart for the works where `against_will` is `counts_against`. Neither session reads the other's answers before both are settled. The works of the human form are kept out of its pilot.

**Two more differences for the comparison (reported by the R001 session, 2026-12-29, as Jose's decisions of that day):** in its sheet steady ridicule is negative even when nobody is hurt, and a psychiatrist's use of a patient's trust for a crime of their own counts even where the first list of acts missed it. Sheet A says neither, and takes the list of acts as given. Works that differ are read for these two reasons, and for acting against somebody's will, before anything else is concluded.

**Postponed (Jose, 2026-12-29, night, through the R001 session).** The human reading is not being done for now. Nothing in its plan changes. The joint account says that no person has checked the portrayals.
