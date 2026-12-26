# Feedback, tagadj-b01

17 tags in 10 works: rule kept 2, tagger kept 15.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `hereditary_disease` | 1 | 1 |
| `genetic_engineering` | 1 | 1 |
| `human_experimentation` | 0 | 6 |
| `animal_experimentation` | 0 | 3 |
| `human_enhancement` | 0 | 1 |
| `eugenics` | 0 | 1 |
| `evolution` | 0 | 1 |
| `gene_therapy` | 0 | 1 |

**Where the rule goes wrong**
- `human_experimentation`: it counts studies refused or never done, accidental intake, and a trial the patient asked for (because it harmed him); it misses a captive alien.
- `animal_experimentation`: it fires on any animal use, without asking whether the work shows cruelty or questions it.
- `eugenics`: it takes one couple's pregnancy for a plan over a population.
- `gene_therapy`, `hereditary_disease`: an anti-viral serum coded {biologic or engineering; disease} triggers both.
- `evolution`: an argued idea has no technique, so the rule misses it.

**Definitions hard to apply**
- `hereditary_disease`: the sheet does not say whether a feared inherited illness that proves not to exist counts (*The Secret of Dr. Kildare*). I took yes, because the belief drives the plot.
- `genetic_engineering`: unclear when a genetic feat is claimed with no method (*Project X*, "secret of chromatin"). I took no, by analogy with the germ made with no genetic method told.
- `human_experimentation`: no rule for corpses, revived dead or zombies (*Gallery of Horror*, *The Dead Next Door*), nor for aliens; nor for an untested cure given both to save and to test.
- `human_enhancement`: the sheet does not say whether an unintended augmentation counts (*Indestructible Man*). I took yes.
