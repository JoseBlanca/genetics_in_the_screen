# Feedback, tagadj-b02 (6 works, 13 tags)

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `eugenics` | 0 | 1 |
| `human_enhancement` | 0 | 2 |
| `human_experimentation` | 0 | 2 |
| `nature_nurture` | 0 | 2 |
| `predictive_testing` | 0 | 2 |
| `hereditary_disease` | 0 | 2 |
| `dna_identification` | 0 | 1 |
| `animal_experimentation` | 0 | 1 |
| **Total** | **0** | **13** |

**Where the rule goes wrong**
- It does not look at what the product or source is: wheat gave `eugenics` and `human_enhancement`, a virus gave `human_enhancement` and `dna_identification`. Requiring a human product (or source) would remove these four.
- `predictive_testing`: any molecular test for a disease or trait fires it, also a diagnosis or a study of an animal.
- `hereditary_disease`: `disease_variant` fires it when the variant is a new mutation, or in a minor participant (a cloned dog).
- `human_experimentation`: consent `not_stated`, and a dead source of cells, count as lack of consent.

**Definitions hard to apply**
- `hereditary_disease`: a genetic disease from a chance mutation that drives the plot (Le début du silence) has no tag of its own; it ends in `mutants`, which reads oddly.
- `predictive_testing`: "screening" could be read to include diagnostic screening. A Not line for diagnosis would settle it.
- `nature_nurture`: unclear whether "environment" covers an accident as the rival cause of an illness. I took it as no.
- `human_experimentation`: My Zoe was the closest call. The surrogate is to be kept unaware, but this is only planned. The sheet does not say whether a planned deception counts.
