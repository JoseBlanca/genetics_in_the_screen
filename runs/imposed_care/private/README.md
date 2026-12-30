# Imposed care in psychiatry and psychology: result of the pilot (30 December 2026)

Part of R004. The rules were fixed before coding (`plan.md`; `shasum -c rules.sha` confirms that
the sheets, prompt, plan and sample did not change). Figures: `output.txt`, from `results.py`.

**Closed by the curator on 30 December 2026: the full round will not be run.**

## Result

16 works, 71 acts (42 of psychiatry, 29 of psychology), each read by two blind coders for the
facts and two others for the film's view.

| Criterion fixed beforehand | Result | Met |
|---|---|---|
| Main stance of the patient alike in at least 80% of acts, overall and in each field | 61 of 71 (86%); psychiatry 34 of 42 (81%), psychology 27 of 29 (93%) | yes, narrowly in psychiatry |
| The definitions of imposed care differ in at least 10% of the acts that serve the patient | 1 of 40 acts (2%) for one coder, 2 of 42 (5%) for the other | no |

Among the pilot's acts, changing the definition moves 1 of 40 for one coder and 2 of 42 for the other, all in psychiatry and all about deceit within an accepted treatment. No impostor who means to help occurred, so that difference was not tested. **The old sorting itself differs more from the new facts:** 8 of 37 acts for one coder and 8 of 39 for the other change sides, 7 of them the same. In most, the patient is unconscious or the reaction is not told; the old sorters called that imposed and the new coders left it open.

**So the sheet works, but the pilot does not show that the old splits can be compared as they are.**
The plan's second criterion looked only at definitions applied to the new facts. An earlier version
of this page drew the wrong conclusion from it; the code review of 30 December 2026 found it.

## Limits

- The pilot is small. The works were chosen to cover the kinds of force, so no share in it
  estimates a share in all the works. With 1 or 2 differing acts in about 40, a true rate near
  10% cannot be excluded.
- Both thresholds were guesses.
- All coders are the same language model. Agreement between them is not evidence of validity, and
  no person has read these acts.
- The kind of force differs between psychiatry and psychology: always say which kind is counted.
- The film's view by stance is too thin to support any claim (at most 6 works in a cell).
- The comparison with the old sorting was not in the plan. It mixes differences of rule with
  ordinary variation between coders, and the sample is not representative.

## Cost

1,263,122 tokens, against about 0.8 million announced: an overrun of more than half. At this rate
(about 79,000 per work) the full round would cost about 8.4 million.

## If the sheet is used again

Rules it lacks, from the coders' notes:

1. A treatment given "without consent", with no word on whether the patient knew or resisted.
2. Force that is shown (straitjacket, shock collar) with no reaction told.
3. A refusal known only from a later revolt or escape: how far back it reaches.
4. People assessed in jail: pressed or not stated.
5. Opinions given to colleagues or in court: not told, or no patient.
6. What to write in the other fields when there is no patient.
7. Who the patient is when parents are counselled about a child.
8. An impostor as the one who imposes.
9. `none` against `not_told` for the patient's outcome.
