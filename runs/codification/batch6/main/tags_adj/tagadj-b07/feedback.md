# Feedback, tagadj-b07

19 tags in 10 works: rule kept 1, tagger kept 18.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `mutants` | 0 | 4 |
| `gene_therapy` | 0 | 3 |
| `genetic_discrimination` | 0 | 3 |
| `hereditary_disease` | 0 | 2 |
| `human_experimentation` | 0 | 1 |
| `human_enhancement` | 0 | 1 |
| `genetic_engineering` | 1 | 0 |
| `nature_nurture` | 0 | 1 |
| `evolution` | 0 | 1 |
| `predictive_testing` | 0 | 1 |
| `dna_identification` | 0 | 1 |

## Where the rules misfire

- `hereditary_disease`: fires on a halted infection and on inherited immunity coded with trait `disease`.
- `human_experimentation`: fires when the non-consenting subject is an animal.
- `genetic_discrimination`: `by_heredity` also covers quarantine and a blood tie.
- `gene_therapy`: fires on animal research with a remote aim to heal; misses purpose `contain`.
- `mutants`: misses natural recombination, a mutating virus and beings the work calls mutants.
- `predictive_testing` and `dna_identification`: `molecular_test` also covers testing a vaccine.

## Definitions hard to apply

- `mutants`: "deliberate design → `genetic_engineering`" does not say what to do when the work itself calls its made beings mutants. I gave both tags.
- `genetic_engineering`: silent on gene silencing, which acts on genes without changing them. The Spider-Man case is the closest call for this tag.
- `genetic_discrimination`: unclear when people are hunted for powers whose genetic origin only outside sources state (Spider-Man).
- `human_enhancement` / `eugenic_enhancement`: "make better humans" fits either when the method is not told, and neither says if a failed attempt counts (Dark Medicine).
- `evolution`: one explanation scene against a threat that works by that principle (Blood Glacier).
