# Feedback, tagadj-b04

21 tags in 10 works: rule kept 2, tagger kept 19.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `nature_nurture` | 1 | 3 |
| `predictive_testing` | 0 | 3 |
| `hereditary_disease` | 1 | 1 |
| `eugenics` | 0 | 2 |
| `genetic_discrimination` | 0 | 2 |
| `human_experimentation` | 0 | 2 |
| `mutants` | 0 | 2 |
| `genetic_engineering`, `human_enhancement`, `gene_therapy`, `dystopia` | 0 | 1 each |

## Where the rule misfires

- `predictive_testing`: any `discover{molecular_test}` fires it, also when the test looks at a virus or explains a present condition.
- `hereditary_disease`: a trait `disease` in a molecular test fires it for an infection.
- `mutants`: a mutation in a virus fires it.
- `human_experimentation`: it took the doctor himself as the harmed subject (tt0708634).
- `genetic_discrimination`: `by_heredity` also covers people seized because their DNA is useful.
- `eugenics`: `shape_heredity` fires without a group marked as worse, and it misses culling taught as a religion (tt0706330).

## Definitions hard to apply

- `nature_nurture`: does "personality" or "a lived life" against a clone's genes count as the other side? I took it as yes, from the clone example.
- `genetic_discrimination`: say whether capture or exploitation for one's genes counts. I took it as no.
- `hereditary_disease`: say whether inherited deformities called "mutations" count. I took it as yes when they drive the plot.
- `human_enhancement`: the definition does not say whether augmentation without genetics counts (the toys in tt0768212). I took it as yes.
- `dystopia`: a corrupt society ruled by money lies between "oppressive order" and "otherwise free society".
