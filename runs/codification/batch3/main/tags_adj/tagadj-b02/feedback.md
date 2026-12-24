# Feedback, tagadj-b02

17 tags decided in 10 works: rule kept 5, tagger kept 12.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `human_enhancement` | 2 | 1 |
| `mutants` | 1 | 1 |
| `evolution` | 0 | 3 |
| `dna_identification` | 1 | 1 |
| `engineered_pathogens` | 1 | 0 |
| `human_experimentation` | 0 | 2 |
| `animal_experimentation` | 0 | 1 |
| `gene_therapy` | 0 | 1 |
| `nature_nurture` | 0 | 1 |
| `genetic_discrimination` | 0 | 1 |

## Where the rule misfires

- It ignores centrality (G1): it counts backstory, gags and briefing footage (*Beavis*, *The Patriot*).
- `consent: not_stated` is read as no valid consent.
- `animal_experimentation`: an animal that only gives a gene sample counts as a subject.
- `gene_therapy`: any `biologic` with purpose `heal` counts, even on a baboon.
- `evolution`: the technique is also coded for one monster's metamorphosis, and missed when evolution is a subject of the dialogue (*Ai City*).

## Definitions hard to apply

- `mutants`: a deliberate mutation is excluded by the Not column, but the curator's note of 2026-12-22 allows it with breeding. *Superman IV* (genes mutated on purpose, no breeding) falls between.
- `human_enhancement`: "made super-humans" does not say whether a being made from non-human cells counts, or a person engineered as a soldier with no ability beyond the normal (*Zeorymer*).
- `engineered_pathogens`: nothing on a made organism that is both a contaminating cell and a character (*Ai City*).
- `genetic_discrimination`: unclear whether being hunted for what one's genes carry is being "treated differently".
- `dna_identification`: no minimum for how far the DNA finding must be shown (*Cloned* rests on one line of a review).
