# R013, phase 1: protocol of the exploratory reading

Written 31 December 2026, after the audit of coverage (`audit.py`) and **before** the sample was drawn or any story was read for sympathy. Its fingerprint is in `frozen_protocol.sha256`. Later changes are listed at the end of `README.md`, not here.

One reader (Claude), no second reader. This tests whether the question can be answered with the files. It estimates nothing about fiction.

**Prior exposure.** Before writing this the reader had seen `chain.md`, `main_results.md`, `position_harm_and_mind.md` and `standing.md`, so knows the general results on recognition and endorsement, and the verdicts on the works those reports name. Works named there are not drawn.
The reader also knows some films from general knowledge. That knowledge is no evidence here; where it may have leaned a reading, the notes say so.

## 1. The frame
Pairs scientist-being in `chain_cases.csv` with `made_it`, matched to the being coding, where the scientist personally carries out an act that creates or really changes the being, in the storyline of that act.
Left out of the draw: works named in the three reports, works whose verdicts were seen during the audit, and works withheld because of blind checks by the curator that are not finished (their number and names are not given, so as not to spoil them).

## 2. The draw
Seed 20261231. Inside each work its pairs are put in random order; the first one places the work in a cell: format (film, series, episode) × being (human, not or not wholly human) × (created, changed). Two works are drawn from each of the 12 cells: 24 works. An empty place is not filled from another cell.
Escape, recognition and framing are not used in the draw. The mix is reported afterwards.

## 3. What is read
A packet per work: dossier and enrichment, without the sections and lines that give our own reading of tone ("Framing and tone", "How the work presents them", "Message about..."), the plot text of the web sources, and the dialogue file where there is one. The packet names the pairs in their drawn order and nothing else about them.
Critics' opinions in the files are not evidence of an invitation unless they describe what a scene shows.

## 4. The unit: one conflict between one scientist and one being
All four are needed, each with a reference to the files:
1. what the scientist wants from, for or by means of the being;
2. what the being wants, or what is plainly good or bad for it (for an animal, shown by what it does or undergoes);
3. the two cannot both be had in the situation told;
4. the scientist's own act, demand or refusal puts them at odds. If only an employer, keeper or third person does, it is not their conflict.

- `yes`: all four. `no`: the files tell enough, and the interests agree, or the conflict is with somebody else. `uncertain`: one of the four is not told.
- **Not enough by themselves:** an escape, a fight, a villain, a disagreement, harm.
- `orders`: `own` · `ordered` · `both` · `not_told`.
- **Which conflict.** Pairs are examined in their drawn order, three at most, until one is `yes`. If that pair has several conflicts, the **first in the order of the story** that meets the four conditions is taken, however quiet it is. Every pair examined is listed. Only `yes` goes on to section 5.

## 5. The reading, for each party apart, with the same criteria
The question: **does the telling invite us to care about what this conflict is like for this party?** Not: is the party right?

| Answer | When |
|---|---|
| `sympathy` | at least one cue S, no cue D that weighs against it |
| `distancing` | at least one cue D, no cue S that weighs against it |
| `ambivalent` | cues of both kinds about the same phase of the conflict |
| `no_invitation` | the files tell with detail a scene of this conflict where the party's experience could show, and there is no cue of either kind |
| `insufficient` | they tell no such scene, or in a line, or everything turns on what only image, voice or music would show |

**Cues of sympathy**
- **S1** what the party feels in the conflict (fear, grief, longing, remorse) is told and given room: it is dwelt on, spoken at length, returned to.
- **S2** somebody the telling sides with responds to it with care or pity, and events do not show that as naive.
- **S3** a reason that makes the party's position humanly understandable (loss, love, coercion, need) is told as true, not exposed as a pretext.
- **S4** its loss or defeat in this conflict is told as a sad thing: mourning, farewell, regret.

**Cues of distancing**
- **D1** its feelings or claims are mocked, or shown to be false or self-serving.
- **D2** its suffering or defeat is told as a joke, a relief or a satisfaction.
- **D3** it is shown enjoying or untouched by the other's pain, in a scene of this conflict.

**Never a cue, for either party:** being right or wrong; being called hero or villain; harm done; harm suffered, when it is only reported; point of view or time on screen; being recognised as somebody; dying; being punished; being human.
A cue needs a scene and a quotation or a described fact. A plot summary's own adjectives ("tragic", "cruel") are not one.

**Strength:** `clear` (two cues from different scenes, or one that the files spell out) or `weak`.
**Time:** the answer at the `start` of the conflict and at its `end`, and overall. If the files do not allow one, `insufficient` there.
**Rival reading:** the best other answer, with its evidence, for every party.
**Viewing:** `yes` if image, voice or music could change the answer. **Silence of the film and silence of the files are kept apart:** `no_invitation` needs a scene told with detail; otherwise it is `insufficient`.

## 6. The two together
- `shared`: sympathy for both in the same phase. `switching`: it passes from one party to the other between phases. `being_only`, `scientist_only`: sympathy for one, and the other is `distancing` or `no_invitation`. `neither`: both `distancing` or `no_invitation`.
- `mixed`: at least one is `ambivalent` and the other can be told. `cannot_tell`: either party is `insufficient`. **Sympathy for one and `insufficient` for the other is `cannot_tell`, never "one side only".**
- Shared or switching sympathy may suggest tragedy; it is not called tragedy here.

## 7. Only after the readings are frozen
Link the settled verdicts: on the scientist (framing), on their act, on the being, on the breaking away, and the sign `perspective`. For each, note whether it concerns the same actor, the same act and the same conflict. A verdict on another act or on the whole person is not a verdict on this conflict: it is `not comparable`. Nothing comparable: missing.
