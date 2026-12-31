# Proposal: a pilot to judge genetic therapy on its own

2026-12-29. **Approved by the curator on 2026-12-29, with the two added rules, and launched.** Only the pilot is approved, not the other 72 works. This file names the works and what is expected of them, so **no coder may read it**.

**Question.** How do films and series portray genetic therapy itself, apart from the rest of the genetics in the same work? Today we only know that the 82 works with genetic therapy are 66% negative for *all* their applications. Clinical medicine is 17% negative.

## What the coder does

The sheet is [sheet.md](../../therapy/sheet.md). For each work:

1. **Sorts the acts that aim at health** into seven kinds. Treatments, prevention and organs made for a patient count as therapy.
2. **Judges the therapy, and separately the other applications**: positive, mixed, neutral, negative, not shown or cannot tell. Judging both gives a fair comparison inside each work, and the files are read only once.
3. **Says what the therapy's value would be without the harm that nobody is blamed for.** Medicine is coded more leniently than genetics on this point. This answer shows how much that matters.
4. **Says what the therapy does to the patients' health**, apart from what the work thinks of it.

The coders read the summaries and the coded acts. They do not see earlier judgements, my first sorting or this file.

## Works: 13 ([pilot_works.csv](pilot_works.csv))

| Work | Why it is there |
|---|---|
| *Rabid* | chosen: an operation to save a woman starts an epidemic. Does harm to others count against the therapy? |
| *Silent Rage* | chosen: doctors save a dying killer and make him nearly indestructible. Therapy and enhancement in one act |
| *Blade* | chosen: a doctor treats vampirism as a blood disease and cures herself; Blade refuses the cure. Is it an illness? |
| *The Amazing Spider-Man* | chosen: the same serum gives back an arm, makes a monster and is turned on a city |
| *I Will Follow You Into the Dark* | chosen: three siblings carry a gene for stomach cancer and face having the stomach removed. Is that genetic therapy? |
| *Parts: The Clonus Horror* | chosen: clones are raised to give organs to the rich |
| *Only Love* | chosen: a gene therapy that works. Does the sheet give a positive when it should? |
| *The Last Mimzy*, *Star Trek Into Darkness*, *Hammerhead: Shark Frenzy*, *Altered* | drawn at random from the other 76 works |
| *Vector* | I found only a remedy being sought: the answer should be "no therapy" |
| *Medusa* | only repairs of harm done by genetics: "no therapy" |

The last two also test my first sorting: if coders find therapy in them, the list of 82 has missed works.

## Steps

1. Two coders judge each work without seeing each other's answers. A third reader settles every difference.
2. The curator reads the 13 works in plain words, before any count.
3. If the rules change, the works they affect are coded again by new coders.

**Go on to the other 72 works if** the coders give the same value for the therapy in at least 10 of the 13, and the curator agrees with the readings. The bar is a guess, and 13 works give no percentages. The coders are the same model, so agreement shows that the question is clear, not that the answers are right.

## Cost

| | Works | Tokens |
|---|---|---|
| Pilot | 13 | about 0.6 million |
| The rest | 72 | about 10.5 million |

Estimated from the size of the files and what the recoding of research and application used (28.7 million for 291 works). Eleven million in all is more than the 6 million I first said: decision 2 adds 15 works and several are long series.

## Decisions of the curator (2026-12-29), now in the sheet

1. **Operations chosen by a genetic test** (*I Will Follow You Into the Dark*): not genetic therapy.
2. **Organs from clones** (*Parts: The Clonus Horror*): "that's medicine", so they are genetic therapy. The coders still give them their own kind, so the result can be shown with and without them.
3. **Repairs of harm that genetics did**: not therapy.
4. **Remedies sought, with no patient treated**: not therapy.
5. **Harm that a treated patient does to others** (*Rabid*): it counts against the therapy.
6. **What is an illness** (*Blade*): what the work treats as one.

