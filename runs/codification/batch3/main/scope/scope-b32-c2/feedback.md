# Feedback, scope-b32-c2

## Unclear rules

- tt14906826, "Relevance" in `evaluate_titles.md`: "A series is `central` when its genetic being or
  project is present throughout (a clone villain, lab-made mutants)". It does not say whether presence
  is enough when the heroes are the genetic beings but most episodes make nothing of it. The film
  rule (`relevant` when the genetics only sets up the premise and the plot is about something else)
  would pull the other way for season 2. I applied the series rule: central.

## Dossier

- tt14906826: too thin to decide the relevance. It says that no source details genetic storylines
  beyond S1E3, but the dialogue of S1E8, S1E9 and S1E10 shows that the season's main conflict runs on
  the modified genetic enhancement machine (S1E5 also uses it). Worth adding in the enrichment.

## Procedure

- `enrich_context.py <series> --episodes` marks the episodes as "dialogue" without giving the path, and
  run on an episode id it answers "no entry". I found the files at `cache/opus/texts/<episode id>.txt.gz`
  by a file search and by a search for the path in `code/enrich_context.py` (matching lines only).
- What was read: S1E3 in full; S1E10 in full; S1E5, S1E8 and S1E9 from about line 50-60 on; the first
  80 lines of S1E1. The other 14 episodes were only searched for genetic terms, not read.

## Minutes per work

- tt14906826: not timed; a few minutes.
