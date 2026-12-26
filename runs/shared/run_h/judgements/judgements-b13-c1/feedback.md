# Feedback: judgements-b13-c1

## (a) The sheet

- **§4, WK row**: "`open` … → both `contested`; a bearer of both ways: no rule, judge from the facts". It is unclear whether the second clause also holds when the answer is `open`, where both ways give the same value. I judged the barbershop men (tt13964142) `contested` instead of carrying it.
- **§6, "Also judged"**: "an act … cited in a central entry" does not say whether an NV's or MV's `evidence.actions` count, or only `acts`. In tt1463481 the hospital's acts are only in the NV's evidence; I judged the hospital staff and the nurse.
- **§9, practitioners, unidentified people**: no rule for someone who gives a treatment but is not identified (the giver of the shot, tt13964142; the person who explains the abortion, tt1526744). Not recorded as practitioners; doubts added.
- **§9, practitioners, investigators**: a detective whose search for the cause of a plague is coded `medical_research` (Di, tt15048078). "Doing this work as theirs" points to no, the coded field and the enrichment to yes. I chose no.
- **§9, D5 and politicians**: a prefect's cruel quarantine (tt15048078, actions 6 and 7) is an act of `medical`, so direction `1` and `condemned`, while §10 says harm by a politician does not count against the field. The count and the portrayal can part here.
- **§9, D4 and appendix C2**: an impostor nurse (tt15048614) fits "whoever corrupts good practice: `-1`" better than "nursing: `1`". An impostor example would help. His murder of the real nurse, to take his place, could be `0` or `-1`; I chose `0`.
- **§10, portrayal**: a hospital error used as a comic device and blamed on nobody (tt1463481) falls between "blameworthy error" and "nobody at fault". I chose `positive`.
- **§5**: no example of a protagonist carried `contested` only through brief secondary tensions (Gayatri, tt15048614). I overrode it.
- **§4, an idea or practice cited on opposite poles of two entries** (abortion, tt1526744) gives a clash although nothing in the work clashes.
- **§10, scientists**: for a clinician whose only field is a mention (the psychiatric doctors, tt1526744), I used `fields: none`. The same for a nurse killed before he does any work (tt15048614).

## (b) Scientist descriptions

- Too thin to describe well: the doctor of the sketch and the government experimenters (tt13964142), the doctor of the scans and the hospital staff (tt1463481). The descriptions say what is missing.
- Three to six sentences fit the rest: Lu, Yang and Siniang (tt15048078), the eye doctor and Chander (tt15048614). For Lu, two records make some repetition necessary.

## (c) Facts and conflicts

- tt15048614: the real nurse has no `story_end` though action 8 kills him; Ira's killing has no action.
- tt15048614: the quarrel over going home (MT-D2) has no action, so the entry carries only to people.
- tt15048078: the quarrel between Di and Xiaoyou has no action; the ends of Lu, Yang, An and Siniang are not told, so they have no fates.
- tt1526744: the two mention fields are in `fields` but get no directions, outcome or portrayal.

## (d) Minutes per work

The five works were read together and written in one builder script (`scratch/build.py`), not one after another, and the check was run once on all five. No time per work was therefore measured. From the first clock reading, after the sheet and the first work had been read, to the clean check: about 3 minutes for all five.
