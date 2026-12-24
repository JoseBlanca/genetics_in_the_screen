# Feedback, scope-b31-c1

## Unclear rules

- tt8489330, "Relevance": "a series is `central` when its genetic being or project is present throughout".
  It does not say what to do when the genetic thing (the drug Anthem) is present in most episodes but
  is called genetic only in a few (2, 10 and 12). I counted the presence of the thing, not of the genetic wording.
- Storyline relevance is "to that storyline", so all three came out `central`; episodes with little or no
  Anthem (5, 6, 7) and the three specials (14 to 16) are in no storyline.

## Procedure

- `code/enrich_context.py tt8489330 --episodes` says "dialogue" for each episode but prints no path. The files
  were already in `cache/opus/texts/<episode id>.txt.gz`; I found them by listing that folder. To find where
  they were, I also searched `code/subtitle_corpus.py` for its paths, which is not on the list of files to read.
- I read episodes 10, 12 and 13 in full, and searched the others by keyword.

## Dossier

- Enough to decide the groups. It cites dialogue of episode 10 only; episodes 2 and 12 also have explicit
  genetic dialogue (the drug "alters the user's genetics"; the Genetically Modified Soldiers).

## Minutes per work

- tt8489330: not timed.
