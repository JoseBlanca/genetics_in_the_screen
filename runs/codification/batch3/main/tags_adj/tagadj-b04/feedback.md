# Feedback, tagadj-b04

21 tags in 10 works: rule kept 3, tagger kept 18.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `human_experimentation` | 1 | 4 |
| `gene_therapy` | 0 | 3 |
| `genetic_discrimination` | 0 | 2 |
| `human_enhancement` | 0 | 2 |
| `eugenics` | 1 | 0 |
| `donor_conception` | 1 | 0 |
| `genetic_engineering`, `mutants`, `nature_nurture`, `predictive_testing`, `hereditary_disease`, `dystopia`, `animal_experimentation` | 0 | 1 each |

## Where the rule misfires

- `human_experimentation`: fires on consenting volunteers who are harmed, on an emergency cure, on a self-experiment and on the dead as cell sources.
- `gene_therapy`: `biologic` plus `heal` catches vaccines and serums; it misses an engineered virus given to patients when the act is coded `use`.
- `human_enhancement`: misses giant clones made as superior beings, and takes an accident in the backstory.
- `dystopia`: misses a closed community that is the story's whole society when the time is contemporary.

## Definitions that were hard to apply

- `eugenics`: does a master race cloned from one specimen, meant to rule others, count when no rule is set on how the others reproduce? I said yes (tt0832421).
- `genetic_discrimination`: how far does it follow from `eugenics`? I asked for someone shown treated by heredity (tt0713866: no).
- `donor_conception`: does genetic material used without a willing donation count? I said yes, for the search between child and genetic mother (tt0756509).
- `human_experimentation`: "to learn something" excludes a captive changed by force for another end (tt0832421: no).
