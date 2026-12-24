# Feedback, tagadj-b08

17 tags decided in 10 works: rule kept 6, tagger kept 11.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `genetic_engineering` | 1 | 3 |
| `nature_nurture` | 1 | 1 |
| `mutants` | 1 | 1 |
| `evolution` | 2 | 0 |
| `genetic_discrimination` | 0 | 2 |
| `human_experimentation` | 1 | 0 |
| `donor_conception` | 0 | 1 |
| `engineered_pathogens` | 0 | 1 |
| `hereditary_disease` | 0 | 1 |
| `cloning` | 0 | 1 |

## Hard to apply

- `genetic_engineering`: the sheet sends a germ "made with no genetic method told" to `engineered_pathogens` only. "Bio-engineered" (Medusa) and "engineer a bacteria" (Flashburn) fall there, but the fact technique `engineering` fires the rule. Is the word "engineered" alone a genetic method?
- `evolution`: is the characters' word enough? I kept it where an event depends on it (a virus that must "finish evolving") and not where it is a slogan ("new stage of evolution").
- `mutants`: the definition does not say whether a mutated microbe counts. I read "a mutation as the source of traits" as covering it.
- `human_experimentation`: harvesting captives for material is not named. I took it as no, by the "to learn something" test.
- `cloning`: "bringing back a lost kind" makes it yes with no method told, which the rule cannot see from the technique.
- `nature_nurture`: unclear whether an infection passed on at birth is heredity (Blood).

## The rule

It ignores centrality (backstory acts, single remarks). It reads trait `ancestry` plus `disease` as a hereditary disease when a weapon only targets by species, and any `assisted_reproduction` with a third party as donor conception.
