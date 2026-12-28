# Feedback, tagadj-b07

21 tags in 10 works: rule kept 1, tagger kept 20.

| Tag | Decided | Rule kept | Tagger kept |
|---|---|---|---|
| `human_experimentation` | 4 | 0 | 4 |
| `genetic_engineering` | 3 | 0 | 3 |
| `predictive_testing` | 2 | 0 | 2 |
| `genetic_discrimination` | 2 | 0 | 2 |
| `hereditary_disease` | 2 | 0 | 2 |
| `animal_experimentation` | 2 | 0 | 2 |
| `dna_identification` | 1 | 1 | 0 |
| `eugenics` | 1 | 0 | 1 |
| `donor_conception` | 1 | 0 | 1 |
| `dystopia` | 1 | 0 | 1 |
| `human_enhancement` | 1 | 0 | 1 |
| `gene_therapy` | 1 | 0 | 1 |

## Where the rule failed

- It has no test of centrality: one fact in passing gives `yes` (dead laboratory animals, a genetic artery).
- `consent: not_stated`, or `agreed` with harm, counts as an experiment without consent.
- `molecular_test` + `ability` reads as prediction when the test serves to copy or to align.
- A `modify` or `create` with no technique stated misses engineering that the story names.
- `dystopia` misses an oppressive order outside the coded fields (class, on a train).
- `donor_conception` missed a donation coded in the reproductive field (`technique_reproduction: donation`).

## Definitions hard to apply

- `eugenics`: does an order to breed and rule, given to one man, govern a population's reproduction? "Ruled over" decided it (Superman).
- `dna_identification`: DNA locks and DNA trails are not named; taken as identification when the plot turns on them.
- `genetic_discrimination`: the line between hunting someone for their powers, personal distrust of clones, and discrimination.
- `human_experimentation`: a product given to the public untried (Archie), and an experiment known only from words said afterwards (Glass Garden).
- `human_enhancement`: whether the aim of the research is enough when no person is clearly enhanced.
