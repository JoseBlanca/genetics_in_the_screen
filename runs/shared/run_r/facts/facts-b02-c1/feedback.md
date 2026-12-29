# Feedback, facts-b02-c1

## (a) Rules that were unclear

- **A false report by a clinician** (tt0061409: "He sells expert reports to commit people, mostly over inheritances"). The hard case "an assessment" makes a wrong finding of insanity a `discover` `failed`; A4 makes a falsified fact a `conceal`. The sheet does not say which holds when the finding is knowingly false. Coded `conceal`. The same question for the prisoners' statements in tt0067256.
- **How far S1 (c) reaches in a crime story.** One act of psychiatry starts a chain of ordinary murders (tt0061409, tt0063515) or gives the murderer an accomplice (tt0061496). I kept killings one step from an act of the field and those that end a central story, and left out Robert, Charles and Jocko.
- **A clinician exploiting a patient's trust** (tt0061496: "uses her trust to make her his accomplice"). §2.1 excludes a doctor's acts outside the work, but the means is the treatment relation. Coded `use`, field `none`.
- **Consent when a person is lied to and then held down** (tt0067256, Ventura). The key gives `deceived`, which hides the force.
- **An act whose reality is disputed** (tt0063515, the post-hypnotic command; tt0067601, the possession). `contested` covers agents and kinds, not whether the act happened. Only the telling is coded.
- **Religious rite or healer's treatment** (tt0067601, Don Pedro's ceremony). §2.1 excludes magic and prayer and admits a folk healer "when the story presents the act as a treatment". Coded `care`, field `none`.
- **A course urged by the clinician and never carried out** (tt0067601, "should be hospitalised at once"). Read as a plan and kept inside the `argue`.

## (b) Values needed that the lists did not have

- `decided_by`: a value for a practice that fails because its practitioner betrays it (tt0063515), or because the ailment is of another nature (tt0067601). Used `not_stated`.
- `expertise`: nothing for a technical professional who is not an engineer of machines (the architect Vanzi). Used `engineer`.
- `claim`: nothing for a general claim about morals ("morals are conditioned", tt0061496). Idea not listed.

These are noted here and in the `doubts`; no `proposals` entry was written.

## (c) Where the sheet did not decide, ranked

1. tt0067601: whether the killer is Joel or the spirit (`agents: contested`), and whether the psychiatric idea is `borne_out` `no` or `open`.
2. tt0061409: the bought report as `conceal` or failed `discover`.
3. tt0063515: the club as `use` or `care`, and Valerie's tale of hypnosis.
4. tt0061496: the field of the use of Joan.
5. tt0067256: the refused commitment as `confine` stopped; whether the murder follows from it.
6. `regime` where an ordinary practice hides a secret crime (tt0061409, tt0063515).

## (d) Units too thin to code

None: no work is coded in units.

## (e) Minutes per work

From clock readings, reading and coding included; the reading of the sheet is not counted.

| Work | Minutes |
|---|---|
| tt0061409 | about 1.5 |
| tt0061496 and tt0063515 | about 2 together (no reading was taken between them) |
| tt0067256 | about 0.7 |
| tt0067601 | about 1 |

All five files were built by the scripts in `scratch/`; every evidence quote was checked by script against the dossier or the enrichment (source labels and line breaks ignored), and none was missing.
