# Feedback of facts-d06-c2

## (a) Rules that were unclear
- **Fertility tests** (tt3121332: "Freddy's sperm count is lower than thought"). §2.1 does not say whether a sperm test is `reproductive` or `medical`. The settled fields give `medical` as a mention because of these tests; I coded them `reproductive` only, as part of the attempts.
- **A `create` that fails** (tt3121332: "Attempts to conceive with Freddy's sperm ... fail"). A failed or abandoned insemination has no product. The validator warns; the sheet does not say how to code it.
- **`expression` on non-genetic creates** (tt3121332, tt4118626). The slot needs a designed trait, which an ordinary insemination or a drug does not have. I wrote `not_applicable`; the validator warns every time.
- **A serum with no genes named, in a work with no genetic field** (tt4118626: "the same serum strain"). §4.1 makes a being changed by a serum `altered`; §5.4 makes "strain" a biological word; the dossier and the settled fields say nothing is genetic. The traits and the fields end up disagreeing.
- **Tests on a dead person's sample** (tt4118626: "J.T. confirms the donor was enhanced"). "No living patient" says no field, but the test uncovers a medical experiment and bears on a transplant.
- **Admission to medicine, patronage, lectures** (tt7016284: "Caroline is refused entry to a lecture"). The enrichment lists these as medical stories, but no act in them treats anybody, so S1 leaves most of them out.
- **Quack remedies sold for money** (tt7016284: "Sutton's Infallible Liniment"). §2.1 counts them as treatment, but A3 asks for the intention to better the patient. I coded `care` with purpose `acquire`.
- **Drugging a patient so that he can be filmed** (tt6194850). Between `care` and `use`; I coded `use`.

## (b) Values needed and not in the lists
- `social_axis`: sexual orientation (tt3121332; `sex_gender` used).
- `affiliation`: a political party (tt6194850; `community` used).

## (c) Where the sheet did not decide, ranked
1. tt4118626: whether the serum's victims are `altered` when the work has no genetic field.
2. tt3121332: how much of the killing of the Bishop is on the reproductive thread (only the refusal to call for help is coded, because the pregnancy is a reason given for it).
3. tt7016284: whether Caroline's exclusion, her disguise and Robert's patron are on the medical thread (exclusion and patron coded, disguise not).
4. tt6194850: how to code a death whose cause is not stated, after a refused hospital and unnamed drugs (`damage`, agent `not_stated`).
5. tt3121332: the field of fertility tests.

## (d) Units too thin to code
None: no work was coded in units.

## (e) Minutes per work
From the clock, rounded; reading the sheets and building the helper scripts is counted in the first.
- tt3121332: 2
- tt4118626: 2
- tt6194850: 1
- tt7016284: 1
