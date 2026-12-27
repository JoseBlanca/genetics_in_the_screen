# Feedback, facts-b09-c1

## (a) Rules that were unclear
- **Declined funding of research** (tt0365478, "Cole rejects it as a scam from a quack"). §5.2 names only the refused funding of a therapy (`care`, stopped). Funding for developing a drug has no patient being treated. Coded `care` stopped, field `medical_research`.
- **Treating and studying** (tt0365478, "Ivanov sees the deaths as a chance to show Cole the value of his idea"). The test "would it be done without the study?" does not cover an operation done to *demonstrate* a method, and it pulls against A3 before A5. Coded `use`.
- **Practice of the mind beside research** (tt0438427, Dr. Briggs's call about Vivexx). Hiding a trial's findings from a psychiatrist touches `medical_research` and `psychiatric`; §2.1 says psychiatry is never also research. Coded both, as two acts joined; the validator's warning was left for that reason.
- **Poisoning disguised as a public health measure** (tt0506494, "Carga is spreading the sickness through the poisoned tattoo"). A murder by a false prescription is `medical`; it is not said whether a false quarantine measure is. Coded `none`.
- **An inquiry by a lay person into someone's diagnosis** (tt0479697, "I said I checked at the hospital"). The field is `medical`, but which `technique_care` applies is not said. Coded `none`.
- **`halt` with an unnamed destroyer** (tt0506494, "Velda's laboratory has been destroyed"). The validator warns that `practice_status` should be `not_applicable` with no human agent, while the sheet says an unnamed person is one. Left at `not_stated`.

## (b) Values needed and not in the lists
- No act for seeking a guardian for a child (tt0479697, action 6: `care` used).
- No `relation` for professional colleagues or friends (tt0506494, Velda and Firouz: left out).
- No `purpose` for persuading or advertising (tt0438427, tt0365478: `acquire` used).
- None of these seemed weighty enough for a `proposals` entry.

## (c) Where the sheet did not decide, ranked
1. `use` or `care` for the brain graft (tt0365478, action 9).
2. Field of the poisoning by tattoo (tt0506494, action 1).
3. A death tied to a drug only by implication (tt0438427, action 13, Dobson's husband): `care` with the death as outcome, or an illness.
4. An unsettled death after life support is stopped (tt0365478, action 7): no `life` outcome coded.
5. A protagonist's stated ending off the field's thread (tt0488886, Gucci leaves for Canada): `story_end` left `[]`.
6. A paternity test proposed and refused in a work where genetics is a mention (tt0479697): not coded.

## (d) Units too thin to code
None: no work is in units. tt0438427 and tt0479697 are `thin` because their endings are not told.

## (e) Minutes per work
Approximate, from the clock at each validator run; reading and coding of consecutive works overlapped.
- tt0365478: 2 from the first file written to the first validation (reading before that not timed)
- tt0438427: 1.5
- tt0479697: 1
- tt0488886 and tt0506494: 2 for both, coded together, not timed apart
