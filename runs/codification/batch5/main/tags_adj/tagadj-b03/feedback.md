# Feedback, tagadj-b03 (10 works, 24 tags)

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `eugenics` | 0 | 3 |
| `human_enhancement` | 0 | 1 |
| `hereditary_disease` | 1 | 3 |
| `human_experimentation` | 1 | 2 |
| `genetic_discrimination` | 0 | 2 |
| `evolution` | 0 | 1 |
| `dystopia` | 0 | 3 |
| `predictive_testing` | 0 | 2 |
| `genetic_engineering` | 1 | 0 |
| `engineered_pathogens` | 0 | 1 |
| `animal_experimentation` | 0 | 2 |
| `donor_conception` | 0 | 1 |
| **Total** | **3** | **21** |

**Where the rule misfires**
- `hereditary_disease` and `predictive_testing` fire on the trait `disease` with a molecular test or engineering, even when the patient is a microbe or the test looks for antibodies.
- `eugenics` fires on `shape_heredity` alone; the definition also needs a group marked as worse.
- `animal_experimentation` and `human_experimentation` ignore centrality and whether the work questions the research.
- `dystopia` reads one regime per work, so it misses a flashback future (Generator Gawl) and a non-genetic oppression (Sumuru).

**Definitions hard to apply**
- `hereditary_disease`: does "inherited" need parent to child? In Jack Frost 2 an allergy passes by mixed blood and the work says "inherited". I took `yes`.
- `human_experimentation`: is a person made by an experiment its subject (Blood)? I took `yes`.
- `eugenics`: state marriage rules by genetic compatibility, with no group called worse (Gundam SEED Destiny). I took `no`.
- `dystopia`: an oppressive order announced but stopped. I took `no`.
- `engineered_pathogens`: a germ whose making is only implied ("gene war"). I took `yes`.
