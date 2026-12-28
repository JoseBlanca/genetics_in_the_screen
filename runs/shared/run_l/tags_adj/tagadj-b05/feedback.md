# Feedback, tagadj-b05

16 tags in 10 works: rule kept 2, tagger kept 14.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `mutants` | 2 | 0 |
| `genetic_engineering` | 0 | 3 |
| `donor_conception` | 0 | 2 |
| `predictive_testing` | 0 | 2 |
| `human_enhancement` | 0 | 2 |
| `eugenics` | 0 | 1 |
| `nature_nurture` | 0 | 1 |
| `hereditary_disease` | 0 | 1 |
| `cloning` | 0 | 1 |
| `human_experimentation` | 0 | 1 |

**Where the rule misfires**
- `predictive_testing`, `hereditary_disease`: any `molecular_test` with a disease or ability trait fires, even when the purpose is research or proof of origin.
- `donor_conception`: the parents themselves, coded as a group source, count as a third party; so does a relic's DNA.
- `human_enhancement`: a refused request (success `stopped`) fires.
- `human_experimentation`: consent `not_stated` for a cell's source fires.

**Definitions hard to apply**
- `genetic_engineering`: clones "adjusted" in feelings with no method told (Evangelion). The sheet has the "no genetic method told" exclusion only for germs; I extended it. A random genome-changing device (Dan Vs.) falls between this tag and `mutants`.
- `cloning`: a person brought back from old DNA when neither the word nor the method is given (Immaculate).
- `mutants`: a mutation told in one line whose resulting trait moves the plot (Legion): G1 does not say whether the cause or the trait must be central.
- `nature_nurture`: genes against gestation and bonding as what makes a parent. The rule includes it; the definition ("what makes someone") seems not to.
- `eugenics`: widespread sex selection by couples, with society's sex ratio discussed. The sheet does not name sex as a group marked out as worse.
