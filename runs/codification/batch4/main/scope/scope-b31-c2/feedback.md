# Feedback, scope-b31-c2

## Unclear rules

- tt4276624, "A series is `central` when its genetic being or project is present throughout": it does
  not say what to do when the genetics is present throughout but the main villains (Brainiac, Zod)
  are not genetic. By the "what happens without it?" question the series leans to `relevant`; by
  the series rule it is `central`. I followed the series rule.
- tt4276624, `eugenics`, "controlling who is born": it is not clear whether state-arranged pairing
  and machine births count when the improving aim is stated mostly outside the dialogue (press
  source in the dossier). I counted it.

## Thin dossiers

- tt4276624: enough to decide the groups, but it leaves out the Vara Protocol, the clones (Nyssa,
  Lyta) and the Vara gene, all in the dialogue. There are no episode dossiers and no enrichment
  file, so the episodes of each storyline come from keyword searches of the dialogue and may be
  incomplete (for example, episodes where Lyta's clone appears before she is revealed as one are
  not listed).

## Procedure

- `code/enrich_context.py --episodes` marks episodes as having dialogue but does not print the file
  paths; they are in `cache/opus/texts/<episode id>.txt.gz`. To find them I searched
  `code/subtitle_corpus.py` for its paths, a file outside the reading list.

## Minutes per work

- tt4276624: not timed.
