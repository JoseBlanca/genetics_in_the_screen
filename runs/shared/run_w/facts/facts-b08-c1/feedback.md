# Feedback, facts-b08-c1

## (a) Rules that were unclear

- **Hormones and tests in a fertility treatment** (tt16379898, "Dr. Barry has adjusted her hormones twice without success and then done intrauterine insemination"). §2.1 makes treating infertility `medical` and a step of an IVF `reproductive`; drugs and tests given by the same doctor between the two are not placed. I coded those before IVF as `medical`, and the injections of the IVF cycle inside its `create`.
- **`practice_status` of an inquiry by a clinician** (tt1566529, Kiyokawa finds out who Midori is). The sheet gives `not_applicable` to an inquiry by someone who is no clinician. When a clinician inquires, though not as part of the practice, the validator refuses `not_applicable`; I wrote `not_stated`.
- **`practice_status` when the performer is unnamed.** The sheet says that an unnamed person is a human agent; the validator warns when the agent is `not_stated` and the slot is not `not_applicable` (tt0418676 action 2; tt1566529 actions 4 and 6). I followed the sheet and left the warnings.
- **Declining surrogacy** (tt11731984, "Kannadasan proposes surrogacy; Prabhu chooses adoption"). Surrogacy is of no field by itself, so it is unclear whether the rule on refused reproductive techniques reaches it. Not coded.
- **A donor chosen for health and ancestry when `genetic` is settled as a mention** (tt11731984, "Kannadasan chooses Prabhu on his health and family history"). The insemination is itself an act of the driving field; I added `genetic` to it, with `selection`.
- **An abortion after which the child lives a few minutes** (tt1566529, the Amaris). `prevent`, but the child is a concrete being with an ending; I gave it the role `affected`, not `prevented`.

## (b) Values needed that the lists did not have

None was needed enough for a proposal. The nearest: `success` has no value for an act whose result the film leaves untold as its ending (tt1629295, the insemination): `not_stated` covers it.

## (c) Most important places where the sheet did not decide, ranked

1. tt11731984 action 8: whether choosing a donor by family history makes the insemination genetic.
2. tt1566529: who fathered the twins (sources disagree); no relation coded. Who performed the IVF is untold; Rie, who arranged it, is the agent.
3. tt16379898 actions 1 and 3: `medical` or `reproductive`.
4. tt16379898 action 9: whether the husband's reluctance is a `warning` that the second attempt defies.
5. tt1566529 action 4: the closing of the clinic as a `halt` with no author, reason or completion told.
6. tt1629295 action 8: insemination or IVF; the sources use both words.

## (d) Units of series too thin to code

No series in this batch. Among the films, tt0418676 is thin: no ending, no performer, no birth stated.

## (e) Minutes per work

By the clock, from reading the dossier to the validator's run, rounded; the reading of the sheets is not included.

| Work | Minutes |
|---|---|
| tt16379898 | 2 |
| tt11731984 | 2 |
| tt0418676 | under 1 |
| tt1629295 | 1 |
| tt1566529 | 2 |
