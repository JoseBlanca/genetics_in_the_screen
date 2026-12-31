# Feedback: judgements-b01-c1

Works: tt0017621, tt0020635, tt0046416, tt0044344, tt0049236.

## (a) The sheet

- **§2 J4, a redeemed violator who also bears a tension** (Alraune in tt0020635 and tt0044344, Frank in tt0044344). The Yes column says "not pre-filled: judge it"; the question column says "their other entries still carry". I followed the second and kept the value carried by the tension. State which wins.
- **§4, relations cited on a losing pole** (tt0046416, Cathy and George's marriage). The entry cites the marriage on the pole against the donor, so it carries `contested`, although the marriage is what the work wants saved. I overrode it to `endorsed`.
- **§6 and §9, lay people who argue for insemination.** "Clearly argues for one" makes George and Cathy's mother (tt0046416) and Frank (tt0020635) practitioners of `reproductive`, while "a partner who only consents is not". A partner who argues falls between the two; I counted George.
- **§9, a lay helper** (Franz, tt0017621). He fetches the woman and begs the professor to stop. One direction cannot say both; I gave `1` with `contested`.
- **§9 D5 and D6, violence by a maker** (tt0017621 action 14, tt0044344 action 19). "Controlling its product" gives `1` and jealousy gives `0`. I followed the coded purpose, `control`, toward `genetic`. The same doubt holds for forbidding a marriage (tt0017621 action 8 `0`, by its purpose `preserve`; tt0044344 action 5 `1`, by `control`).
- **§9 D5, a maker hiding the origin from the being made** (tt0017621 action 5, tt0020635 action 7). The hiding cases concern a programme or a crime, not the being itself. I gave `1` toward `genetic` and `reproductive`.
- **Fields that are only a `mention`** (`genetic` in tt0046416, `medical` in tt0044344). §0 gives values only for fields that drive the story, but the fact coding and the prompt list these. I gave every value.
- **§10, `portrayal` when the presentation is unknown** (tt0049236, `reproductive`). A benefit is reported and nothing tells how the film shows it. I chose `neutral`; `positive` is the alternative. A row for this case would help.
- **§10, `weighs_people_first` for lay practitioners** (Cathy, George, her mother, Barbara): the question fits them badly.

## (b) Scientist descriptions

- Enough material: ten Brinken in the three films, Petersen, Dr. Wright, Schillinger. Six sentences were tight for ten Brinken.
- Too thin: Dr. Farrell and Miss Mason (tt0046416), Kolb's assistants (tt0049236), Frank as a doctor (tt0044344), Barbara as the one who has the insemination (tt0049236). Their descriptions say what is missing.
- Three to six sentences fit the main figures. For minor ones, one or two would do.

## (c) Facts and conflicts

- tt0046416: the actions have no order 12 (11 is followed by 13).
- tt0017621: action 11 (Alraune's revenge) is in no entry, so its value is my reading. Franz is an agent of action 3 but a violator in no entry.
- tt0020635: IH is `endorsed` only through a pole of MT-D3, though no line speaks of heredity. The motive for the arrest differs between sources.
- tt0044344: action 11 joins three deaths, and Mohn kills Gerold; `medical` is listed as a field but has no action. IN is `open` in the facts, while the entry MV-received_order treats the making as a wrong.
- tt0049236: the insemination (action 12) has no agent and is in no entry's acts. The ending comes from a television version without the insemination.

## (d) Minutes per work

I read and coded the five works as one batch, so there is no separate time for each. From the first recorded clock reading, taken after the sheet and the files of tt0017621 were read, to the first clean check it took 5 minutes: about 1 minute per work, plus the unrecorded reading before it.

## Method

The files are written by `scratch/build_alraune.py` and `scratch/build_couples.py`, which stop on a missing action, participant, relation or entry, or on an evidence quote that is not in the dossier or the enrichment. `codify.py check` reports 0 files with problems.
