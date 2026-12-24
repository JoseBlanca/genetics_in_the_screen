# Feedback, tagadj-b03

24 tags in 10 works: rule kept 4, tagger kept 20.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `mutants` | 0 | 4 |
| `genetic_discrimination` | 2 | 1 |
| `genetic_engineering` | 0 | 2 |
| `human_enhancement` | 0 | 2 |
| `hereditary_disease` | 0 | 2 |
| `dystopia` | 0 | 2 |
| `nature_nurture` | 1 | 1 |
| `eugenics` | 1 | 1 |
| `cloning`, `dna_identification`, `donor_conception`, `engineered_pathogens`, `evolution` | 0 | 1 each |

## Where the rule misses

- `mutants`: it does not see mutation told by the characters when the facts code it as `biologic` or `evolution`; it fires on a spontaneous change nobody calls a mutation.
- `genetic_engineering`, `engineered_pathogens`: it misses a serum or strain whose technique is `biologic` or `not_stated`.
- `dna_identification`, `hereditary_disease`: one minor action is enough to fire it; it does not test centrality.
- `donor_conception`: it takes the source of a clone for a donor.
- `dystopia`: a normalised, unequal practice is not an oppressive order, and a secret one can sit inside such an order.

## Definitions hard to apply

- `eugenics`: must the group be judged hereditarily worse, or is it enough that it is culled to control reproduction (Æon Flux)? The two halves of the definition pull apart.
- `genetic_discrimination`: does it cover made beings who are not human in kind (Stitch, the Flickers), and fear of their powers as well as of their origin?
- `nature_nurture`: does a machine's design count as "heredity" (Andromeda)?
- `cloning`: supernatural copies with other faces (the Flickers).
- `mutants` against `genetic_engineering`: a mutation induced on purpose, when the work says "mutant"; I kept both.
- `human_enhancement` against `engineered_creatures`: a made being whose humanity the work disputes.
