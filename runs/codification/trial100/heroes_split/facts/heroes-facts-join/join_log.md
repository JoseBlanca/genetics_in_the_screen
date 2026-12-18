# Join log, heroes-facts-join (tt0813715, *Heroes*)

Script: `scratch/join.py` (mechanical merge, with the hand decisions written into its tables); order map old→new in `scratch/order_map.json`. Validator: `uv run code/validate_coding.py facts runs/codification/trial100/heroes_split/facts/heroes-facts-join --fill` → 0 errors, 0 warnings, 0 filled.

Header: coder `heroes-facts-join`; `central_conflict` is part A's whole-series sentence, unchanged; six units in story order, each with its part's `central_conflict` unchanged. Context was identical in the three parts and is kept as it is. `coding_basis` is `complete`, because no part called its storylines thin.

## Counts per unit, before → after

| Unit | Part | Actions | Participants listing the unit |
|---|---|---|---|
| Chandra's list | A | 56 → 56 | 37 → 37 |
| Shanti virus | B | 36 → 36 | 28 → 28 |
| The formula | B | 36 → 36 | 34 → 34 |
| Coyote Sands | C | 19 → 19 | 19 → 19 |
| Fugitives | C | 24 → 24 | 21 → 21 |
| Redemption | C | 18 → 18 | 21 → 21 |
| **Whole file** | | 189 → 189 | 131 records → 105 participants |

Relations: 71 → 55, after merging 16 duplicates. Doubts: 54 from the parts plus 56 from the join, 110 in all. Amendments: 9 (A 3, B 4, C 2), each marked `(part X)` in `problem`. Proposals: none in any part.

Every action, participant and relation of each part is in the file. The script checks this: every old order maps to exactly one new order, and every part's participant ids and relation keys are found in the output.

## Story-world order (new ← old)

| New | Old | What |
|---|---|---|
| 1-12 | C 2001-2012 | 1961 Coyote Sands; Joseph's concealment from Samuel, which runs from the release onwards |
| 13 | B 1037 | Zimmerman alters the infant Nathan |
| 14 | B 1001 | the virus kills Shanti (1974) |
| 15 | A 1 | Chandra finds Shanti's "genetic anomaly" |
| 16-17 | B 1002-1003 | Mohinder conceived for Shanti; Chandra's cure comes "months too late" |
| 18 | C 2013 | Sylar given as a baby to Martin |
| 19-23 | B 1004-1008 | 1977, strain 138 |
| 24-25 | B 1038-1039 | the triplets altered; the formula divided |
| 26-28 | A 5-7 | Chandra's years of research, his book, his refusal of young Mohinder |
| 29-30 | A 3-4 | Claire born; adopted by Bennet |
| 31 | A 2 | the Company's study of people with abilities (Claude's "vivisection") |
| 32 | A 8 | the glasses talk, three years before |
| 33 | C 2014 | the Company tests Jeremy (undated) |
| 34-81 | A 9-56 | Chandra's list (Gabriel's tests on), including the S1E20 future, which stays last as part A placed it |
| 82-109 | B 1009-1036 | Shanti virus, present |
| 110-142 | B 1040-1072 | The formula, present; the 1991 time-travel scenes stay where part B put them |
| 143-189 | C 2015-2061 | Coyote Sands present, Fugitives and Redemption, in part C's interleaved order |

All `caused_by`, `story_end[].action`, `changes[].after`, `because_of` and outcome `after` references are renumbered. No `caused_by` points forward. Order numbers in the text of the parts' doubts are renumbered too (written "action N").

## Participants merged (shared ids)

CS, MS, SY, CO, CB, PP, NP, AP and HU appear in all three parts. SH, KN and AR appear in A and B. NB, US and PA appear in A and C. DM and HI appear in B and C. No part used a new id for a participant that another part already had, so no id was rewritten.

For each merged participant: `units` is the union, in unit order. `narrative_role`, `story_end`, `changes` and `evidence` are concatenated, with duplicate evidence quotes dropped. `trait_basis` is the union, limited to the portrayal traits that are filled.

General rule for the other slots: where the parts agree, the value is kept. Where one part states a value and the others say `not_stated`, the stated value is kept, because silence is not a disagreement. The exceptions are Mohinder's `fixation` and `life_outside_work`, which are below.

## Value conflicts and how they were settled (each has a `doubts` entry, "join, …")

