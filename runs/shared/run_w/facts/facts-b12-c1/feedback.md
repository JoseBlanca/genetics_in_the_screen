# Feedback, facts-b12-c1

## (a) Rules that were unclear
- **`practice_status` when the agent is a thinking machine** (tt6292852, "Mother explains she is not just a robot but the AI controlling all robots."). The sheet gives `not_applicable` to acts with no human agent. That leaves Mother's incubations and her examination without a status, although they are the practice the story is about. The one incubation done with Daughter has a status (`not_stated`).
- **`practice_status` when the agent is `not_stated`** (tt0119177, actions 5 and 11: Jerome's making, the leg operation). The sheet says an unnamed person is a human agent; the validator warns as if there were none. I kept the values.
- **`practice_status` on genetic acts that carry out no practice** (tt0119177, actions 10, 12 and 21: Jerome's samples supplied, his identity taken, Irene letting the hair go). The sheet suggests `not_applicable` for acts by people who are neither scientists nor clinicians; the validator demands a value. I wrote `not_stated`.
- **A treatment called off after a first attempt** (tt0120151, "she proposes leaving the clinic for a while"). Both `halt` (A7) and `create`, `stopped` (§5.2, plans never carried out) fit.
- **A pregnancy made in order to extract something** (tt12735488, Project K). `reproductive` only, or also `medical_research`? I split it: the `create` is `reproductive`, the extraction a `use` in `medical_research`.
- **A fertility drug between two IVF attempts** (tt0120151, "The doctor prescribes a fertility drug"). A drug for infertility is `medical`; ordinary IVF is `reproductive` only.

## (b) Values needed and not in the lists
- `social_axis`: sexual orientation (tt0384533; proposal written in the file).
- An act for a contest that tests heredity (tt0119177, the two swims). I used `discover` with the idea as topic.

## (c) Where the sheet did not decide, most important first
1. **Paid impregnation by intercourse** (tt0384533): the story's main business does what donation does, with no technique. Coded `use`, field `none`, by S1 (c), after the insemination refused.
2. **The two swims** (tt0119177): they decide the film's idea, but no act fits well.
3. **Sources that disagree on the ending** (tt12735488): whether Bhairava protects Sumathi or takes her away. No rule says which source to follow; I coded only what all sources tell.
4. **Kalki's `origin`** (tt12735488): `assisted` or `contested`; how Sumathi's pregnancy began is not told.
5. **Consent to a test whose stakes are hidden** (tt6292852, the exam): `deceived` or `agreed`.
6. **Backstory** (tt0119177): the dossier tells the story in order; only the line on the treadmill in the opening minutes shows that the youth is told as a flashback.

tt6292852 (21 actions) and tt0119177 (25) are over the target of 15, mostly because of protected actions.

## (d) Units too thin to code
None: no work was coded in units.

## (e) Minutes per work
Taken from the clock between validator runs, so approximate.

| Work | Minutes |
|---|---|
| tt6292852 and tt0119177 | about 4.5 together, reading the sheet included; not timed apart |
| tt0384533 | about 1 |
| tt0120151 | about 1 |
| tt12735488 | about 1.5, corrections included |
