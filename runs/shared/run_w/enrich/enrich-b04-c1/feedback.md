# Feedback, enrich-b04-c1

## Titles

| Title | Files | Sources |
|---|---|---|
| tt0115320 The Pretender: Project Mirage | dossier, enrichment | Good: full dialogue of 4.19 and 4.20, wiki recaps |
| tt0166453 Oh Baby: Tracy's insemination | dossier, enrichment | Enough for the acts and the ending; no dialogue. Two reviews of the pilot are new |
| tt0312151 Juana la virgen: the insemination by mistake | dossier, enrichment | Much better than before: chapter guides for all 153 chapters |

## Unclear or did not fit

- The story file of *Juana* says that the end of the arc is not told. It is: an archived TV.com guide covers every chapter. The older evidence in `run_c` needs correcting (the list is in the enrichment file): the hired surrogate Rosa, who conceived and miscarried; the destroyed sample; Dr. Monsalve's part; the birth of a girl; the last scene.
- The command shows these story titles as "film" and does not list the dialogue under the episodes' ids. For *The Pretender* it lists only `tt0115320.txt.gz`, which is the first episode of season 4 and not this story. The right file is `tt0678129`, which also holds 4.20.
- The story file of *The Pretender* names 4.19 and 4.20 only; Mirage is announced in 4.16, 4.17 and 4.18 (tt0678119, tt0678098, tt0678071).
- `webget.py` prints the URL line to the error stream, so a page saved with `>` lacks it. I added it by hand.
- The brief limits quotes to two consecutive lines, but subtitle lines are fragments of sentences.

## Too thin

None too thin to say what the acts are and how the story ends. *Oh Baby* and *Juana la virgen* have no dialogue, so how the doctors speak is unknown.

## Minutes per title

Not timed per title. The three were worked on together, in about ten minutes in all.

## Questions for the curator

- *Oh Baby* 2.22 (tt1007677): an employee tracks down the name of Tracy's donor by computer. I put it in one paragraph after the story, because the story file ends at the birth. Should it be part of this story?
- *Juana la virgen*: Rosa's insemination as a hired surrogate is an act of its own, planned and successful. I gave it its own row in this story. Is that right, or is it only the background to the mistake?
