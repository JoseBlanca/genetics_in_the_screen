# Like-for-like judgements of successful care (R006)

2026-12-30. Exploration with settled codings; no coding was launched. v1, the settled codings, R004's files and the manuscript were only read. R004's results were known when these comparisons were chosen, so none of them is a test planned beforehand. The scripts went through the project's four-category code review on 30 December; its corrections are in. No person has checked the portrayals, and all coders are the same language model.

**`works.csv`, `audit_reading.csv` and `pilot/sample.csv` include works of R002's main round. Do not name those with their values until the human reading is done.**

## Answer

1. **The four samples can be put under one rule for who is treated, what it does to them and who else pays. The verdict can be compared too, but only act by act.** No sample has the same judgement of the whole treatment: medicine was judged as a field.
2. **When the treatment helps the patient, genetics is endorsed less than medicine:** 69% against 91%, 22 points less (7 to 36).
3. **The gap is smaller where no other payer is coded; how much smaller is uncertain.** It is then 16 points (1 to 34 less) or 5 (25 less to 9 more), depending on a choice that no rule settles (section 3).
4. **Against psychology and psychiatry no difference is shown.** Where nobody else pays, genetics is 4 points above psychology (−18 to 28) or 17 (−7 to 40), and 14 above psychiatry (−11 to 41) or 28 (−3 to 61). That is lack of evidence, not equality.
5. **Equivalence cannot be tested usefully with these works.** With 29 genetic works, even unlimited medical works would only support a margin of 16 to 22 points.

## 1. What is not comparable, and what was done

| | Medicine | Psychology, psychiatry | Genetics | Here |
|---|---|---|---|---|
| Works come from | a draw of works driven by doctors | lists of works with these professionals | all coded genetics works that show a therapy | not corrected |
| What was judged | the whole field | care and imposed care, each alone | the therapy alone | the verdict on each treatment act |
| Imposed care | inside | **apart** | inside | inside, in all |
| Patient's outcome | derived | derived | coded | derived, in all |
| Harm nobody is blamed for | does not count | counts | counts | not corrected; R002 found little effect in medicine |
| Usual practice | coded | coded | not coded | only "experimental or not" is coded in all |
| Unit | film or episode | film or episode | film or whole series | with and without genetic series |

- **R004 compared psychology's and psychiatry's *willing* care with all of medicine and genetics.** With imposed care inside, as in the other two, psychiatry goes from 80% endorsed (15 works) to 66% (19).
- **The act verdicts** come from two versions of one sheet. The shared one, used for the other three fields, does not condemn proper care that harms with nobody at fault. This should matter little here, where the patient is not harmed.

**The common rule** (`common.py`). Patient: whoever the act treats *and is meant to benefit*. Outcome: benefit or harm coded for them in body, mind or life. Payer: anybody else in the treatment who is harmed, or whose body or freedom is used, and who is not helped by it. In 29 acts none of those affected is the named beneficiary (a firm, mankind, the group they belong to); I decided one by one whether they are patients, knowing R004 (`patients_by_hand.csv`). Consent is kept apart from the outcome. A work with several acts counts by their mean (the curator, 30 December).

## 2. Is the outcome right?

**Genetics, against two blind coders (106 works):** the rule gives their answer in 92, against 89 for R004's (blocked, failed and untold taken together, which is why this is not R004's 87). Donors counted as harmed patients: of the works coded as help without harm, 2 now show both, and 8 did before. The price: 7 works coded as both now look like help only, against 2 before.

**The other fields, against my own reading of 24 works** (8 per field, drawn at random within groups; outcomes and verdicts hidden, but I knew R004):

| What the rule gave | Works read | My reading |
|---|---|---|
| Helped | 6 | helped in all 6; 3 of them doubtful |
| Nothing coded | 15 | 2 helped, 4 harmed, 9 no effect or not told |
| Harm | 3 | 1 helped, 2 no effect |

- **Missed successes are few but real:** *One Out of Two* (medicine: the friend wakes after emergency surgery) and, in psychology, "Avsnitt 7" and *Valentines Date*, where a couple is helped. A mended marriage is coded as a benefit to the bond, not to health.
- **How much the health-only rule leaves out:** with any benefit counted, psychology has 35 works instead of 30 and psychiatry 37 instead of 22 (there it is mostly freedom regained when a patient is released, and mended bonds); medicine gains one and genetics two.
- **Missed harm is in psychiatry:** 4 of its 5 works with nothing coded read as harm, only one of them surely.
- **False harm:** none of the 3 works with coded harm read as harm to me (1 helped, 2 no effect, both doubtful). Every comparison asks for "no harm", so false harm wrongly removes works.
- **The imposed care pilot** (`pilot_check.csv`): in 59 acts of psychology and psychiatry with nothing coded, both coders saw harm in 4 and benefit in 1, a mended bond. They saw the coded outcomes, so this is a weak check.
- This is one reader and small numbers: enough to show where the rule fails, not how often.

