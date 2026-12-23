# Feedback of scope-b18-c2

## Rules that were unclear
- tt0172086, storylines: the sheet does not say whether a biochemical by-product of a genetic
  project (the healing enzyme, episodes 4 and 5) is a storyline of its own or part of the main one.
  I did not list it apart, and recorded the doubt.

## Dossiers too thin to decide
- None. The tt0172086 dossier quotes dialogue only from episode 2; I searched the dialogue of all five
  episodes and read passages of episodes 3, 4 and 5 for the nature versus nurture question.

## Procedure
- `code/enrich_context.py tt0172086 --episodes` marks the episodes as having dialogue but gives no file
  path, and running it on an episode id answers "no entry". The files are
  `cache/opus/texts/<episode id>.txt.gz`, already extracted. I found the location by searching
  `code/subtitle_corpus.py`, which is not on the list of files to read.
- The dossier says that Dawnay dies in episode 5 (from Italian Wikipedia). I did not check it in the
  dialogue; the decision does not depend on it.

## Minutes per work
- tt0172086: not measured.
