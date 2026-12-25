# Feedback, tagadj-b06

26 tags in 10 works: rule kept 5, tagger kept 21.

| Tag | Rule | Tagger |
|---|---|---|
| `animal_experimentation` | 0 | 2 |
| `dna_identification` | 0 | 1 |
| `donor_conception` | 1 | 0 |
| `dystopia` | 0 | 1 |
| `engineered_pathogens` | 0 | 1 |
| `eugenics` | 1 | 1 |
| `evolution` | 1 | 1 |
| `gene_therapy` | 0 | 1 |
| `genetic_discrimination` | 1 | 1 |
| `genetic_engineering` | 0 | 3 |
| `hereditary_disease` | 1 | 1 |
| `human_enhancement` | 0 | 1 |
| `human_experimentation` | 0 | 1 |
| `mutants` | 0 | 2 |
| `nature_nurture` | 0 | 1 |
| `predictive_testing` | 0 | 3 |

## Where the rule misfires

- `hereditary_disease`: trait `disease` also covers infections and cures.
- `predictive_testing` and `dna_identification`: any `molecular_test` counts, even on a fish or with nobody tested.
- `human_experimentation`: consent `not_stated` is read as no consent.
- `genetic_engineering`, `human_enhancement`: a programme that is only an aim or a subject leaves no action.

## Definitions hard to apply

- `eugenics`: must the plan govern reproduction, or is a designed ruling kind over a ruled mankind enough (*Gundam SEED Freedom*)? I took yes.
- `donor_conception`: "cloning → no" against clones grown from a donor's eggs, with the donor found (*Venture Bros.*). I took yes.
- `genetic_discrimination`: a made kind killed for what it is, but also out of fear of revolt (*Transformers: Prime*). I took yes.
- `hereditary_disease`: a disease told in the past that starts the whole plot (*Sweet Tooth*). I took yes.
- `evolution`: does a character's loose use of the word count? I took yes only where it drives an event.
