# The validation: 20 works, 48 beings, 12 blind coders (28 December 2026)

Three designs, two coders each: **standing** only, **events** only, **joint** (both sheets by one coder). The main run has not been launched.

## 1. Was it blind?
Yes. All 12 answers pass the format check. The audit failed at first, because the coders had a wider shell than the design meant (they could read files with `cat`). Every command and every result was then searched
(`private/audit_blind.py`): nobody opened a coding, a result, another coder's answers, the design, or the sheet they were not given; the only extra files are the episodes of their own series. For the main run
the shell must really be closed.

## 2. What works: the events sheet
Agreement is good on what happens and on how it is judged (kappa): escapes 0.91, rebels 0.92, harms its controller 0.96, used 0.90, confined 0.93; judgement of the making 0.90, of the use 0.80, of breaking away 0.73,
of harm to innocents 0.90, out of control as threat or liberation 0.94. Under or near the limit of 0.6: `use_attempted` (0.64), `made_for` (0.64), `blamed` (0.69): usable with care.

## 3. What does not work: "something"
The answers agree (by the work 0.85, at first 0.71), but **they are nearly all one answer or none**. Of 96 answers by the standing coders on the whole story: somebody 69, not shown 25, **something 2, both 0**. At first:
somebody 47, not shown 49, something 0. The new sheet asks for positive evidence that the work treats a being as a thing, and plot summaries hardly ever say so. This mends the pilot's fault (danger counted as being a thing)
by going too far the other way. As it stands, question A compares *shown as somebody* with *the files say nothing*, which may only measure how much is told. **The main run should not start with this sheet.**

`by_characters` (who in the story treats it as somebody) does work: 0.79, and its answers vary (all 21, divided 44, none 12).

## 4. Does it matter that one coder makes both judgements?
**Yes, but not in the way we feared.**

| Judgement left empty | Separate coder | Joint coder |
|---|---|---|
| Breaking away | 4% | 21% |
| Harm to a controller | 4% | 23% |
| Harm to innocents | 2% | 19% |
| Wronged | 11% | 34% |

The standing sheet teaches caution ("never infer from silence"), and joint coders carry it into the judgements. They **never** answered that breaking away is condemned (0 of 96), where separate coders did 12 times of 96. Separate and joint
coders agree less with each other (0.63 on breaking away) than two of a kind do (0.73 and 0.87). So joint coding is *consistent* and *different*: it would have wiped out the cases that could speak against the hypothesis.

| Breaking away approved, of those approved or condemned | Shown as somebody | Nothing shown | Difference |
|---|---|---|---|
| Separate coders, whole story | 88% of 8.5 beings | 0% of 4 | +88 points (62 to 100) |
| Separate coders, at first | 82% of 5.5 | 38% of 8 | +44 (−17 to 100) |
| One joint coder, at first | 100% of 6.5 | 100% of 1.5 | cannot be told |

With separate coders the link is there, so it does not *need* the same coder. But it rests on a dozen beings, chosen partly for being hard, and on the faulty "nothing shown". It is **not yet established**.

## 5. What should change in the sheets
1. **Standing.** `something` when the files tell enough of the being for its own side to show, and it appears only as a danger, a tool or a product; `not_shown` when they tell too little. It is the rule the events sheet uses for `no`, and that works.
   Danger stays no evidence *against* being somebody.
2. **Breaking away of an animal or monster:** four coders asked whether a mere disaster is `condemned` or `no_side`. Proposal: `condemned` only if the telling blames it; else `no_side`, with the danger recorded in its own field. This matters: these are
   many of the condemned cases above.
3. `judge_use` split into use and confinement (heroes jail, villains use).
4. `turn` only when both parts are shown; `not_shown` allowed when the event itself is not shown; loose by accident; who is the controller when a hero is captured.
5. **Your distinctions of 28 December:** two short questions, `claimed_as_property` (yes, no, not shown; by its maker, by others) and `body_taken` (its body, organs, genes or powers taken or used without its consent). They fit the events sheet with no new
   categories of warning.

## 6. The alternatives and their cost (416 works, 1,021 beings)
Measured: a session of ten works costs 1.98 units (standing), 2.62 (events), 2.85 (joint). The validation cost 30 units and moved the weekly counter 2 points; the pilot suggests half of that per unit, hence the ranges. One session takes 3 to 6 minutes, five at a time.

| Design | Sessions | Units | Of a week | Reliability | Independence |
|---|---|---|---|---|---|
| 1. One coder, both sheets | 42 | 120 | 4 to 8% | not measured in the run | none; loses the condemned cases |
| 2. Two coders, each both sheets | 84 | 239 | 9 to 16% | measured | none between the questions |
| 3. Separate coders, once | 84 | 193 | 7 to 13% | not measured in the run | full |
| **4. Separate coders, a third of the works twice** | 112 | 257 | **9 to 17%** | measured on about 140 works | full |
| 5. Separate coders, everything twice | 168 | 386 | 14 to 26% | measured everywhere; disagreements can be settled | full |

**Recommendation.** First a second validation of the changed sheets, separate coders only, on 10 of these works and 10 new ones: 8 sessions, 18 units, about 1% of a week. If "something" then varies and agrees, design 5 for the works where a being
breaks away or harms its maker (133 works, where the main question is decided) and design 3 for the rest: about 114 sessions, 262 units, **9 to 18%**, the same as design 4, with the second coding where it is most needed. Joint coding (1 and 2) is ruled out by section 4.
