# Feedback, warnings-b12-c1

Check: 5 files, 0 errors.

## Where the sheet was unclear or forced a choice

- **C1 and psychiatric labels (tt0901504 Psych:9, tt1156173 Vincere).** §3 says C1 covers labels of
  "madness", but its text in §4 names genetics, and §4 keeps those warnings for the `genetic` field. A label
  of madness given by psychiatry therefore went under `other`. A general warning for it would help.
- **C4 and other acts of a field (tt10804102 Part I, tt1156173 Vincere).** §3 says "the act of the field, or
  a test" that breaks a family tie; §4 says only how people are conceived or what a test finds. A
  marriage strained by a theory of blame, and custody lost by interdiction, fit the first and not the
  second. I followed §4 and used `other`.
- **B3 outside genetics (tt1140918 Corporal Punishment).** A suspected super-soldier experiment with drugs has
  no code of its own because B3 names genetics. Entered as B5 only.
- **People who harm themselves with a field (tt1140918).** No code covers people who drug themselves to be
  stronger; A6 is for untested treatments and E is about those who treat. Used `other`.
- **E4 when the patient agrees (tt1140918).** An orderly sells steroids to willing patients. I read it as abuse
  of trust, but "deceived" does not fit.
- **E2 when the good of the care is disputed (tt10804102).** A mother refuses a doubtful treatment for her
  son. "Care kept from a patient counts, whoever keeps it", but whether it is care that he needs is the
  quarrel itself. Entered as `voiced`, `open`.
- **E5 and W3 (tt11405300 Episode #1.1).** An operation with poor odds that has not happened yet: the danger is
  partly the illness's. Entered because the surgeon asks whether he can operate.
- **E3 and consent (tt11405300, tt0901504).** "Consent never stated: none of the three" is hard to apply to
  confinement. I entered the court sentence (forced by its nature) and not the admission of a child whose
  circumstances are not told.
- **Stance when the ending is unclear (tt0901504).** The psychiatrist may be a ghost or imagined; the harm was
  still judged as the work plays it.

## Dangers under `other`

| Work | General warning |
|---|---|
| tt0901504, tt1156173 | People will be labelled as mad, and the label will take away their word, their rights or their children |
| tt10804102 | Doctors will blame a patient's family for the illness, and the blame will harm the family |
| tt1140918 | People will use drugs to make their bodies stronger than they are, and it will cost them their health or their mind |

## Minutes per work

Not measured per work: the five were read and written in one pass. The clock was read at 14:59, after the
sheet and the first two works, and at 15:01, when the check passed.

For tt11405300, tt1140918 and tt1156173 the fact coding was read through a printout of its main slots
(`scratch/show.py`), not in full.
