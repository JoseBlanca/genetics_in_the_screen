# Feedback, tagadj-b02

21 tags in 10 works: rule kept 6, tagger kept 15.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `nature_nurture` | 2 | 2 |
| `genetic_discrimination` | 3 | 0 |
| `human_experimentation` | 0 | 3 |
| `hereditary_disease` | 0 | 2 |
| `mutants` | 1 | 1 |
| `genetic_engineering`, `cloning`, `human_enhancement`, `predictive_testing`, `evolution`, `animal_experimentation`, `dystopia` | 0 | 1 each |

**Where the rule misled**
- `hereditary_disease`: it fires on any action with the trait `disease`, such as gene therapy for a tumour.
- `human_experimentation`: `consent: not_stated` was read as no consent (an FDA-approved therapy), while bred or captive subjects were missed.
- `mutants`: an `unexplained` modify was read as undesigned, though a character explains it as design.
- `predictive_testing`: a research DNA study and an antibody test counted as predictive.
- `dystopia`: a tyranny in a near future with regime `exceptional` gave `no`.

**Hard definitions**
- `genetic_discrimination`: is being a clone a "genetic status"? I said yes when the clone is denied a life or rights for being a clone. The taggers said no.
- `nature_nurture`: the definition covers will and upbringing, but not implanted memories, brain chips or erased memories. I counted false memories plus training (Skyscraper Hunting), not a chip (Black Scorpion). One explicit exchange that shapes the plan was enough (Revelation).
- `genetic_engineering`: a species made by a "genetics clinic" with no technique named. The sheet settles this only for germs.
- `human_experimentation`: "to learn something" is unclear when the work says "experiment" but the aim is a weapon or survival.
- `cloning`: a person's DNA put on a chip that takes over another body is not covered.
- `mutants`: a creature called mutant only in a review's plot summary.
