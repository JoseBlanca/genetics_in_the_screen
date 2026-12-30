# R005 main round: what stories object to in research (30 December 2026)

100 works read blind by two readers, and by a third where they differed (29 works). Rules: `plan.md`, fixed before the reading. Works and weights: `works.csv`. Answers: `settled.csv`; shares: `shares.csv`, both written by `compare_main.py third` (bootstrap seed 20261252, sheet v2). No person has checked it, and all readers are the same language model.

**Shares are weighted to the 414 works of R003 with a research act, not to all fiction.** Margins are 95%; for answers with few works they are the exact ones (`exact_low`, `exact_high`).

## Result

**Fiction hardly ever objects to finding out as such.**

| Objection to finding out | Works of 100 | Share | Margin |
|---|---|---|---|
| It is the main objection | 0 | 0% | 0–3.8 |
| The work backs it | 1 | 1.1% | 0.0–5.7 |
| Only voiced: somebody says it, the work does not back it | 9 | 8.3% | 3.5–14.9 |

- **The one that backs it** is *Cradle of the Deep*, in passing. In the last scene Crane says of what cannot be answered "Maybe it's better that way", and Nelson reads Genesis. One of the three readers thought that the work leaves it open.
- **The nine that only voice it:** most readers say that the work rejects it in 6 (*The Fly Room*, *Cane and Able*, *It's Alive III*, *The Art of Loving*, *No Ordinary Family*, *Zardoz*) and leaves it open in 2 (*Another World*, *Showdown*). In *96 Souls* they are divided.
- **It is not a mark of negative works:** among the 66 with a negative portrayal, 1 backs it and 2 only voice it; among the other 34, 7 voice it. Seen after the reading, so exploratory.
- **That the finding exists, or that anybody has it (`holding`):** never the main objection; backed in 1 (*Renaissance*), and disputed in 1 more (*Allegiant*).

| Main objection | Works | Share, all | Margin | Negative works (66) |
|---|---|---|---|---|
| the means | 46 | 47% | 37–56 | 34 (52%) |
| later use | 22 | 22% | 15–30 | 14 (21%) |
| making or altering something | 14 | 14% | 8–20 | 13 (19%) |
| keeping it hidden | 5 | 5% | 2–12 | 3 (5%) |
| the limits of the method | 3 | 3% | 1–9 | 1 (2%) |
| finding out, holding, publishing | 0 | 0% | 0–4 | 0 |
| none | 8 | 8% | 3–15 | 0 |
| not settled | 2 | 1% | 0–6 | 1 (2%) |

**The prediction written before the round holds.** Means, making or later use are the main objection in 82 of the 92 works that have one (90%, 84–95). Finding out or holding is the main objection in 0 of 100 (upper limit 3.8%; 10% was the bar).

**Approvals.** The main one is later use, mostly healing, in 29 (31%, 23–39); finding out in 3; none in 60. The work backs an approval of finding out in 7 (6%, 2–12), and 5 more are disputed.

**A harmless finding.** 94 of 100 are silent. 5 approve and 1 objects (*Cradle of the Deep* again). So for nearly all works the claim can only be "the objection is to something else", not "the work approves of knowledge".

## Agreement of the two readers

| Answer | Same | Kappa |
|---|---|---|
| main objection | 86 of 100 | 0.80 |
| main approval | 91 | 0.84 |
| harmless finding | 98 | 0.82 |
| objection to finding out, voiced | 94 | 0.69 |
| objection to finding out, backed | 97 | −0.01 |
| approval of finding out, backed | 91 | 0.48 |

**The last but one matters.** Reader 1 found 2 such works, reader 2 found 1, and never the same one. That it is rare is safe; which works they are is not.

## Limits

1. **Only the named research counts.** Readers left out what works say about other research: archaeology in *Planet of the Apes*, a stem cell study in *Roswell, New Mexico* ("some stuff we aren't meant to know"), a rival's breeding in *Zardoz*. How far the research reaches was their commonest doubt. The result is about the coded research, not about every line on knowledge.
2. **Series were read without full dialogue,** from summaries, episode files and quoted lines. An objection said in passing can be missed there.
3. **Fields are not compared.** Medicine has 18 drawn works, psychology and psychiatry 9.
4. The works left in a cell stand for the whole cell, R002's samples and the pilot's included.

## What departed from the first plan

- **The first try failed** (same main objection in 4 of 6; 5 needed). The sheet was corrected, and six other works passed with 6 of 6. The first six were read again.
- **100 works, 85 at first:** 15 were set aside for cost and then approved by Jose before any answer that counts was seen.
- **Added after the code review,** with the two readings done and before the third reader's answers were seen: exact margins, because the planned ones are too narrow with one or two works (one work gave a lower upper limit than none); rows for answers nobody gave; "only voiced"; the grouped main objection.

## Checks

- Four reviewers of the code. They confirmed by their own scripts the 414 works, the draw, the weights, the batches and the agreement figures. Their findings were about `shares.csv` and are fixed: 24 tests pass. The corrected version has not been reviewed again.
- Every passage behind an objection to finding out was read; the longer quotes in double quotation marks were found in the files.
- `rules_v2.sha` holds for all files but `compare_main.py`, changed as said above.

## Cost

8,853,654 tokens, against about 8.5 million announced: the failed try 0.32, the second 0.24, the readings 6.96, the third reader 1.32. The code review is not included.
