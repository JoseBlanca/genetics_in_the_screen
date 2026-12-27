# Feedback, facts-b01-c1

Works: tt0031716, tt0046729, tt0053775, tt0057829, tt0062249. None is coded in units.

## (a) Rules that were unclear

- **Death after help is refused (§5.2 "the illness itself" against "declining").** The declined-treatment row makes the
  death an outcome of the declined `care`; the illness row gives it to the illness "unless the story blames someone".
  - tt0062249, "Carla asks the others not to kill her too": read as blame, so the death is an outcome of the refused hospital.
  - tt0057829, "she answers that there is none or that she cannot find it, and he dies": left open by the dossier, so the
    death is the illness's.
  - The two cases are close and end up coded differently.
- **Germs in research (§5.4, biological agent).** tt0053775, "volunteers are inoculated with cold viruses". The settled
  fields count this as a `genetic` mention, but natural cold viruses, neither made nor held as a weapon, are not genetic by
  §5.4. Coded `medical_research` only, so the settled `genetic` field has no act.
- **Medical monitoring that is also study.** tt0046729, "medicine, and repeated examinations by Dr. Rodell and Dr. Pangborn":
  the sheet allows one act with both fields or two acts. Coded as two (the nurse's care, the scientists' use).
- **A refusal later reversed, by a third party.** tt0053775, Mincing "refuses to release" the serum, then gives way. The rule
  puts the reversal in the consent of the act, but Mincing is not the patient, so nothing would show it. Coded as `argue`.
- **`practice_status` in research.** The key speaks of what "ordinary practitioners do as a matter of course", which does not
  fit an experiment that is routine for its unit (tt0053775) or ordinary tests on an unheard-of patient (tt0046729).
- **A false result told in good faith.** tt0031716, action 4: is the `success` of a `reveal` that informs wrongly
  `achieved` or `failed`? Coded `achieved`.
- **Radiation (§4.1, `altered`).** tt0046729: a man radioactive for some months, with no mutation mentioned. "Bomb tests,
  radiation" suggests `altered`; "only a change of its genetics" suggests `natural`. Coded `natural`.
- **Format of relation changes.** `facts_format.md` shows no example of `{"status", "after", "because_of"}`; I first wrote it as
  a trait change and the validator refused it. It also refused `stance` left at its default on a `reveal`, although the
  defaults table lists it as one that may be left out.

## (b) Values needed that the lists did not have

- `technique_care`: giving a disease on purpose (inoculation with a virus, tt0053775) had to be `other`; so did the heavy-water
  bath (tt0046729).
- No act fits a will that never takes effect (tt0031716). Not coded.
- `purpose`: nothing for sexual gratification; `acquire` was used in tt0062249 (action 4) and, together with the theft, in
  tt0057829 (action 3).
- No proposals were entered in the files, as the closest values served.

## (c) Where the sheet did not decide, most important first

1. Whose the death is when treatment is withheld: tt0062249 action 6, tt0057829 actions 9 and 10.
2. How far the thread reaches in works where medicine is only the trigger (S1 c): tt0031716 (will, duel), tt0057829 (rape,
   planned poisoning, court case), tt0062249 (LSD night, shooting). I kept one step and the endings of central participants.
3. The natural cold viruses of tt0053775: genetic or not, against the settled fields.
4. Treatment and study of the same man in tt0046729, and his consent to the tests, which the dossier leaves open.
5. A claim of paternity that is never confirmed (tt0057829, action 6): `reveal` or `argue`; and no relation for the father.

## (d) Units too thin to code

None: no series in this batch.

## (e) Minutes per work

From the clock, rounded, 18:50 to 18:57; the first includes reading the examples, and its last fixes were made during the third.

| Work | Actions | Minutes |
|---|---|---|
| tt0031716 | 8 | 1.5 |
| tt0046729 | 12 | 1.5 |
| tt0053775 | 14 | 2 |
| tt0057829 | 15 | 1.5 |
| tt0062249 | 12 | 1 |
