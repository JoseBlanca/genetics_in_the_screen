# Feedback, scope-b28-c2

## Unclear rules
- tt2937900 (The Knick): the sheet asks for each storyline's relevance "to that storyline (an arc, or
  a single episode)". An arc about eugenics is then always `central` to itself. I read it so
  (storyline `central`, series `relevant`).

## Dossier
- tt2937900: enough to decide. It starts the arc at episode 2.4, but the dialogue of 2.3
  (tt3923562, "The Best with the Best to Get the Best") already has the scene where two eugenics
  teachers draw Gallinger in, and the episode title is a line from it. I included 2.3.
- No enrichment file and no episode dossiers existed. The dialogue of all 20 episodes was searched
  for heredity and eugenics terms, and the passages around the relevant hits were read, not the
  full episodes.

## Procedure
- `enrich_context.py --episodes` marks an episode as having dialogue but does not print its path;
  the files are `cache/opus/texts/<episode id>.txt.gz`. To find this out I ran
  `subtitle_corpus.py get --help` and searched the text of `code/subtitle_corpus.py`, a file outside
  my reading list. Printing the paths would avoid it.

## Minutes per work
- tt2937900: not timed.
