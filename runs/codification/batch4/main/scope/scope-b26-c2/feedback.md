# Feedback, scope-b26-c2

## Unclear rules

- **tt2429840 (Seed), donor-father comedies.** The table row for `nature_nurture` gives *Delivery Man*
  as an example, but the ruling "Biological versus social parenthood" puts a story only about who
  counts as family in no group. The sheet does not say what makes *Delivery Man* pass the second
  rule, so it is unclear whether a similar premise is enough.
- **A series where one episode asks the question.** "Main topic of the story" is clear for a film.
  For a series, the rules do not say whether one episode's subplot (the I.Q. test in 1.2) is enough.
  I read it as the main topic of the series as a whole.
- **Dossier wording.** The dossier says the series "qualifies through the curator's ruling on
  biological versus social parenthood". It does not mention the *Hamara Khandaan* restriction, and
  it can steer the checker.

## Thin dossiers

- tt2429840: enough for the premise, but it quotes dialogue from 1.4 only. No episode dossiers or
  enrichment file exist, and 2.8, 2.9, 2.10, 2.12 and 2.13 have no dialogue. 1.2 and 1.13, read in the
  dialogue cache, were the most useful for the decision.

## Procedure

- `enrich_context.py <series> --episodes` says "dialogue" for an episode without giving the file
  path. The paths are `cache/opus/texts/<episode id>.txt.gz`. I listed the file names there and
  searched the script for its path lines to confirm it, which is a small step beyond the reading list.
- While locating the scope section I also saw the `##` headings of `evaluate_titles.md`, not the
  text of the other sections.

## Minutes per work

- tt2429840: not timed; roughly 5 minutes.
