# What drives the stories

Made by `uv run code/analysis/story_drives.py` on 2026-12-20, from `works.csv`, `conflicts.csv`,
`actions.csv` and `participants.csv` in `results/codings/` (the trial100 coding,
`runs/archive/codification_trial100`: sheet B with decisions 22-32; the genetic-test rule of
2026-12-18 not applied). Asked for by the curator, 2026-12-20: the commonest tensions and dramatic
drives. Analysis only: nothing here goes into the coding.

| file | what |
|---|---|
| `conflicts.svg`, `conflict_counts.csv` | the works with each conflict, central or not |
| `family_counts.csv` | the works with any violation, any tension, any question of who we are |
| `motives.svg`, `motive_counts.csv` | the works where each motive appears, in four sets of acts |

## How it is counted

- The unit is the work: a conflict or a motive counts once per work, however often it appears. A
  work has several, so the counts add up to more than the works.
- 91 works coded in full, among them one with no conflict (*Darkness Ascending*). The 7 tags-only
  works are left out.
- A conflict is central in a work when any of its entries is; for a series, in any storyline. So a
  series has more chances: a tension is central in 11 of the 16 series and in 21 of the 75 films
  and episodes. The `not_series` columns count the films and episodes alone, each beside its own
  number of works.
- The three groups are made from the four families of `docs/theory/6_tensions_and_violations.md`,
  §1.2: harm by nature counts among the violations, ways of knowing among the tensions.
- "What makes us what we are?" (AC-H1) includes claims the story never contests (heredity simply
  asserted): in 15 of its 43 works all the entries are of that kind, and in 7 of the 31 where it is
  central all the central ones are.
- Motives are counted where they are stated, so every count is a minimum: 32% to 43% of the acts in
  each set have none stated (`n_acts_not_stated`). `n_works_never_stated` counts the works where no
  act of the set has one.
- Acts whose motive is `not_applicable` (71, nearly all of no will: a pathogen, parents passing on a
  variant) are left out. Each set's denominator is the works with at least one act left in it.
- "All genetic acts" are those of the facts sheet (§5.4): also tests, the telling or hiding of
  genetic facts, and confining or killing someone for their genes. "Making or altering" are the acts
  genetic in themselves: `create`, `modify` and `transmit`.
- The sets of protagonists and antagonists have all their acts, genetic or not. A person's role is
  the one they have in the act's storyline. An act by a protagonist and an antagonist together
  counts for both. When the story disputes who did it (12 acts), the act counts for a role only if
  all the candidates have it.

These choices are Claude's, not yet ruled on by the curator. The codings come from agents. The code
was reviewed on 2026-12-20 and the counts worked out again independently.
