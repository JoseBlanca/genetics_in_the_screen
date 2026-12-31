# Feedback, tagadj-b01

| Tag | Decided | Rule kept | Tagger kept |
|---|---|---|---|
| `nature_nurture` | 1 | 0 | 1 |
| `animal_experimentation` | 2 | 0 | 2 |
| `eugenics` | 1 | 0 | 1 |
| `predictive_testing` | 1 | 0 | 1 |
| `donor_conception` | 1 | 0 | 1 |
| `human_experimentation` | 2 | 1 | 1 |
| Total | 8 | 1 | 7 |

## Where the rule over-reaches

- `animal_experimentation`: it fires on any experiment on an animal, since an animal's consent is always
  `no_one`. The definition asks for cruelty or an ethical question.
- `predictive_testing`: it fires on technique `selection`, also when no gene is read (a doctor using his own
  sperm, sex seen on an ultrasound).
- `eugenics`: it fires on `shape_heredity` for a population, without asking for a group marked out as worse.
- `donor_conception`: it counts gametes taken for an experiment as a donation.

## Definitions hard to apply

- `nature_nurture`: "what makes someone" can be read as what makes a person who they are, or what makes someone
  a father. I took the first and left paternity to `heredity`.
- `human_experimentation`: three points are not settled: whether using a person's sperm or eggs in research
  without telling them counts; whether an embryo is a subject; and how to treat an untested procedure done both
  to help the patient and to learn. A study only mentioned in a file (False Positive) is also borderline.
- `animal_experimentation`: an experiment that is secret and unusual, but neither cruel nor questioned (Embryo),
  falls between the Yes and the Not columns.
- `donor_conception`: insemination of a woman with a female partner implies a donor, but the Dead Ringers dossier
  never mentions one.
