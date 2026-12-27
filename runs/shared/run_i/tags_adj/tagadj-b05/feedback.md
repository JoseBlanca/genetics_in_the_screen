# Feedback, tagadj-b05

18 tags in 7 works: rule kept 3, tagger kept 15.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `genetic_engineering` | 1 | 1 |
| `human_enhancement` | 0 | 2 |
| `mutants` | 0 | 1 |
| `nature_nurture` | 0 | 1 |
| `eugenics` | 0 | 1 |
| `hereditary_disease` | 0 | 2 |
| `gene_therapy` | 0 | 2 |
| `human_experimentation` | 2 | 3 |
| `animal_experimentation` | 0 | 1 |
| `dystopia` | 0 | 1 |

## Where the rule misfires

- `human_experimentation`: it fires when consent is `agreed` (self-experiments, paid subjects, willing vaccinees) and when it is `not_stated`.
- `hereditary_disease`: it fires on an inherited immunity, because the trait is coded `disease`.
- `gene_therapy`: it fires on a test animal and on a blood serum.
- `eugenics`: it fires on one person's refusal to have children.
- `dystopia`: it fires on ordinary psychiatric committal in the present.

## Definitions hard to apply

- `human_experimentation`: the sheet does not say what to do when a programme is condemned as unethical but its subjects' consent is never stated (tt6164212, coded yes; close).
- `human_enhancement`: unclear for a serum that makes a super-powered monster as a punishment (tt3105254), and for an accidental new sense later repeated on purpose (tt4058012). Both coded yes.
- `genetic_engineering` / `gene_therapy`: a cure that switches genes fits "direct modification of genes" word for word. I coded `gene_therapy` only (tt3105254); a line in the Not column would settle it.
- `mutants`: "abnormal genetics" of untold origin has no clear place.
