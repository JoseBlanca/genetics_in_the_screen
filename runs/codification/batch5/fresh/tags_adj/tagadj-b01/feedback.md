# Feedback, tagadj-b01 (1 work, 3 tags)

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `hereditary_disease` | 0 | 1 |
| `engineered_pathogens` | 0 | 1 |
| `human_experimentation` | 0 | 1 |

## The rules
- `hereditary_disease`: the rule fired on a `modify` with trait `disease` whose patient is a microbe. A
  germ that mutates is not an inherited illness; the rule should leave out microbes.
- `engineered_pathogens`: the rule took the mutated cholera as a made microbe. Here the change is a
  by-product of nuclear tests.
- `human_experimentation`: the facts cover only the units with a genetic story, while the tag (G5)
  counts any episode the dossier describes. For a series the rule's `no` therefore says little.

## Definitions hard to apply
- `engineered_pathogens`: "engineered or made by people" does not say whether an unintended by-product
  counts. One source calls the cholera "man-made". I read the tag as deliberate making, in line with
  the `genetic_engineering` row, which sends mutation by accident or radiation to `mutants`.
- `human_experimentation`: the short summaries say "test subjects" and "unapproved", but not whether
  consent was given. I took an unapproved product tested on school students, with harm, as research
  without valid consent.
