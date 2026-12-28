# Feedback, scope-b20-c2

## Rules that were unclear (tt0318913)

- **§4.2, groups of a long series.** `nature_nurture` must be "a main topic of the story", but §5 says that
  `groups` are "for a series, across the whole run" and that a field that drives one storyline drives
  the series. The sheet does not say whether the same holds for groups. S6E23 asks the question
  outright; the other 156 episodes hardly do. I included the group. The same doubt touches `eugenics`
  (S3E24) and `forensics` (S1E19).
- **§3 and §4.3, "present throughout".** The heroes are mutants in every episode, but genetic acts occur
  in about 30 of 155 dialogue files. It is not clear whether mutant heroes are enough for `central`.
- **§3, one episode in a long series.** By the rule, one episode (S1E20, `nature_study`) makes a field
  `relevant` in a series of 157.
- **§4.4, a test the character fails.** The clone betrays the family and then softens; the sheet has no
  rule for an answer given halfway (`nurture` or `both`).

## Thin dossiers

- tt1465790 (Mayhem from Mutant Island) has no dialogue and one source; it was left out of the
  storylines because no making of mutants is documented.
- tt38607298 (Turtles Forever) has no dialogue; it was judged from its episode dossier alone.

## Practical notes

- `enrich_context.py --episodes` says that an episode has dialogue but gives no path. I located the files
  by name, in `cache/opus/texts/<id>.txt.gz`.
- The dialogue of S3E1 to S3E11 is filed one episode off, as the enrichment file says; storylines use the
  ids of the episode dossiers.
- Seasons 5 and 7 were checked by word search only.
- `scratch/count.py` counts the field words per episode.

## Minutes per work

- tt0318913: about 3 minutes (clock time, 21:15 to 21:18).
