# Feedback, facts-d01-c2

## (a) Rules that were unclear
- **Acts told by a character who may be lying** (tt0063515: "She says that after the sedative Pettingill gave her a post-hypnotic command to kill herself"). The dossier leaves open whether it happened. `contested` exists for agents and agency, not for whether the act took place. I coded only the telling, as a `reveal`.
- **Acts of a field that is only a mention** (§2.1 with S1 c). In tt0075923 the psychiatrist's assessment and the counselling George refuses belong to the same story as the refused group therapy, but the settled fields call them mentions, so they are left out. The film's main pattern (help offered and refused) is only half coded.
- **Sex between a therapist and a patient** (tt0092646: "an affair of 'two lousy nights' with Stuart"). A doctor's love affair is outside the work, yet here the story sets it against the therapy. I used `accept`, field `none`.
- **A condition that is not an illness** (tt0086637: Zelig "taking on the looks and manner of those around him"). It is treated as a disease, partly willed, and changes the body. I used the illness rule (`damage`, agent `none`).
- **`realism` when the means is real and the thing cured is not** (tt0086637, hypnosis; tt0091444, a vampire in an ordinary clinic). "The field's central act" can be read either way. I wrote `impossible` for the first and `real` for the second, where the hypnosis does nothing.
- **A therapy that is a cover for crime** (tt0063515, the club): `use` for others' ends, or `care`.

## (b) Values needed and not in the lists
- `social_axis`: sexual orientation (tt0092646; `sex_gender` used, proposal written).
- `purpose`: the agent's own sexual satisfaction (tt0092646; `not_stated` used, proposal written).
- `profession`: hypnotist (tt0091444, Szulc; `therapist_not_stated` used).

## (c) Where the sheet did not decide, ranked
1. Acts of a mentioned field that share the thread of a driving one (tt0075923).
2. Acts whose reality the story leaves open (tt0063515).
3. How to code a fantastic condition treated as an illness, and its `realism` (tt0086637, tt0091444).
4. Killings by a being whose nature is the condition under treatment, before the treatment starts (tt0091444: left out).
5. Sex between therapist and patient: the field (tt0092646).
6. `psychiatric` beside `medical_research` for experiments on a psychiatric patient (tt0086637, action 4; the validator warns; kept, as two acts are joined).

## (d) Units of series too thin to code
None: no series among the works.

## (e) Minutes per work
Approximate, from the clock between runs; the reading of the sheets is apart (about 1).

| Work | Actions | Minutes |
|---|---|---|
| tt0063515 Rogue's Gallery | 12 | 1.5 |
| tt0075923 The Death of Richie | 8 | 0.5 |
| tt0086637 Zelig | 21 | 1.5 |
| tt0091444 I Like Bats | 13 | 1 |
| tt0092646 Beyond Therapy | 14 | 1 |

## Note on method
The JSON files were written by small helper scripts in `scratch/`. The `coding` skill was not read for them, because the prompt limits what may be opened. `scratch/quotes.py` checked that every evidence quote is word for word in the dossier or the enrichment, source labels, case and punctuation apart.
