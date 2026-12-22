# tagadj-b01 feedback

Four tags decided on two works (Piranha tt0078087, Cordon tt3560430).

## By tag

| Tag | Decided | Rule kept | Tagger kept |
|---|---|---|---|
| `genetic_engineering` | 2 | 2 | 0 |
| `hereditary_disease` | 1 | 0 | 1 |
| `gene_therapy` | 1 | 0 | 1 |

Total: rule 2, tagger 2.

## Hard definitions

- `genetic_engineering`: the taggers followed source wording ("genetically engineering" in
  Wikipedia, "man-made" virus) rather than the technique the story gives. In Piranha the film's own
  line is "Radiation, selective breeding", which the Not column sends to `mutants`. The definition
  could say outright that a deliberate programme of radiation and breeding is not
  `genetic_engineering` (it is `mutants` plus `engineered_creatures`). The `mutants` Not column
  ("deliberate design of the trait → `genetic_engineering`") points the other way and caused the
  confusion. Also unclear: whether a made pathogen whose method is never stated should get
  `genetic_engineering` as well as `engineered_pathogens`. I said no.
- `hereditary_disease` (rule): the rule fires on any action with trait `disease` and by_heredity
  (here, research on an immune boy's genome during an infection). The tag needs an illness that is
  inherited, so the rule should not fire when the disease is an infection.
- `gene_therapy` (rule): the rule fires on `care` with technique `biologic` and trait `disease`, and
  that catches ordinary vaccines and blood-derived cures. "with a virus" in the Yes column is open
  to the same misreading: it could say "a viral vector carrying genes".
