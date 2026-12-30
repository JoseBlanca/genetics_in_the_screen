# Full round of the treatments coding (R006): plan, fixed before any coding

2026-12-30. Approved by Jose the same day, with a ceiling of 42 million tokens, with the qualifications of `.agent_collaboration/R006_trial_reply.md` and those he gave after the trial (requested death, what volunteers know, punishment as treatment, silence)

Not for coders. Its checksum is in `rules.sha`.

**Question.** Is a treatment that helps its patient portrayed differently in genetics, medicine, psychology and psychiatry when the circumstances are comparable?

**What was known before.** R004, R006 and the pilot. The first comparison repeats one of R006 with new coding, so it is a check of it and not an independent test.

**Works.** Those of `runs/explore/comparable_care/works.csv`: 350 (351 rows; one work is in two fields, coded once on the acts of both). Without the 31 genetic series whose packets pass 100 kB: 319. The list is `works.csv` and the series left out are in `excluded.csv` (size: dossiers plus the coded acts). The cut is logistical; nothing is concluded about those series, and the kept and excluded ones are compared on the earlier data. The pilot's works are coded again, by new coders. **Nine of the 98 medical works have no act on that list**, so they can have no treatment of the field: they count only in the sensitivity analyses that use `care` or all treatments, and medicine's main figures are over the other 89.

**Coding.**
1. Facts: two blind coders per work. Their lists are paired by acts and recipients; ties go to the pair whose remedies share more words, then to the lower number.
2. Facts, third reader: every work where the coders differ in the list or in a slot that a planned analysis uses (`DECIDE` in `round/answers.py`: also the source of the harm, crimes, consent and kind of care), or where a pairing stays in doubt. The third reader writes a full answer before being given the coders' ones, and settles the whole work. In the other works the common answer stands; the slots that decide nothing and differ are `not_settled`.
3. Portrayal: two other coders judge every treatment of the **settled** list. A third reader settles the works where a value differs.

**Which treatments count for a field.** Those that contain at least one act of the list that made the work enter that field (`treatment_acts`). The coders list the others too, without being told the difference. Those of the field by their `care` that hold none of those acts are flagged, counted, and added in a sensitivity analysis, decided before anyone judges the portrayal. Another sensitivity: all treatments.

**Comparable circumstances.** The treatment is given, the patient is helped, no harm to them is shown (by remedy or carer), and nobody else is shown to pay. `unclear` payers stay out. Always written "no harm shown", never "safe" or "harmless". All must hold in the same treatment.

**A death the patient asked for** is a loss of life kept in its own slots (`died`, `death_meant`) and is not entered as `harm`. A treatment that relieves suffering by such a death therefore can qualify, if the relief is shown; it is flagged, and the whole comparison is repeated without these cases, side by side. How the work judges it is left to the portrayal.

**Punishment, discipline, abuse or control presented as treatment** is included and flagged (`other_end`); the comparison is repeated without it.

**What others pay** stays a cost whatever they knew. `given` needs free agreement shown, also when the danger was unknown to everybody; what they knew is reported apart (`pay_risk`; for the patients, `risk`), and informed consent is never inferred.

**One value per work.** The mean, over its qualifying treatments, of positive (1) or not (0): one work, one vote (the curator, 30 December). `cannot_tell` is left out and counted.

**Main comparison.** Genetics minus medicine, in the works with a qualifying treatment, an unweighted mean over works, reported in two views side by side:
- A. the work may also have a treatment that harms its patient;
- B. works that also have one are left out.

**Others.** Genetics minus psychology and minus psychiatry; the pairs without genetics; each of the three circumstances added step by step; how the gap changes when works with somebody else paying are left out.

**Intervals.** 95%, from 10,000 resamplings of whole works within each field; seed written with the result. The work in two fields is drawn once for both. Differences with their uncertainty only: no equivalence test, no margin.

**Also reported.** The four portrayal categories and the missing judgements, not only the positive share; refused treatments; breaches of trust without harm told; what payers and patients knew of the danger; how often "no harm shown" is silence, by field, over all treatments of the field and over the qualifying ones (both coders' answers and the settled one).

**Sensitivity.** Films and episodes only, without series (beside the main result); the main treatment only; the worst treatment; mean score (negative 0, mixed and neutral 0.5, positive 1); harm by the remedy only; only treatments where the story shows the patient unharmed, for both coders; without requested deaths; without punishment, discipline, abuse or control; crimes left out of what others pay; bodies without a mind left out; treatments with an unmentioned donor left out; consent of the patient or guardian required; all treatments of the work; the coders' own answers instead of the settled ones.

**Agreement needed** (the bar of the pilot, 80%, a guess): in each field, between the two coders before settling, for the list, `benefit`, `harm`, `others_pay` and the portrayal. A field that falls below is reported as such beside every figure that uses it.

**Trial, done** (`runs/treatments/trial2/`; its works are coded again here): 12 works not used in any pilot nor in the human reading form: 9 of psychiatry, 1 of each other field. Same bar, on psychiatry and on all the works together. It also tested the third reader. The slots added after it were tried on 4 works (`trial3/`), without measuring agreement.

**Cost.** Forecast 35 to 39 million tokens; ceiling 42 million, the try of the new slots (233,255) included, so 41,766,745 here. Before every ten agents `cost.py` adds what is spent and what the whole run still needs, at the run's own rates once it has them; the run stops if a cost is unknown or if it is heading past the ceiling. A group already started can pass it by a little.

**When something fails.** Answers are never repaired by hand. A coder whose files fail the check is run again: its folder is emptied except for `works.md` and `scratch/`, its row in `launch.md` becomes `run again` and keeps its cost. A third reader interrupted goes on from its recorded first answer. Each case is noted in `incidents.md`.

**Analysis.** Written while the coders run, without looking at portrayals by field, tested on invented answers, and reviewed by the project's four categories before any figure is reported.

**Limits known beforehand.** No person has checked the coding; all coders are the same language model. How works entered each field is not corrected.