**Two rules added because of decision 2**, approved by the curator:
- Harm to the clones who supply the organs counts against the therapy, as in decision 5.
- A new body or new organs only to live for ever, for somebody who is not ill, is not therapy (decision 6: ageing is not an illness unless the work treats it as one).

## To launch, once approved

`runs/therapy/run_pilot.sh`. It runs the coders blind, in separate sessions, checks their files, measures the agreement and sends the differences to the third reader. The scripts have been tried with made-up answers; they have not been through the project's code review.

## Results (2026-12-29), waiting for the curator's reading

- The coders gave the same value for the therapy in 12 of the 13 works (the bar was 10). Three works went to the third reader; only in *Vector* did the value of the therapy depend on it.
- Settled answers and reasons: [pilot_settled.csv](pilot_settled.csv). The works were mostly chosen, so they give no percentages.
- Leaving out the harm nobody is blamed for changed no value: where a therapy did harm, the coders found that the work blamed somebody.
- *Medusa* has a therapy that the first sorting took for a repair, so other works sorted as "only repairs" may have one too.
- It used 0.71 million tokens, not 0.6. At that rate the other 72 works would need about 12.5 million.

## The curator's reading (2026-12-29)

The pilot was coded with `runs/therapy/sheet_v1.md`; the rules below are in `runs/therapy/sheet.md`.

- **Deliberate only.** *The Last Mimzy* is therapy only if the healing is meant. It is: a scientist of the future sends Mimzy back to bring healthy DNA.
- **A cure for a disease that genetics caused is therapy** (*Vector*). This changes decision 3: what caused the illness "is a different matter".
- **Harm after a warning** is blamed on whoever went ahead.
- **Good that comes by accident** counts for the other uses of genetics, never for the therapy (*Spider-Man*: "they are doing research").
- **Organs in reserve** for healthy people are therapy.

**Confirmed by the curator (2026-12-29):** undoing a change made by genetics (an antidote to a mutation) is therapy; an untested treatment given to help a patient is therapy too. The group is therefore 125 works. The second round (`runs/therapy/round2`) is approved; the other works are not.
Then *Vector*, *Medusa* and *The Amazing Spider-Man*, which the new rules touch, are coded again by new coders.

**Size and cost after these rules.** With repairs the group is 125 works, not 82: 43 have repairs and none of the other therapies. At the pilot's rate the works still to code would need about 19 million tokens with repairs (114 works), or 13 million without (72 works).
In 32 of the 67 works with a treatment or prevention, every such act is marked as untested.

## Second round (2026-12-29): *Vector*, *Medusa* and *The Amazing Spider-Man* with the new rules

Two new coders gave the same answers to every question in the three works; a third reader settled only the kind of two acts in *Medusa*. 0.23 million tokens. Answers: `runs/therapy/round2/`.

- *Medusa*: therapy positive, other uses negative, as before.
- *Vector*: still no therapy. The files do not say that the treatment the patients respond to is genetic.
- *The Amazing Spider-Man*: therapy mixed (it was negative), because the antidote now counts. Other uses mixed.

**To confirm:** whether an antidote that only undoes the harm of the story's own therapy can balance it. The rule used for genetics as a whole says no; then *Spider-Man* goes back to negative.

**The curator, 2026-12-29:** an antidote does **not** balance the harm of the same story's therapy; and all the works are to be coded, whatever the weekly limit.

## The full run (`runs/therapy/main`, launched 2026-12-29)

123 works, two coders each, about 20 million tokens; list and reasons in [main_works.csv](main_works.csv). `sheet_v1.md` is the pilot's sheet, `sheet_v2.md` the second round's, `sheet.md` the full run's.
- The 114 works of the group not in the pilot, and *The Amazing Spider-Man* again, which the last rule touches.
- 8 films or episodes drawn from the 43 where the first reading found health acts but no therapy, to see how many it missed. They are not part of the group unless therapy is found.
- Films and episodes first, then series. If coding goes on under the bar of agreement (three in four), or a check fails, the run stops.

**Finished on 2026-12-29:** [results.md](results.md).
