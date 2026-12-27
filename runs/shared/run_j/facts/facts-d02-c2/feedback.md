# Feedback, facts-d02-c2

Works: tt0073195 (16 actions), tt0112365 (17), tt0677761 (12). Validator: 0 errors, 1 warning
(tt0677761, action 2, left as it is: see (a) 5). Every quote was checked against the dossier and
enrichment text by script (`scratch/check_quotes.py`): all found, source labels set aside.

## (a) Rules that were unclear

1. **S1 (c) and the attacks of S1 (f)** (Jaws, "the examiner changes his finding to a boating
   accident"). S1 (c) allows one step from an (a) or (b) action, not from an (f) one. The false
   finding and the treatment of the boy after an attack are one step from an attack only. The first
   was coded, because the shark study answers it; the second was not.
2. **A human corpse examined to know the animal that killed it** (Jaws, Hooper and Chrissie's
   remains). The enrichment calls it `nature_study`; the dossier also lists it under "Science that
   belongs to no field". The sheet does not say whether the dead person is `source`, nor with what
   consent.
3. **Living animals kept or shown to please somebody** (Angels and Insects, "He fills the
   conservatory with butterflies for Eugenia"). §2.1 leaves out gardens and shows, but the
   enrichment gives it as a story of the field.
4. **`defends_nature` when one animal is defended** (Food Chains). The rule names a species, a
   population or a place; Nesbit defends one captive chimpanzee, with a general objection to
   experiments on apes. Coded `no`.
5. **`practice_status` when the agent is `not_stated`** (Food Chains, the closing of the center).
   The sheet says that an unnamed person is a human agent, so `not_stated` was written; the validator
   warns that it should be `not_applicable`.
6. **`cost_to_animal` of teaching** (Food Chains). No harm from the training is stated, but the
   animal lives in captivity, which the rule counts as `disturbance`: is it so when the captivity is
   the center's and not made by the study?
7. **`halt` with `cost_to_animal`** (Food Chains). It is not clear whether the closing of an
   institution is an act with a cost to the animal; `not_stated` was written.

## (b) Values the lists did not have

- `claim`: nothing fits an idea about nature that is not on heredity or on a practice (Angels and
  Insects: whether the beauty of insects shows a Creator). Not coded, in a doubt; no proposal written.
- `act`: selling an animal as research material has no act of its own; `use` was the closest.

## (c) Where the sheet did not decide, most important first

1. Angels and Insects: the hidden incest and the children's father are the central conflict, but they
   belong to `genetic`, only a mention, and are not acts of the driving field. Read strictly, S1 leaves
   most of them out. They were coded (actions 5, 12, 13, 15, 16), with a doubt.
2. Food Chains: the sale of the animals as an act of `medical_research` when no experiment is shown.
3. Food Chains: the examination that serves a fraud as one `use`, not `discover` and `care`.
4. Jaws: the false finding (action 2), see (a) 1.
5. Food Chains: `defends_nature`, see (a) 4.

## (d) Units too thin to code

None: no work is in units.

## (e) Minutes per work

By the clock, reading the sheets apart: tt0073195 about 2; tt0112365 about 2; tt0677761 about 1.5.
