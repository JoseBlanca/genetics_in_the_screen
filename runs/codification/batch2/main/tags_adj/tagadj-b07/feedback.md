# Feedback, tagadj-b07

27 tags in 10 works: rule kept 1, tagger kept 26.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `hereditary_disease` | 0 | 5 |
| `eugenics` | 0 | 3 |
| `human_enhancement` | 0 | 3 |
| `nature_nurture` | 0 | 2 |
| `genetic_engineering` | 1 | 1 |
| `genetic_discrimination` | 0 | 2 |
| `dna_identification` | 0 | 2 |
| `human_experimentation` | 0 | 2 |
| `dystopia`, `engineered_pathogens`, `cloning`, `based_on_true_story`, `predictive_testing`, `animal_experimentation` | 0 | 1 each |

**Why the rule missed**
- `hereditary_disease`: it fires on the trait `disease`, whatever the disease (cancer, a virus, a regime's label).
- `eugenics`: it fires on the purpose `shape_heredity` without a plan over a people's reproduction.
- `human_enhancement`: it misses a cure that also gives powers (Origin) and engineered powers coded with the purpose `know` (626 Evolution), and it counts teaching an inborn power.
- One-line facts (cloned hens, trials in an intercept) pass because the rule does not test centrality.

**Hard to apply**
- `genetic_engineering` for a man-made virus when no one mentions changing its genes (Inferno, The Rain). I coded `no` in both; the sheet could say so.
- `eugenics` when one being breeds and culls his own offspring (Guardians 2).
- `hereditary_disease` when only the regime calls the illness hereditary (Charité), or when it comes with a mutation but is not passed on (The Invisible Boy 2).
- `based_on_true_story` for a series that mixes real figures and invented plots (Charité).
- `dna_identification` for paternity tests by blood group: does "by DNA" exclude them?