## 3. Endorsed treatments, step by step

Mean share of endorsed acts, one work one vote. All conditions hold in the same act; who pays is asked of the whole treatment.

| | Medicine | Psychology | Psychiatry | Genetics | Genetics − medicine |
|---|---|---|---|---|---|
| Patient helped, not harmed | 91% (53) | 76% (25) | 66% (19) | 69% (58) | −22 (−36 to −7) |
| + nobody else pays | 96% (42) | 76% (21) | 67% (15) | 80% (29) | −16 (−34 to −1) |
| + patient or guardian agreed | 95% (20) | 90% (10) | 75% (4) | 78% (16) | −17 (−42 to 6) |
| + not experimental | 94% (18) | 90% (10) | 75% (4) | 100% (5) | too few |

**The choice that matters: may the same work also have a treatment that harms a patient?** Above it may, and the good act is judged beside it. Leaving those works out:

| | Medicine | Psychology | Psychiatry | Genetics | Genetics − medicine |
|---|---|---|---|---|---|
| Every treatment only helps | 91% (45) | 73% (22) | 60% (10) | 70% (39) | −21 (−37 to −4) |
| + nobody else pays | 96% (35) | 74% (19) | 62% (8) | 90% (21) | −5 (−25 to 9) |
| + patient or guardian agreed | 94% (17) | 90% (10) | 100% (2) | 92% (12) | −2 (−30 to 20) |

- **I recommend reporting both.** The second is nearer to "comparable circumstances", but it was tried after seeing the first.
- **How much the gap shrinks** when works with another payer are left out: 6 points (−7 to 19) in the first view, 16 (1 to 31) in the second (`gap_change.csv`).
- **"Nobody else pays" means that nobody is coded.** Of the 21 genetic works behind the −5, the blind reading of who pays found nobody in 14, "unclear" in 3, "taken" in 2 and "given" in 1; it did not cover the last one.
- **That blind reading points the same way:** where it says that nobody pays, the genetic treatment is endorsed in all 14 works that can be used (100%, 78–100; a fifteenth has no helping act by the rule). Where the cure is taken from somebody, 39% (11 works of 14; 17–67). No other field has such a reading.
- **Holding consent and payers equal by groups** instead of discarding works: genetics − medicine −12 (−27 to 2), − psychology 0 (−21 to 22), − psychiatry 6 (−19 to 32).
- **Some acts were never judged:** 19 of 98 in medicine, 15 of 130 in genetics, 5 of 27 in psychiatry, 2 of 30 in psychology. Six works in medicine and five in genetics have no judged act at all; counted as not endorsed, medicine falls to 81% and genetics to 63%.
- Without genetic series the first two differences are −24 and −16.
- Asking who pays of each act alone, and not of the whole treatment, leaves genetics at 80% (43 works) and medicine at 89% (50).

## 4. Who bears the cost: a panel for R005 and R006

Coded facts, one value per work, the worst first (taken, unclear, given). Counts, with percentages in `payers.csv`.

| | Works | Nobody coded | Given freely | Unclear | Taken |
|---|---|---|---|---|---|
| **Care that helps, harming no patient** | | | | | |
| Medicine | 49 | 39 | 6 | 2 | 2 |
| Psychology | 24 | 21 | 1 | 2 | 0 |
| Psychiatry | 12 | 10 | 0 | 1 | 1 |
| Genetics | 41 | 21 | 3 | 7 | 10 |
| *Genetics, blind reading* | *39* | *15* | *4* | *6* | *14* |
| **Research: those it is done to** | | | | | |
| Medicine | 89 | 20 | 4 | 13 | 52 |
| Psychology | 18 | 4 | 1 | 3 | 10 |
| Psychiatry | 21 | 6 | 0 | 5 | 10 |
| Genetics | 292 | 43 | 9 | 48 | 192 |

- **Design:** two blocks of stacked bars on one scale, counts printed, "nobody coded" in grey and never called "nobody". The blocks answer different questions (in care, people other than the patient; in research, the subjects) and must not be read across.
- **The coded facts miss payers.** Of 14 genetic works where the blind reader found a cure taken from somebody, the rule finds 7, calls 3 unclear and misses 4. When the blind reader said nobody, the rule agrees in all 15. The other fields have no such check.
- **"Taken" in research is wide:** it includes animals that feel and subjects who cannot decide, and use without harm. R003 separates them.
- **Sacrifice is rare or rarely coded:** nothing separates a gift of blood from a life given.