**Fixed traits: one value was chosen, the best evidenced.**
- **CS `expertise`**: scientist, clinician and authority (part C; he runs the 1961 camp and tests and injects people). Parts A and B had scientist only.
- **MS `expertise`**: scientist and clinician (part B; his antibody cures). Parts A and C had scientist only.
- **SY `expertise`**: lay (parts A and C). Part B had not_applicable.
- **SY `variant_origin`**: inherited (part C; Samson has the same power). Part A had induced (the abilities he adds), part B not_stated.
- **NB `expertise`**: operative and investigator (part C). Part A had operative.
- **CO `expertise`**: authority, operative and scientist (parts A and B). Its scientist slots are not_applicable, as for an organisation in parts B and C (part A had not_stated). The name is part C's, which covers the reformed Company.
- **CB `variant_origin`**: inherited (part A, transmitted by Meredith and Nathan).
- **PP `expertise`**: clinician (part C). The series dossier calls him "a hospice nurse", so it holds from season one. Parts A and B had lay. PP `variant_origin` is inherited, and part B's change to induced after his own injection is kept.
- **NP `origin`**: engineered (part B: the Company's programme altered him as an infant, and part B codes the triplets of the same programme as engineered). Parts A and C had natural.
- **NP `variant_origin`**: induced (parts B and C). Part A had inherited.
- **NP `expertise`**: authority (parts B and C). Part A had legal.
- **NP `knows_origin`**: no, with part B's change to yes.
- **AP `expertise`**: authority (part B, a Company founder). Parts A and C had lay.
- **AP `genetic_status`**: trait_variant, with `variant_origin` inherited (parts B and C). Part A had none.
- **AR `expertise`**: authority (part B). Part A had lay.
- **AR `genetic_status`**: trait_variant and disease_variant (part A adds his heritable depression).
- **US `expertise`**: authority and operative (part C). The name joins both parts' names.
- **DM `expertise`**: operative (part B). Part C had lay.
- **MS `knows_origin`**: yes (part B). Doubt: part A's relation evidence says his mother told him of Shanti "for the first time" in season one.

**Changeable traits: the base value is taken from the first appearance in the story world, and later differing values are `changes` entries.**
- **CS** (first appearance 1961, part C). Base `affiliation` is civil_government. It changes to academia after action 11 (the end of 1961; part B), then to independent after action 28 (part A, when he leaves his post for New York). Base `attitude_to_own_work` is doubting (part C), changing to committed after action 11 (part A). Warmth is warm (C), fixation obsessive and life_outside_work sacrificed (A), all filled because no part contradicts them.
- **MS**. Base `affiliation` is academia, and base `attitude` committed (part A); the changes of parts A and B follow. At the start of part C's storylines (after action 142, part B's last) I added changes to affiliation independent, attitude regretful, fixation obsessive and life_outside_work sacrificed. Part C's own changes follow those. I treated fixation and life_outside_work as changes rather than base values because part B shows his portrayal turning, and part C's evidence belongs to Volumes Four and Five. Part C's genetic_status trait_variant and variant_origin induced already follow from part B's changes after action 112, so they were not added again.
- **SY `knows_origin`**: no, with part C's change to yes after action 145.
- **NB `affiliation`**: corporation (part A), changing to civil_government after action 142 (part C's Building 26). Part C's change to not_applicable after action 171 follows.
- **NP `affiliation`**: not_applicable (part A), changing to civil_government after action 81 (parts B and C).
- **CB**. `knows_origin` is no, with part A's change to yes; part C's yes agrees with it. `life_stage` is adolescent, changing to adult after action 142 (part C).
- **AP** (first appearance 1961, part C). Base `life_stage` is adolescent and base `affiliation` not_applicable, with part C's changes to adult and to corporation after action 11. Part A's adult and not_applicable are read as the same storyline seen later.
- **AR `affiliation`**: corporation (part B: a Company founder and head of Pinehearst; he instigates action 13). Part A had not_applicable.
- **DM `affiliation`**: corporation (part B), changing to not_applicable after action 142 (part C, a fugitive).

## Duplicate relations merged (16)

Merged with nothing to settle: CS genetic_parent_of SH (A+B), CS genetic_parent_of MS (A+B+C), KN member_of CO (A+B), AR and AP genetic_parent_of NP and PP (A+B; AP also C), NP genetic_sibling_of PP (A+B), NB rearing_parent_of CB (A+C).

Merged with a `known_at_start` conflict:
- **MS genetic_sibling_of SH**: secret_to_one (part A: "tells him for the first time"). Part B had known.
- **NP genetic_parent_of CB**: secret_to_one (part A, as of the start of the series). Part C had known, which holds for its own storylines.
- **NB member_of CO**: secret_to_others, keeping part A's end after action 64. Part C had known.
- **AP member_of CO**: known (part B). Part C's change "begins after action 11" is added. Part C had not_applicable, but the sheet codes a bond that begins in the story as of its beginning.

## Duplicate actions

None. The parts' episode lists do not overlap: S1E21 is in part B only, and part A left the Molly cure to part B. No event was coded twice.

## Kept apart, with a doubt

- **ID2 and ZR.** ID2 (part A, "their future is written on their DNA") and ZR (part C, "children become what their parents were") are both a mind claim, asserts, mixed, will, built to test. They are the likeliest pair to be one idea under the rule "one tested question, one idea". I did not merge them, because merging would recode the parts.
- **ID1 and ZH, ID3 and ZS.** ID1 (abilities as the next step of evolution) is kept apart from ZH (abilities run in the family), and ID3 (a species to be exterminated) from ZS (a people apart).
- **ZB.** Part C's group of the Coyote Sands boys (young Bob Bishop, Linderman and Deveaux) is kept apart from the individuals BB and XL.
- **US.** One participant covers the 1961 government, Building 26 and the averted future of S1E20, because both parts used the shared id.
