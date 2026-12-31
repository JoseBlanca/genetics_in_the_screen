# Exploration: does the coding separate how works portray genetic research and how they portray its application? (2026-12-28)

**No.** Each genetics work has one judgement, of genetics as a whole. No field of the coding holds a second one, and the closest substitute, the
judgements of single acts, fails a test on medicine, where the right answers are known. So there is no table here of portrayals by activity.
`pilot.md` proposes the small recoding that would give one.

`audit.py` writes the tables and prints the numbers below. It changes nothing in `results/`. The four work counts were recounted separately from
the codings tables, with the same result; the code has not been through the project's review.

## The counts

Same as before: 584 works coded, 560 rated; 346 with genetic research, 509 with application, 320 with both.

| | works | negative | mixed | neutral | positive |
|---|---|---|---|---|---|
| both | 320 | 249 | 52 | 7 | 12 |
| research only | 26 | 18 | 3 | 1 | 4 |
| application only | 189 | 151 | 20 | 8 | 10 |
| neither | 25 | 8 | 3 | 13 | 1 |
| all rated | 560 | 426 | 78 | 29 | 27 |

The values are the judgement of **genetics as a whole**. In the first row they say nothing about either activity.

- Not rated: 24 works about nature and nurture only, coded without a portrayal.
- Neither: 19 works have no practitioner of genetics, 5 have genetic acts that no practitioner does or orders, and 1 has no genetic act.
- An act counts when a practitioner does or orders it and it was not stopped (`code/harm_cells.py`).
- `fields/` counts 766 storylines, not works: the 46 series coded in units count once per unit (252 units). Here a work counts once, and has an activity when any
  of its units has it. 319 works have both activities in one storyline; *Clone High* (tt0305011) has them only in different ones.

## What each judgement measures

| In the coding | What it is | Is it a portrayal of one activity? |
|---|---|---|
| `overall_portrayal` | how the work portrays "genetics as science and technology, as a whole" (`docs/agent_docs/sheets/B/judgements.md`, §10) | no: one per work or unit |
| `science_valence` | a copy of it, by rule D5 of `judgements_format.md`; equal in all 584 works and 252 units | no: despite its name, not about research |
| `intervention_outcome` | whether the genetics leads mainly to benefits or to harms | no: another question, and one per work |
| judgements of acts | whether the work presents an act as right or wrong | no: about acts, and many are not judged |
| `framing`, `purpose_valence` | how a practitioner is presented; what they seek | no: about people |
| warnings (`harm_problems/`) | fears the story raises | no: they can only be negative |

Portrayal and outcome are different questions, although they agree in 488 of 560 works: in 23 mixed works the outcome is negative.

The medical and nature works were coded with a later sheet (`runs/shared/sheets/B/`) that asks for one portrayal **per field**. It separates medical research from
treating, but it has a single field for genetics, so it does not solve this either.

## Can the judgements of acts fill the gap?

I put together the judged acts of each activity with the rule the project uses as a check (`judgements_format.md`, D2-D4), and tried it on medicine,
where the coders had given research and treating a portrayal each.

| Works of the medical lists judged for both | |
|---|---|
| all | 62 |
| the two portrayals differ | 36 (58%) |
| the acts give both back | 38 |
| the acts give both back, where they differ | 17 of 36 |

With the works of the other shared runs added: 85 works, 56 differ, and the acts give both back in 27 of the 56.

This shows two things. Giving both activities the work's single judgement would be a serious error: in medicine the two differ more often than not. And acts are no
substitute: they fail in half of the works that matter. In genetics there are further problems:

- For 80 of the 320 works, one activity or both have no act judgement that can be used.
- The acts judged are not a sample: the sheet asks for those that harm somebody or end somebody's story.
- The curator decided (2026-12-16) that the portrayal is a judgement and not a formula.

`act_balance_NOT_PORTRAYAL.csv` has the cross-table of the 320 works, only to look for examples. It must not be reported as portrayal.

## What v1 calls research and application is not quite that

An act is research in v1 when it is an experiment or seeks to know. Of the 1,116 acts of research, 812 have another purpose too (to cure, to make a
weapon) and 492 create or modify a being. Only 161 of the 346 works have an act done just to learn or to test, and 98 one that is also no experiment.
So an experimental gene therapy is research in v1 (*Tekken*).

Application is what is left: every other genetic act of a practitioner. Of its 2,675 acts, 948 (35%) only tell, hide or stop something, as when the professor of *The Fast White
Mouse* conceals that he rigged the race; 68 of the 509 works have no other kind, 65 of them among the 320 with both. And in *Skin* the geneticist's testimony is in neither activity, only the State's sorting.

This suits a count of harms, but judged on these lines "research" would be largely experimental application, and "application" partly talk. The pilot
defines both by what is done and lets an act belong to both.

## Examples

Read in the summaries and the coders' reasons. They show that the two views can part; they are not coded values.

Research better than its application:
- ***The Fast White Mouse*** (1961): the professor's bred mice are valid science and he is kindly; choosing a husband by his genes is laughed at.
- ***A Discovery of Witches*** (2018): the geneticists explain the creatures' decline and their evidence brings down a law of pure bloodlines. The
  culling of a diseased line is condemned, though it uses no laboratory genetics.
- ***Skin*** (2008): the geneticist's explanation is given as true, while the State's sorting of people by descent is condemned.

Application better than the research:
- ***Light Years*** (1987): a people live well on a nature they reprogrammed, and the film restores it; their experiments made the Deformed and the brain that nearly destroys them.
- ***Blade: Trinity*** (2004): the heroes' engineered virus saves humanity; the vampires' gene experiments are condemned, but only as a side joke.
- ***Mutant Ghost Wargirl*** (2022): the experiments on captives are condemned; a genetic treatment that helps the heroine is a minor good.

The second direction has fewer clear cases, and the last two are weak.

## Comparing with medicine and nature

| | judged on | can be set beside genetics? |
|---|---|---|
| medical research | its own portrayal, 89 works | the closest: harm in an experiment counts against it, as in genetics. But only with genetics as a whole |
| clinical practice | its own portrayal, 98 works | with care: harm by proper care is forgiven, and good care the story does not comment on counts as positive |
| natural history | its own portrayal, 97 works | with care: harm to animals or places counts only when the work faults it; no applied side was collected |

In medicine and nature a series is one episode; in genetics it is the whole series. The medical and nature works were found by their dialogue, the genetics works drawn
from the database. Part of the distance between research and practice in medicine comes from the kinder rule for care.

## What the paper can say

- How works portray **genetics as a whole**: 426 of 560 negative (76%), 78 mixed (14%), 29 neutral (5%), 27 positive (5%).
- How often they show each activity: 346, 509 and 320 works, giving the definitions: experiments or seeking to know, and every other genetic act.
- That medical research and clinical practice are portrayed differently, also within the same work, with the note on the rules.
- Harms and warnings by activity (`harm_problems/`), called that and never portrayal.

It cannot say that genetic research is portrayed better, worse or the same as its applications. The 26 works with research only do not answer it either: they are few, and
different stories from those with application only.

## Files

`works_by_activity.csv`, `portrayal_by_outcome.csv`, `medicine_test.csv` (one row per work with both medical fields), `act_balance_NOT_PORTRAYAL.csv`, `pilot_works.csv`.

Run: `uv run runs/explore/research_vs_application/audit.py`
