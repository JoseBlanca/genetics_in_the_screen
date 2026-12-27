# Feedback, tagadj-b01

17 tags decided in 10 works: rule kept 2, tagger kept 15.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `genetic_engineering` | 1 | 0 |
| `mutants` | 1 | 1 |
| `evolution` | 0 | 4 |
| `animal_experimentation` | 0 | 5 |
| `human_experimentation` | 0 | 3 |
| `genetic_discrimination` | 0 | 1 |
| `eugenics` | 0 | 1 |

## Where the rules miss

- `evolution`: the rule sees only acts with that technique. Works about the idea (a heresy trial, Darwin's coming book) are missed.
- `animal_experimentation`: the rule fires on any animal used to learn something, even when only watched. It could ask for harm to the animal, or for someone who objects.
- `human_experimentation`: the rule fires on a researcher who is their own subject, and on consent `not_stated` or `not_applicable`.
- `genetic_discrimination`: `minority_allegory` alone carries no genetic claim.
- `eugenics`: preventing one birth because of its ancestry is not a plan for a group.

## Definitions hard to apply

- `genetic_engineering` / `mutants`: a deliberate mutation (*Konga*) is sent to `genetic_engineering` by the `mutants` row, and to `mutants` + `engineered_creatures` by the curator's note of 2026-12-22, which speaks of mutation "plus breeding". Does the note hold without breeding? I took it so.
- `animal_experimentation`: "cruel or ethically questioned" does not say who judges the cruelty. The ants of *Phase IV* are starved and poisoned and the rabbits of *The Swarm* die, but no character objects. I answered `no`.
- `evolution`: how much talk makes it a "subject"? *Oil Gobblers* (an adapted species, a few lines on its descent) and *Phase IV* (fast adaptation, "evolution" mostly a source's word) are the closest calls.
