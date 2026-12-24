# Feedback, scope-b23-c2

## Rules that were unclear
- tt0452718 (Surface), sheet, step 4 ("its own relevance to that storyline"): it does not say what
  to do when a storyline runs on an engineered being whose made nature plays no part in it (Miles
  and Nim). I chose `relevant`.
- tt0452718, "Relevance" ("A series is `central` when its genetic being or project is present
  throughout"): it does not say whether this holds when the being is revealed as engineered only
  late (S1E12 of 15). I took it to hold, since the origin is the mystery from the first episodes.

## Dossiers too thin to decide
- None. The dossier of tt0452718 places the work in scope, but its dialogue comes only from S1E13.
  It lacks the DNA barcoding (S1E3, tt0713696), the engineer's confession (S1E12, tt0713691) and the
  suspected human clone (S1E14, tt0713693). The founder is Kessler in the dossier and in S1E14, but
  "Koestler" in the S1E13 subtitles.

## Procedure
- `code/enrich_context.py <series> --episodes` marks each episode "dialogue" without its file path,
  and with an episode id it answers "no entry". I found the files by name in `cache/opus/texts/`,
  and read the lines of the script that build the path.

## Minutes per work
- tt0452718: about 2 minutes. The dialogue of the 15 episodes was searched by keyword and read around
  the hits, not read in full.
