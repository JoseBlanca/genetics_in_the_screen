# Feedback, judgements-b04-c2

## (a) The sheet

- **§5, a coded act wider than its violation** (tt0113672, act 8). MV-esteem condemns the credit taken, but the only act it can cite is the operation that heals Pak. The carried `condemned` would count against medicine; I overrode it to `contested`. A line in §5 for this case would help.
- **§9 D2b, patient's refusal** (tt0090835, act 12). "Those who press it" is written with doctors in mind. Here a husband presses the abortion and the practice is not faulted. I followed the letter (`-1`); `0` seems truer to the field.
- **§9 D4 against "a theft, another end"** (tt0098193, act 2). A villain steals the product of a good practice. Both readings fit; I gave `0`.
- **§9, practitioners who govern the profession** (tt0113672, Medical Board; tt0113672, hospital with no act as agent). "Those who run, fund or command it" does not say whether a licensing board counts. I counted it.
- **§10, `weighs_people_first`** for an institution doing a legal duty that harms (tt0105215, campus clinic registering pregnancies). `no` or `not_shown`: I gave `no`.
- **§8/§10, repentance told but not coded** (tt0094962, Bow). `turn_after` needs an act order; I used the last coded act before it.
- **§10, two records and a third field** (tt0094962, tt0098193). The sheet does not say where `genetic` goes when a person has a `medical` and a `medical_research` record. I put it with the activity in which the genetic act is done.
- **§3, MV `framing_disputed: yes`** (tt0105215). The sheet does not say whether it weighs on ideas cited by the entry. It made me choose `contested` for "ending a pregnancy is murder".
- **§10, portrayal of a debated practice** (tt0090835). When the morality is contested but the care shown is considerate, the table points to `positive` and the elements to `mixed`. I followed the table.

## (b) The scientist descriptions

- Too thin for three full sentences of content: Holland's sister (two sentences), Savini's research record, the campus clinic, the doctor who tests Terry. The descriptions say so.
- Three to six sentences fit the main figures well (Mack, Arcane, Zurrell, Moulsson, Jaw).
- With two records for one person, the enrichment seldom separates the activities (Moulsson's single injection is both treatment and trial), so the texts partly overlap.

## (c) Facts and conflicts

- tt0090835: Marisa's offer to give up the baby is not coded, though MT-D3 rests on it.
- tt0094962: Bow's request for forgiveness is not coded, though two entries give `redeemed` for it. Act 20 is `experimental: yes` without the field `medical_research`.
- tt0098193: who switches the vials, and why, is inferred, so Zurrell's turn could not be judged. `medical` is `relevant` on one backstory act.
- tt0105215: the embryo has no `story_end`, though act 8 ends its story.
- tt0113672: Jaw's taking of the credit is only an outcome of the operation; an act of its own would carry the condemnation properly.

## (d) Minutes per work

The five works were read and written together, not one after another as the prompt asks, so there is no measured time for each. All five took about 6 minutes in total (12:04 to 12:10), a little over 1 minute per work on average.

## Checks

- `codify.py check` reports no problems.
- Every quote in the evidence and the descriptions was matched by script against the dossier and enrichment.
