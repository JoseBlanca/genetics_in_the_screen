# Feedback, tagadj-b04

22 tags in 10 works: rule kept 3, tagger kept 19.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `hereditary_disease` | 0 | 4 |
| `engineered_pathogens` | 1 | 2 |
| `nature_nurture` | 1 | 2 |
| `animal_experimentation` | 0 | 3 |
| `human_experimentation` | 1 | 1 |
| `genetic_discrimination` | 0 | 2 |
| `gene_therapy` | 0 | 1 |
| `mutants` | 0 | 1 |
| `eugenics` | 0 | 1 |
| `genetic_engineering` | 0 | 1 |
| `human_enhancement` | 0 | 1 |

**Where the rule misfires**
- `hereditary_disease`: any genetic act with trait `disease` sets it, even for cancer, infections or a line about diabetes. It needs a sign that the disease is inherited.
- `genetic_discrimination`: `by_heredity` on a confine or reject sets it, even when the altered person does the rejecting (The Chameleon).
- `animal_experimentation`: consent `no_one` is true of every animal, so routine research passes.
- `mutants`: an unforeseen mutation inside a designed modify is not seen (Warriors of Terra).

**Hard definitions**
- `engineered_pathogens`: the sheet does not say whether a disabled virus used as a gene vector counts, nor a microbe only feared to be harmful, nor a remedy that harms. I took yes in all three, by the *I Am Legend* example; the Ebola vector is the weakest.
- `nature_nurture`: "heredity wins or loses" does not cover a dispute left open (Dante 01, took yes), nor new genes against the person's old self (The Chameleon, took yes).
- `animal_experimentation`: experiments that motivate the plot but are not shown (Warriors of Terra, took yes).
- `genetic_engineering`: characters who use the term loosely for in vitro selection (Baby Grobags, yes by G3).
