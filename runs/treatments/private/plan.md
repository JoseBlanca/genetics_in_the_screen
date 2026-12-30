# One pair of sheets for treatments in four fields: pilot. Fixed before any coding

2026-12-30. Not for coders. Launched at Jose's request the same day, as proposed in `runs/explore/comparable_care/README.md`, section 6 (R006). He did not comment on the 80% bar; it stands as proposed.

**Question.** Can blind coders record what a treatment does, who pays for it and how the work portrays it, alike in medicine, psychology, psychiatry and genetics? The pilot estimates no difference between fields.

**Works.** The 24 of `runs/explore/comparable_care/pilot/sample.csv` (seed 20261252), 6 per field. Coders are not told the field, that fields are compared, nor how the works were chosen.

**Coding.** Two passes by different agents, two coders each.
1. `facts`: the list of treatments and what each does. Taken out of the acts: the earlier consent, outcomes, success, novelty, beneficiary and the participants' fates.
2. `view`: the portrayal of each treatment. The list comes from one of the two facts coders, taken in turn in a random order, with only the remedy, the recipients and the acts. Both view coders judge the same list.
No third reader: the disagreements are the result.

**Pairing the facts.** Treatments of the two coders are paired one to one by shared acts and shared recipients (the sum of the two Jaccard indices, best pair first; a pair must share at least one act, or have no acts in either and share a recipient).

**Go on to a full round only if, in each field** (the thresholds are guesses):
1. at least 80% of the treatments listed by either coder are paired;
2. in the paired ones, the coders agree in at least 80% on `benefit`, on `harm` and on `others_pay`, each apart;
3. the view coders agree in at least 80% of the treatments;
and, over all, in at most 2 of the 8 works drawn with no coded outcome do both facts coders find a benefit.

With about 6 to 12 treatments per field, one disagreement moves a share by about 10 points: a narrow pass or failure settles little, and is reported as such.

**Also reported:** agreement on the other slots; the outcome per work against the rule of R006; who pays against the coded facts; the portrayal by counts only, never compared between fields.

**Cost.** About 2.2 million tokens expected. If the facts pass costs more than 1.75 million (half of 3.5, the ceiling told to Jose), the view pass waits for his decision.
