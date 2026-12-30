# One pair of sheets for treatments in four fields: result of the pilot

2026-12-30. Plan, fixed before coding: `private/plan.md`. Not for coders. Jose approved a full round later the same day, to be run in another session (`private/full_round_prompt.md`).

**The plan's condition for a full round is not met, narrowly.** Medicine, psychology and genetics pass every criterion; psychiatry fails. The sheets nearly work, and the gaps are known. No person has checked the coding, and all coders are the same language model, so agreement shows that the sheets are read alike, not that the answers are right.

## Result

24 works, 6 per field, two blind coders for the facts and two others for the portrayal. The bar is 80%, in each field; it is Claude's guess, and Jose did not comment on it. Unit: the treatment.

| | Medicine | Psychology | Psychiatry | Genetics |
|---|---|---|---|---|
| Listed by both coders | 20 of 20 | 14 of 17 (82%) | **17 of 23 (74%)** | 13 of 14 |
| Same answer: does it benefit | 19 of 20 | 14 of 14 | 16 of 17 | 12 of 13 |
| Same answer: does it harm | 19 of 20 | 14 of 14 | **13 of 17 (76%)** | 13 of 13 |
| Same answer: who else pays | 20 of 20 | 14 of 14 | 16 of 17 | 13 of 13 |
| Same portrayal | 19 of 20 | 15 of 16 | 18 of 21 (86%) | 11 of 13 (85%) |

Works with nothing coded where both coders find a benefit: 1 of 8 (at most 2 allowed). Passes.

**Psychiatry's two failures are of different kinds** (what follows was seen after the results, so it does not change the verdict):
- *Listing.* In Showdown both coders listed the same two passing treatments, but named the patients in their own words, so the planned rule could not pair them. Paired by hand: 19 of 21 (90%), above the bar. Counting each coder's listings instead of pairs also passes (34 of 40, 85%); the plan's wording allows either reading, and the stricter one is reported.
- *Harm.* Still below with those two added: 15 of 19 (79%), short by one treatment. Three of the four differences are "no harm" against "not told". Asked only whether harm is shown, the coders agree in 18 of 19.

One disagreement moves a share by 5 to 8 points here, so neither the passes nor the failures settle much.

**Below 80% but not criteria:** the patient's stand in psychiatry (71%) and genetics (69%), how familiar the treatment is in psychology (64%), and the portrayal without the cost to others in psychiatry (76%).

## What it says about the R006 comparison

`runs/explore/comparable_care/` derives outcome and payers from acts coded earlier. Against those, with 24 works picked to include harm and nothing coded (so these are no rates):
- **Outcome.** In 14 works both coders match the rule; in 7 they agree with each other against it; in 3 they differ.
- **Who else pays.** In 4 works both coders find somebody who pays where the earlier coding has nobody: 3 of the 6 genetic works (Inherited, The Resurrection of Zachary Wheeler, World War Z) and 1 psychological (The Last Client). No medical work changes that way, though in Forensic both say "unclear". The new sheet is wider (it counts finding and testing the treatment, and crimes to obtain it), so part of this is the definition. The share of genetic cures where "nobody else pays" may therefore be too high in R006.

## What the sheets must settle before any further use

From the coders' feedback:
1. how slight a mention counts as a treatment, and whether medical care in a work of another field counts;
2. "no harm" against "not told", when the patient is simply seen well later;
3. harm done by the carer (abuse, spying, framing the patient) rather than by the treatment;
4. crimes around a treatment, and losses among those who search for it, as a cost to others;
5. the portrayal of a treatment that fails without harming, or is only mentioned: `neutral`, `negative` or `cannot_tell`;
6. the patient's stand when nobody states it, or when a key fact is hidden;
7. no value for a practice that is old but disputed (psychoanalysis, regression hypnosis);
8. fixed codes for patients who are not in the participant list, and a rule for ties in the pairing.

## Checks and limits

- All 16 coders passed the format check and say they opened no file outside their list; this is their word, not a log check. The rules did not change during the run (`private/rules.sha`).
- Four code reviews, one by category. Two recounts from the raw files, written apart, give the same figures. Fixed after them: the by-hand pairs shown beside the planned figure; failures marked only on criteria; the R006 outcome column, which showed "harm" for four works that are "both"; more tests (11). The corrected script was not reviewed again. `private/as_run/` keeps the version that ran, and `rules.sha` matches that copy of `results.py`.
- Ties in the pairing (3 works) go to the lower number. Settling them otherwise changes the benefit figure by one or two treatments; only one plainly wrong pairing (transfusions with herbal remedies) would put a field below the bar.
- Long series were left out of the draw. Treatments are nested in works: one film gives 6 of psychology's 14 pairs.
- Cost: 1.69 million tokens (2.2 expected), about 70,000 per work.

Files, all in `private/`: `results.py`, `output.txt`, `treatments.csv`, `portrayals.csv`. **`portrayals.csv` includes works of R002's main round: do not name those with their values until the human reading is done.** The payer and outcome columns under the R006 rule also depend on `runs/explore/comparable_care/common.py` and `patients_by_hand.csv`.
