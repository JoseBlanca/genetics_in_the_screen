# Feedback, tagadj-b06

29 tags in 10 works: rule kept 6, tagger kept 23.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `nature_nurture` | 3 | 3 |
| `eugenics` | 1 | 5 |
| `evolution` | 0 | 3 |
| `dystopia` | 0 | 2 |
| `hereditary_disease` | 0 | 2 |
| `mutants` | 0 | 2 |
| `predictive_testing` | 0 | 2 |
| `genetic_discrimination` | 1 | 0 |
| `genetic_engineering` | 1 | 0 |
| `donor_conception`, `gene_therapy`, `human_enhancement`, `human_experimentation` | 0 | 1 each |

**Where the rules miss**
- `eugenics`: `shape_heredity` fires on one client's or one person's act; culling carriers (*X-Men*) is missed.
- `predictive_testing`: any `molecular_test` + `know` fires, also when it looks for a cause.
- `donor_conception`: fires on clones with a surrogate, which the sheet excludes.
- `hereditary_disease`: `disease_variant` does not say inherited.
- `gene_therapy`: `heal` fires when the one modified is not the patient.
- `evolution`: misses it as an argument or motive.

**Definitions hard to apply**
- `nature_nurture`: does an engineered or altered genome set against the person's will count as heredity? I took yes (*Cloud Atlas*, *The Imperfects*), but no when only the genuineness of a feeling is at stake (*Darling*).
- `eugenics`: does a manufactured slave caste count when nobody's reproduction is controlled? I took no (*Cloud Atlas*); the *Brave New World* example pulls the other way.
- `hereditary_disease`: chromosomal and de novo disorders have no stated place. I took Down syndrome as no; the tagger's yes for the de novo AGDS of *The Imperfects* (not listed) may be inconsistent.
- `human_enhancement`: the sheet does not say whether a non-genetic method (nanobots) counts.
- `genetic_engineering`: the sheet does not say whether `gene_therapy` implies it.
