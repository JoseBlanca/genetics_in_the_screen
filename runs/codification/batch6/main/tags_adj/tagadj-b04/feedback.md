# Feedback, tagadj-b04

24 tags in 10 works: rule kept 3, tagger kept 21.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `cloning` | 0 | 2 |
| `dna_identification` | 0 | 1 |
| `dystopia` | 0 | 2 |
| `eugenics` | 0 | 2 |
| `evolution` | 0 | 1 |
| `gene_therapy` | 0 | 4 |
| `genetic_discrimination` | 0 | 1 |
| `genetic_engineering` | 1 | 0 |
| `hereditary_disease` | 0 | 1 |
| `human_enhancement` | 0 | 1 |
| `human_experimentation` | 1 | 3 |
| `mutants` | 1 | 2 |
| `nature_nurture` | 0 | 1 |

## Where the rule misled
- `eugenics`: `shape_heredity` alone fires it, with no group marked as worse.
- `hereditary_disease`: trait `disease` fires on an engineered virus.
- `dystopia`: "normalised, unequal" fires on an ordinary hospital; a series' future strand is lost under time `contemporary`.
- `human_experimentation`: an `experimental` act done for another purpose fires it.
- `cloning`: backstory and wiki-only origins count.

## Hard definitions
- `gene_therapy`: does undoing a transformation (Max, Tuvix) count as treating a patient? I said no when the story presents no illness. A cure debated but never applied (the Legacy cure) I took as yes.
- `mutants`: deliberate dosing with an undesigned result (Go Fish) is yes here; a merger of whole genomes (Tuvix) is no. The sheet names neither case.
- `genetic_engineering`: separating merged genomes changes no gene; borderline yes.
- `human_experimentation`: painful diagnosis of a captive (Tup), and experiments on a person's sample but not on the person (Chiro), are not covered.
- `evolution`: a population said to have "regressed" in one line (Savage Planet) falls between this tag and `mutants`.
