# Applied knowledge of nature: draft of the coding rules (2026-12-28)

What would be added to the shared sheets (`runs/shared/sheets/`) to code the list of `lists.md`. **Not in force:** the sheets are frozen while other batches are coded. Coders do
not read this file. Everything not named here stays as it is. Points marked **[proposed]** wait for the curator; the rest follows decisions already taken (`rules_draft.md`).

## 1. The field

Id: `nature_practice`, last in the list. Definition: *acting on animals, plants, or a wild or cultivated place, to change, control, use, protect or restore them, by applying
knowledge of living nature.* What is done decides, not the title. The coder names the knowledge in one line; without it the act is not of the field. What is in and out: the table of
`rules_draft.md`.

| Border | Rule |
|---|---|
| with `nature_study` | finding out is `nature_study`; using what is known on living nature is `nature_practice`. An act that does both takes both fields, as treating and research do. Testing how to kill a pest: study; spraying it: practice |
| defending nature, by those who study it | today it is `nature_study` (the curator's rule, already used for the 99 naturalists' works). That does not change, so that they stay comparable; here the act takes `nature_practice` too when it acts on nature with knowledge **[proposed]** |
| with `genetic` | breeding, crossing, cloning and changing genes: `genetic` only |
| with `veterinary` | treating an animal as a patient: `veterinary`; protecting a herd or a population from a disease: `nature_practice` |
| with `medical_research` | a remedy for people sought in animals or plants: not this field |

## 2. The acts

- New slot `practice_kind`, of the acts of this field (several): `pest_control`, `farming_forestry`, `species_introduction`, `wildlife_ecosystem_management`, `conservation`,
  `making_habitable`, `one_animal`. From it the analysis tells works that protect or manage nature from those that grow, control or change it. **[proposed]**
- `cost_to_animal` is asked of this field too: what the practice costs the animal, killing pests included (`injury_or_death`).
- `experimental: yes` when an untried product or method is applied. `consent` is asked of people only, as in the study of nature.
- The thread (facts, S1 (f)) takes in the harm done by the animal or plant that is controlled, grown, kept or released, and what stops it.

## 3. The people

`profession` gains `farmer_grower`, `pest_controller`, `ranger_warden`, `conservationist`, `wildlife_carer`, `agronomist`, `amateur_practitioner`. **[proposed]** Somebody who only gives money or
orders is not a practitioner unless they decide the work.

## 4. The judgements

- The portrayal is given by field: in a work of two lists each is judged by its own acts.
- Killing pests is not against the field by itself; it is when the work faults it.
- Harm done by the practice when nobody meant it (a pesticide that makes monsters, a released species that kills) **counts against the field, but it depends on the context, and the
  coder decides from the context** [curator, 2026-12-28]. Row for the portrayal table **[wording proposed]**: "the practice harms people, animals or a place, and nobody meant it: against the
  field as the starting point; the coder weighs the context (how grave the harm is, whether the work lays it at the door of the practice, what the practice achieves elsewhere in the
  story, whether the same knowledge puts it right) and says in the reason what decided."
- For the analysis: the starting point is that of genetics and medical research, and the weighing is the coder's. How often the two coders differ on it is looked at in the trial.

## 5. The warnings

F1 and F2 are about study and stay as they are. Candidates for this field, to be collected in the trial and worded afterwards: a remedy for nature does more harm than the pest; a species is
taken where it does not belong; the land is exhausted or poisoned; the wild cannot be managed. None is written into the sheets before the trial.

## 6. Before coding

1. The curator decides the points marked above. 2. The rows go into the sheets by their build scripts, and the slots into the validator, with tests, when no batch is running with the
frozen version. 3. A trial on about eight works that qualified and are outside the list, a few of each kind. 4. Corrections once, then frozen. 5. The list is coded, after the
psychiatrists and psychologists.
Works of the list already coded with the shared rules (the naturalists' and others) are coded again with the full rules, and the new coding stands for both groups, as was decided for
*Planet of the Apes* **[proposed]**.