## 5. What precision is within reach

| Comparison, nobody else paying | Works | Half-width of the interval | Smallest margin testable |
|---|---|---|---|
| Genetics and medicine | 29, 42 | 14–19 points | 21–28 points |
| Genetics and psychology | 29, 21 | 17–22 | 25–34 |
| Genetics and psychiatry | 29, 15 | 19–25 | 28–37 |
| Genetics and unlimited works | 29 | 11–15 | 16–22 |

*If the true share is 90% or 80% in both fields; 80% power, two one-sided tests at 5%.*

| Margin (points) | Works needed per field, true share 90% / 80% / 70% |
|---|---|
| 5 | 617 / 1097 / 1439 |
| 10 | 155 / 275 / 360 |
| 15 | 69 / 122 / 160 |
| 20 | 39 / 69 / 90 |
| 25 | 25 / 44 / 58 |
| 30 | 18 / 31 / 40 |

- **Genetics is the limit.** The 560 coded genetics works gave 29 that qualify, about 1 in 20. To reach 39 would take about 190 more works with their facts coded.
- **Medicine can grow at once:** 95 more works, coded for other reasons, have a judged act that helps and harms no patient, and in 81 nobody else pays (psychiatry 14 and 14, psychology 5 and 4). They were not drawn for medicine, so they would change the sample.
- **I recommend no equivalence test,** only differences with their intervals. The margin is for the curator to fix, from what difference would matter, and not from this table.

## 6. The pilot (as proposed; since run)

**Run on 30 Dec with Jose's approval. Report: `runs/treatments/README.md`.** Its condition for a full round was narrowly not met: medicine, psychology and genetics pass, psychiatry does not. It also suggests that the earlier coding misses people who pay for genetic cures. The rest of this section is the proposal as written before the launch.

- **Aim:** can blind coders record the outcome, who pays and the treatment's portrayal alike in the four fields? It estimates no difference.
- **Sheets:** `pilot/sheet_facts.md` and `pilot/sheet_view.md`. One text for all fields. The unit is a treatment and its recipient; donors are never recipients; a mended bond counts when that is what the treatment is for; consent, familiarity and payers are separate slots. Different coders judge the portrayal, and nobody is told that fields are compared.
- **Works:** 24, 6 per field, 2 each with help, harm and nothing coded (`pilot/sample.csv`, seed 20261252). Left out: works of the human reading form, of earlier pilots and of my reading, and packets above 100 kB. That limit removes 38 genetic works, all of them series, and none of the other fields: the pilot says little about long series.
- **One value per work:** the mean over its treatments. Sensitivity, for a full round: the main treatment only; the worst; without series; one story of each series.
- **Go on only if** two coders agree in at least 80% of treatments on benefit, harm, who pays and portrayal, in each field, and "nothing coded" hides a benefit in few works. The 80% is a guess, as in the last pilot, to be confirmed before launch.
- **Cost:** about 2.2 million tokens (two coders for each sheet), at the rates measured in `runs/imposed_care` and `runs/payers`. The imposed care pilot overran its estimate by more than half, so allow 3.5.
- **Recommendation:** worth it only if the manuscript is to compare fields on successful care. For the sentence on who pays, what exists is enough.

## 7. Limits

- How works entered each sample is not corrected: genetic works were chosen for their genetics, medical ones for their doctors.
- Benefit, payer and verdict were coded by the same model with the facts in view. Harm to others is part of what the sheets tell the judge to weigh, so its link with the verdict is partly built in.
- The intervals take a mean of shares for a proportion, and the fields as independent (one work is in two of them).
- Many views were tried and none was fixed beforehand.

## Files

`common.py` (the rule), `patients_by_hand.csv`, `analyse.py` (tables), `audit_draw.py`, `audit_compare.py`, `test_r006.py`. Tables: `ladder.csv`, `differences.csv`, `checks.csv`, `gap_change.csv`, `not_judged.csv`, `pilot_check.csv`, `stratified.csv` (seed 20261251, 10,000 draws), `agreement.csv`, `outcome_domains.csv`, `payers.csv`, `supply.csv`, `precision_now.csv`, `sample_needed.csv`, `works.csv`. My reading: `audit_sample.csv`, `audit_reading.csv`, `audit_key.csv`. Run `analyse.py`, then `uv run pytest runs/explore/comparable_care/test_r006.py`.
