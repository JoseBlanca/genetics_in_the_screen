# Feedback, tagadj-b01

14 tags decided in 10 works: rule kept 3, tagger kept 11.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `animal_experimentation` | 0 | 4 |
| `human_experimentation` | 1 | 3 |
| `genetic_discrimination` | 2 | 0 |
| `dna_identification` | 0 | 1 |
| `human_enhancement` | 0 | 1 |
| `eugenics` | 0 | 1 |
| `hereditary_disease` | 0 | 1 |

**Where the rule misfires**
- `animal_experimentation`: it fires on any animal test, including backstory, and does not check that the work shows it as cruel or questioned.
- `human_experimentation`: it fires on a willing self-experimenter (Satanik), on a cure tried to save the patient (Young Frankenstein) and on consent `not_stated`.
- `human_enhancement`: purpose `enhance` includes cosmetic surgery.
- `eugenics`: `shape_heredity` by one person on herself is not a plan over a population.
- `dna_identification`: a test that was only asked about (success `stopped`) counts; so does blood typing.

**Definitions hard to apply**
- `human_experimentation`: "an untested cure tried only to save the patient does not" leaves mixed aims open (Crimson: to save him and as a step for science). I took a stated research aim as enough. The sheet also does not say what to do when consent is not stated (The Clones of Bruce Lee).
- `genetic_discrimination`: is an alien people "bred to be slaves" a genetic claim (Alien Nation)? I took it as one because the Purists use it to justify the treatment. A line on species prejudice would help.
- `animal_experimentation`: "ethically questioned" does not say whether doubts about later human use count (Satanik). I took it as no.
