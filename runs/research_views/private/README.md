# R005 pilot: what stories object to in research (30 December 2026)

24 works, blind. Rules fixed before any reading: `plan.md` (`shasum -c rules.sha`, run in `runs/research_views/`, passes). Figures: `compare.py` → `compare.csv`, `events.csv`. Not code-reviewed. No person has checked it, and all readers are the same language model.
**It tests the method. It gives no rate:** 8 works were chosen, and the other 16 were spread over the portrayals on purpose.

## Result: both conditions are met

| Condition | Required | Found |
|---|---|---|
| Same main objection | 20 of 24 | **22 of 24** (kappa 0.89) |
| Known objections found by both readers | 4 of 5 | **5 of 5** |
| Known approvals found by both readers | 2 of 3 | **3 of 3** |

Not decisive: same main approval in 19 of 24 (kappa 0.71); same answer on a harmless finding in 23 of 24. A third reader settled the 8 works that differed.

**The second condition was easy to meet:** an entry counted whoever said it and whether or not the work agreed. More strictly:
- In three of the five known objections, both readers say that the work **backs** an objection to finding out or to the finding existing (*The Aztec Mummy*, *Renaissance*, *Die Physiker*). In *Loch Ness* it backs the objection to telling. In *Another World* one character says it and the film leaves it open.
- In none of the five is finding out, or the finding existing, the **main** objection. It is later use (*Renaissance*, *Die Physiker*), the means (*The Aztec Mummy*), telling (*Loch Ness*) and making (*Another World*).

## What the readings show (cases, not rates)

- **Main objection in the 16 drawn works:** means 6, later use 4, making 2, none 4. Finding out: none.
- **One doubtful case:** *The Attraction Test* ("Love is infinite, mysterious and goes much deeper than data"). Both readers chose the means, with finding out beside it; the third chose finding out. The complaint is that science cannot reach the thing, not that it should not look.
- **Objections to finding out are often put in the mouth of somebody the work rejects:** the prosecutor in *Planet of the Apes*, the pastor in *Forgotten Sins*.
- **Main approval in the 16:** finding out 6, later use 2, making 2, telling 1, none 5.
- **A harmless finding:** the work is silent in all 16 drawn works. Only four chosen works say anything, and they approve (*The Fly Room*, *Son of Monarchs*, *Loch Ness*, *Planet of the Apes*). A larger round would mostly find silence here.

## What did not work

1. **Which research?** The commonest complaint of the readers. `about.json` gives a wide label, and what is counted changes several answers.
2. **The events reading cannot be compared with the settled coding.** The new reader found harm to subjects in 6 of 20 works, harm to others later in 6 and lack of agreement in 5 where the settled coding has none; the reverse happens once. Part of it is real gaps, part is that the reader counted things that are not the coded research (a virus made for sale in *Antiviral*). The pilot cannot tell the two apart, so **it does not show how many gaps R003 has**.
3. **`telling` mixes opposites:** against publishing and against hiding.
4. **`later_use` against `making` or `holding`** has no rule when a thing is made, or feared, because of its use.
5. **"This cannot be known so"** has no target of its own.

## Before any larger round

- Name the research in one line per work, from the coded acts, without their values.
- Split `telling` in two. Add a target for the limits of a method.
- Rule for ties: `making` if the work would still object were the thing never used; `holding` if it would still object with the finding in good hands.
- Report three levels: voiced, backed, main.
- Drop the events reading, or give it the same line naming the research and a "does not apply".
- These changes need a short check, about 6 works, before 100 are read.

## Cost

2,233,952 tokens, against about 2.5 million announced: reasons 1.32, third reader 0.28, events 0.63. At this rate 100 works cost about 6.7 million with reasons only and 9.3 million with events.
