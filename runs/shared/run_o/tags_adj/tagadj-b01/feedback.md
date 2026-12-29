# Feedback, tagadj-b01

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `human_experimentation` | 0 | 1 |
| `animal_experimentation` | 0 | 1 |
| `dna_identification` | 0 | 1 |

Why the rule missed:

- `human_experimentation` (tt0102545): the rule counted a girl harmed by the loss of her dog as a
  subject of the experiment. The act is done to the dog; her only harm is to her bonds. The rule
  could require that the experiment is done on the person.
- `animal_experimentation` (tt0612018): the rule fired on captivity alone (`liberty` harm, cost
  `disturbance`) in a backstory act. The definition asks for cruelty or for experiments that are
  questioned.
- `dna_identification` (tt8411144): the rule fired on a failed search reported in one line. It does
  not test centrality (G1).

Definitions hard to apply:

- `animal_experimentation`: "routine and unquestioned" is clear when the research is shown, less so
  when it is only reported ("test regimens"). I took undescribed and unquestioned as `no`.
- `dna_identification`: the definition does not say whether a search that fails counts. I decided by
  G1, not by the failure: a failed search that drove the plot could still be `yes`.
