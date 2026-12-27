# Feedback, facts-b12-c1

## (a) Rules that were unclear
- **S1 (b), inborn powers (tt1054832, "Bob tested her abilities as a seven-year-old until she passed out").** Is an experiment on what a power can do an act tied to the kind's genetics, when the episode never speaks of genetics? I coded it (`use`, `by_heredity: yes`, genetic and medical_research).
- **A germ that takes away a power (tt1054832, "it takes away abilities and kills").** `modify` {contagion} or `damage` {biologic}? The sheet separates "transforms its host" from "only sickens or kills"; losing an inborn ability is between the two. I chose `damage`.
- **Healing blood of a person with a power (tt1054832, "injects the healing blood to revive Maya").** The biological-agent row speaks of a survivor's blood, not of blood that heals because its owner is a natural variant. I left it `medical`.
- **`practice_status` against its warning (tt1054832, action 4, "someone injected him with it").** The sheet says an unnamed person is a human agent; the validator warns that an act with agent `not_stated` has no human agent. I followed the sheet and kept `not_stated`; the warning remains.
- **`practice_status` of an attack by a layperson with a made germ (tt1054832, actions 18 and 20).** The sheet gives `not_applicable`; the validator refuses it on an act of a field. I wrote `not_stated`.
- **Condoms (tt11460818).** The sheet gives contraception as `prevent`, but condoms sold against disease are closer to `care`; I split the brothel (`care`) from the other sales (`prevent`).
- **Surveys of health behaviour (tt11460818, "A new survey by the programme finds...").** They look like `medical_research`, which the settled fields leave out; I used `medical`.
- **A vaccine whose target germ was studied "down to the gene level" (tt1181919).** "Or its genes discussed" does not say whose genes, the cure's or the germ's. I read it as the cure's.
- **A plant's spores that change a person (tt11006566, "got endless health from the plant's spores").** No technique fits; I used `contagion`.

## (b) Values missing from the lists
- `technique_care`: contraception (proposal in tt11460818); I used `device`.
- `claim`: nothing fits "mankind is overpopulated and may be cut down" (tt1181919); I used `group`.

## (c) Where the sheet did not decide, ranked
1. Loss and return of an inborn power through a germ and through blood: `modify` or `damage`/`care`, and with it the field (tt1054832).
2. Trials of a drug and the alteration of people told as one story: whether the trial is the means of the change (tt1065036; `use` and `modify` kept apart).
3. Whether a cure is genetic when only the germ's genes are discussed (tt1181919).
4. How far a germ's "weaponizing" is a making, when it is known only from a series article (tt1054832, action 1).
5. Acts known only from an accusation in dialogue (tt11006566, actions 19 and 20).

## (d) Units too thin to code
None: no work of this batch is coded in units. tt11006566 is `coding_basis: thin` because no resolution is stated.

## (e) Minutes per work
From the clock, between one work's end and the next; the batch's first reading of the sheets and of the first dossier is not included, as it was not timed.

| Work | Minutes |
|---|---|
| tt1054832 | about 2 (writing only), and a later correction |
| tt1065036 | about 1 |
| tt11006566 | about 1 |
| tt11460818 | about 1 |
| tt1181919 | about 1, and a later correction |

Checks: every evidence quote was compared with the two files of its work (`scratch/quotes.py`) and found there, leaving aside source tags, quotation marks and capitals. The files are built by the scripts in `scratch/`.
