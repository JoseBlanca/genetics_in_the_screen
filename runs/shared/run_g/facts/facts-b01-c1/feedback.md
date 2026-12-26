# Feedback, facts-b01-c1

## (a) Rules that were unclear

- **Consent of a capable person who cannot be asked** (tt0087452, "Nobody can ask his consent at first; he is sedated, biopsied and cooled while unable to agree"). The key asks first whether the patient could decide. An adult without a common language, or sedated, is neither `no_one` nor clearly `unaware`. I used `no_one` while he is frozen and `unaware` afterwards.
- **Consent to a mercy killing asked for earlier but not announced** (tt0033750, "without saying what it is until she wishes for death"). `agreed` or `unaware`: I used `agreed`.
- **An agent acting under hypnosis** (tt1127855, "through hypnosis, had him tickle her soles instead of anaesthetising her"). §5.3 covers subordinates and made beings, not a person whose will is taken. I coded only the hypnotist as agent.
- **Hypnosis used by someone whose profession is unknown, to commit a crime** (tt1127855). §2.1 has a rule for a false prescription, none for the fields of the mind. I followed the enrichment (`psychiatric`).
- **A field missing from the settled list** (tt1127855): the enrichment says "mind, not stated" for the examiner, the settled fields say `psychological`. I used the settled one.
- **Family physician with a surgery** (tt0033750): `independent` and `medical_institution` ("practice") both fit.
- **Refusal later reversed** (tt14229058, the hospital staff; "A refusal later reversed: not coded"). The rule seems written for patients. Here the delay by the staff is the turn of the scene, so I coded it.
- **Compulsory removal for treatment** (tt1280501): `confine` or `care`. I coded the removal as `confine` and the treatment as `care`.
- **`stance` on a `reveal`**: the format lists it as a default where it does not apply, but the validator asks for it on every `reveal`.

## (b) Values needed that the lists did not have

No `proposals` were written; the closest value was used and a doubt recorded.

- `practice_status`: a practice known but forbidden, that nobody is shown to do (ending a life on request, tt0033750). Used `new`.
- `purpose`: a religious offering (tt0087452, Charlie's end). Used `protect`.
- `technique_care`: company or an interpreter brought for a patient's sake (tt1280501). Used `other`.

## (c) The most important places where the sheet did not decide, ranked

1. tt1127855: the adult Sang-u is not identified by any source, so his acts cannot be joined to one of the four suspects. If he is one of them, that participant's traits, field and `story_end` change.
2. tt14229058: whether the friends' blocking of a vehicle caused the child's death. It is suggested by the repeated exchange and not stated.
3. tt0033750: whether the overdose or the illness killed Hanna; the court experts leave it open. Coded as the overdose.
4. tt0033750: `borne_out` of an idea the film argues for but leaves without a verdict. Coded `yes`.
5. tt0087452: whether the revival is `medical` only or also `medical_research`. Coded `medical`.
6. tt1127855: who killed the doctors of 1982. Coded as Sang-u, by implication.

## (d) Units too thin to code

No series in this batch. Two films are `thin`: tt1127855 and tt14229058 (no resolution stated).

## (e) Minutes per work

From the clock between validations, rounded to half a minute; the first includes the fix after its first validation.

| Work | Minutes |
|---|---|
| tt0033750 | 2 |
| tt0087452 | 2 |
| tt1127855 | 2 |
| tt1280501 | 1.5 |
| tt14229058 | 1 |
