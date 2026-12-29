# Feedback: facts-d04-c2

## (a) Rules that were unclear

- **Non-human persons (tt9144838).** "All the characters are monkeys [enrich_2]." The sheet has no rule for `kind` when animals are the story's people. I coded `kind: animal`, `mind: person`. The validator then warns on six acts that `practice_status` applies only to an act with a human agent; I left the values, because the agents are persons who carry out a practice.
- **Studying a person as nature (tt9144838, action 6).** The Prince is a "specimen". Consent (asked for people only) and `cost_to_animal` (asked for animals) both seem to apply. I filled both, with `animal_experiment: no`.
- **An unnamed agent (tt9077038, action 12).** "An electric trap is set." With agent `not_stated` the validator warns on `practice_status`, but §5.5 says that an unnamed person is a human agent. I left `not_stated`.
- **A sham practice.** In tt4881806 the capture is a sale presented as a relocation; in tt9077038 false exterminators use a real pest-control method to get a diamond. The sheet does not say whether the method or the aim decides the field. I coded the first `none` and the second `nature_practice`.
- **An animal destroys the last sample (tt4881806, action 28).** "Rexy devours him and tramples the bone." The instruction to code the end of samples as a `halt` does not foresee an agent with no aim. I coded an `instinctive` `halt`.
- **Freeing made beings out of likeness (tt4881806, action 26).** "They're alive, like me." `by_heredity: yes` makes the release a genetic act, but no value of `practice_status` or `trait` suits it.
- **Making a poison (tt9144838, action 8).** A1 lists "a new drug made in a lab" but no poison. I coded `create`.
- **Clever animals (tt4881806, action 21).** The Indoraptor "feigns unconsciousness": `instinctive` or `intentional`?

## (b) Values needed and not in the lists

- `claim`: the worth of animal life, or of made beings (tt9077038 I1, tt4881806 I2). Coded `practice`.
- `claim`: superiority of a people by culture, not by heredity (tt9144838 I1). Coded `group`.
- `trait` on a genetic act done because of a shared made status (tt4881806, action 26). Coded `identity`.

No formal `proposals` were entered: the closest values served, with doubts.

## (c) Where the sheet did not decide, most important first

1. The field of an act done under a false pretence of a practice.
2. `kind`, consent and cost to the animal when the animals are the story's people.
3. `by_heredity` for selling or freeing made beings because of what they are.
4. `defends_nature` when the defenders and those who studied the animals are different people (tt4881806).
5. The number of actions when four fields drive one film (tt4881806: 29 actions).

## (d) Units too thin to code

None: the three works are films, coded whole.

## (e) Minutes per work

By the clock, reading included for the work itself:

- tt4881806: about 4 (after reading the sheets)
- tt9077038: about 1
- tt9144838: about 1.5
