# Feedback, tagadj-b02

15 tags in 10 works: rule kept 4, tagger kept 11.

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `predictive_testing` | 2 | 0 |
| `evolution` | 1 | 0 |
| `animal_experimentation` | 1 | 2 |
| `human_experimentation` | 0 | 4 |
| `dystopia` | 0 | 2 |
| `hereditary_disease` | 0 | 1 |
| `gene_therapy` | 0 | 1 |
| `mutants` | 0 | 1 |

## Where the rule misfires
- `human_experimentation`: it fires on consent `not_stated` (an open drug trial), on a cure tried only to save the patient, and on backstory told in a film within the film.
- `hereditary_disease`: trait `disease` also holds inherited immunity, for lack of another value.
- `animal_experimentation`: it fires on any animal test, questioned or not.
- `dystopia`: it seems to read the regime of the field, not the society: a ban coded `clandestine` hides an oppressive state.
- `gene_therapy`: a `use` of an engineered virus with purpose heal is missed (only `modify` and `care` count).
- `mutants`: deliberate mutation by scientists is missed, though the curator's note under `genetic_engineering` sends it here.

## Definitions hard to apply
- `predictive_testing`: "read to predict or select" does not say whether choosing a donor or finding carriers of a useful gene counts. I took it literally: yes.
- `dystopia`: "a society in any period" admits a realistic present-day country under military terror (*Men with Guns*). A line on realistic repressive states would help.
- `evolution`: it does not say whether a regression to the beast counts when genes and descent are not mentioned.
- `animal_experimentation`: how much questioning is enough? One line of regret by the experimenter (*Ek Doctor Ki Maut*) is borderline.
