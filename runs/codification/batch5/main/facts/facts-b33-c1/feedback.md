# Feedback of facts-b33-c1

Work: tt9686194, War of the Worlds (one storyline, 46 actions).

## (a) Rules that were unclear
- **Order in a time loop (G6, S2).** The invaders descend from a pair who have their children after the invasion ("They are the Adam and Eve of the alien race", 2.7). "The order they happen in the story world" has two answers. I followed the invaders' own past (founding first, `backstory: yes`), so that their acts can cite it in `caused_by`.
- **`prevent` or `damage` (A1, A3).** Bill kills Emily "so that she and Sacha never found the invaders' people" (2.8). A1 comes first and gives `prevent`; A3 says that a killing is always `damage`. I coded one `prevent`, with Emily's death as an outcome.
- **An experiment that silences genes (§5.2).** Bill's virus uses "RNA interferers that shut down the genes that cause insulin" (2.2). The sheet asks for a second action, `modify`, when the experiment changes the subject's genes; it does not say whether silencing counts. I coded the `use` alone.
- **Tissue taken to counter an inherited illness (§5.4).** Stem cells and blood are ordinary medicine, but here the donors are chosen by ancestry. I marked `by_heredity: yes`, with technique `none` for the babies and `biologic` for Tom's blood.
- **The same person in two timelines.** No rule says whether this is one participant or two. I coded one Emily and two Toms.

## (b) Values the lists did not have
- None that needed a proposal. `story_end` has no fate for a line that is made never to exist; I used `death`.

## (c) Where the sheet did not decide, ranked
1. The place of the founding pair's `transmit` in a time loop.
2. `prevent` or `damage` for the killing of an ancestor.
3. Whether gene silencing is a `modify`.
4. Participants who exist in several timelines.
5. The cause of the invaders' illness, on which the characters disagree: the inherited diseases (coded) or Bill's virus.

## (d) Units too thin to code
None: the work is not coded in units.

## (e) Minutes
- tt9686194: about 8 (estimated: the clock was first read after the series files; from then to the last validation it ran from 07:07 to 07:12).
