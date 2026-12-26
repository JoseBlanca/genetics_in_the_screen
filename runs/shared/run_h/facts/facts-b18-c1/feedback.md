# Feedback, facts-b18-c1

## (a) Rules that were unclear
- **Ending life support at the patient's own limit** (tt6385768, "The ventilator is shut off and Bob dies"). The declined-treatment row gives `care` `stopped`, with the death as its outcome; the illness row gives the death to the illness; the mercy-killing row gives `damage`, `relieve`. I used `care` stopped plus the illness's `damage`. The consent slot is also unclear when the patient declined beforehand and the doctor carries it out.
- **A lay person or patient ending a treatment or isolation** (tt5807050, "Toufic leaves isolation"). The sheet says acts by someone who is no clinician carry out no practice, but the validator requires a `practice_status` on them. I wrote `established`.
- **Unnamed performers**: `not_stated` as agent gives a warning on `practice_status`, though §5.5 says an unnamed person is a human agent. I made small groups instead (tt5931390, tt6385768).
- **Hereditary disease never called hereditary** (tt6155546, Kyra's haemophilia): `disease_variant` or `none` when no field is `genetic`.
- **Consent under quarantine** (tt5807050): `overridden` or `coerced` when people comply because the law obliges them.

## (b) Values needed and not in the lists
- Act: withdrawing a lawsuit or claim (tt6155546, "drops the suit"); coded `free`.
- Claim: faith decides whether the sick recover (tt6245644); coded `health`.
- Kind: an imagined character (tt5931390, Maia, "a girl only she sees"); coded `supernatural`.

## (c) Places where the sheet did not decide, ranked
1. Withdrawal of life support: act, agent and consent (tt6385768).
2. Fields left out of the settled list though the enrichment gives them a story: `psychological` in tt6155546 (reading and swaying the jury).
3. `experimental` for a new drug whose testing and approval are not stated (tt6155546).
4. `coding_basis` when the story is told but its ending is not (tt6245644): `thin` by the letter of §8.
5. Success and ending of an operation known only from a later line (tt5931390, "now I'm healthy").
6. `access` for a quarantine: `imposed`, or `universal` as ordinary care (tt5807050).

## (d) Units too thin to code
None: no work is in units.

## (e) Minutes per work
From the clock, about 5 minutes in all, reading of the sheets apart. The works overlapped (the next dossier was opened while the last one was being validated), so the split is approximate, and each work's `central_conflict` was written together with its coding script, after the reading and before the coding.
- tt5807050: 1.5
- tt5931390: 1
- tt6155546: 1
- tt6245644: 0.5
- tt6385768: 1
