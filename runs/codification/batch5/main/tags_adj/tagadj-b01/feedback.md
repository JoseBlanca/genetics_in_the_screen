# Feedback, tagadj-b01

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `human_experimentation` | 1 | 3 |
| `human_enhancement` | 0 | 3 |
| `donor_conception` | 0 | 2 |
| `predictive_testing` | 1 | 1 |
| `mutants` | 0 | 1 |
| `animal_experimentation` | 0 | 1 |
| `nature_nurture` | 0 | 1 |
| `hereditary_disease` | 0 | 1 |
| `gene_therapy` | 0 | 1 |
| `dna_identification` | 0 | 1 |
| `eugenics` | 0 | 1 |
| `cloning` | 0 | 1 |
| **Total (19)** | **2** | **17** |

**Where the rule misfires**
- `donor_conception`: it reads any third-party source of cells as a donor, clone originals included.
- `hereditary_disease`: it fires on a halted project whose trait is `disease`, with no inherited illness.
- `human_experimentation`: it counts a harmed self-experimenter who agreed, which the sheet excludes; it misses experiments coded as `create`, and series coded without actions (The Burning Zone).
- `dna_identification`: it fires on a comparison between species.
- `mutants`: it misses a mutation coded as `evolution`.

**Definitions hard to apply**
- `human_enhancement`: the sheet does not say whether an aim never reached counts (super soldiers only wanted, immortality only sought). I took yes when the aim drives the plot. Nor does it place rejuvenation.
- `predictive_testing`: "or select" also covers choosing a compatible source of genes (The Return of Swamp Thing), far from the examples.
- `human_experimentation`: a trial only proposed or alleged (Deadline); I took no.
- `cloning`: splitting one being into two genetically identical halves is not foreseen.
- `eugenics`: a protest against interbreeding is a "discussion", but hardly a "plan".
