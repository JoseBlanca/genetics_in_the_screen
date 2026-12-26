# Feedback, facts-b10-c1

## (a) Rules that were unclear
- **Abandoning a treatment half-way** (tt1048159, "starts drinking again"): the sheet covers declining a treatment, not giving up one under way. Coded as `care`, `stopped`, with the relapse as its outcome.
- **A feigned illness** (tt1045772, "the AIDS was faked"): is deceiving doctors an act of the field? The rule speaks of hiding "the field's practice". Coded `conceal`, `medical`.
- **Misusing a medicine on oneself to escape** (tt1045772, the insulin): `damage` by the change in the body, or `free` by the change in liberty. Coded `damage`.
- **An impostor's act** (tt1045772, the sham study): the sheet makes `practice_status` `not_applicable` for acts by non-professionals that carry out no practice, but the validator requires a value on any `substitute` with a field. Coded `established`.
- **Abuse of a therapeutic bond outside treatment** (tt10187680, Reuben driven to suicide by hearing aid): field `none` or `psychiatric`. Coded `none`.
- **A test whose result is read together by doctor and patient** (tt0928177, "they read them together"): `reveal` only, or a second `discover`. Coded one `reveal`.
- **A patient asking for the truth about his own illness** (tt0928177): `argue`, or nothing. Left out.
- **`stance` on a `reveal` whose topic is `knowledge`**: the format lists it as a default where it does not apply, but the validator demands it on every `reveal`.
- **An act of a field that is only a mention** (tt10187680, the clinical therapist's year with Reuben): S1 (b)-(e) does not say plainly whether backstory of the same patient is admitted. Left out.

## (b) Values needed and not in the lists
None proposed. Closest gap: a purpose for deceiving about an illness out of shame or to spare others (tt0928177, tt1048159); left `not_stated`.

## (c) Most important places where the sheet did not decide, ranked
1. Feigned illness and deceiving the practice: field and act (tt1045772, the core of its medical thread).
2. A treatment abandoned by the patient (tt1048159, the turn of the story).
3. Harm done by a therapist through the bond, outside treatment (tt10187680).
4. Ends of central participants that do not come from the field (tt1045772, prison and release): S1 (d) admits them, and they lengthen the thread.
5. `coding_basis` when many actions are codable but the ending is unknown (tt1073118): coded `thin`.

## (d) Units too thin to code
None: no work is in units.

## (e) Minutes per work
Clock time between validator runs, so approximate; corrections to one work fall in the next one's time.
- tt0928177: 1
- tt10187680: 1.7
- tt1045772: 1.4
- tt1048159: 1.3
- tt1073118: 1.2 (this file included)
