# Feedback, tagadj-b05

22 tags in 10 works: rule kept 2, tagger kept 20.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| mutants | 0 | 4 |
| hereditary_disease | 0 | 3 |
| human_enhancement | 0 | 2 |
| eugenics | 0 | 2 |
| dystopia | 0 | 2 |
| nature_nurture | 1 | 1 |
| human_experimentation | 1 | 0 |
| genetic_engineering, animal_experimentation, cloning, gene_therapy, dna_identification, genetic_discrimination | 0 | 1 each |

## Where the rules misfire

- `hereditary_disease`: trait `disease` also covers made germs and a cancer nobody calls inherited.
- `eugenics`: fires on one sterilised hybrid, and on "selection" of virus carriers.
- `dna_identification`: fires on the analysis of a virus.
- `gene_therapy`: fires on laboratory animals altered for a drug; no patient.
- `cloning`: misses a plan that is never carried out but motivates the murder.
- `genetic_engineering`, `animal_experimentation`: miss a making coded `not_stated` because its origin is contested.
- `mutants`: misses mutants who are simply present, and mutations that are side effects of a deliberate change.
- `dystopia`: `regime` describes the genetic practice (clandestine), not the society around it.

## Definitions hard to apply

- `mutants`: is a stage of a made infection called "the mutation" enough, with no genetics named (*Doghouse*)? Are undesigned effects of deliberate engineering (*Anaconda 3*)? I took yes for both.
- `nature_nurture`: unclear when an implanted or alien nature stands for heredity (*Species: The Awakening*), and whether rank by birth poses the question (*Blade*).
- `human_experimentation`: is making a clone without the donor's consent research on a person? I took no when no test or study is shown (*Gemini Man*).
- `dystopia`: how central must the oppressive society be (*The Silent Sea*)?
