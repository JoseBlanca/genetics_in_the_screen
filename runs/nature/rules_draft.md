# The naturalists: draft of the coding rules (2026-12-25)

Decisions: `runs/medical/decisions.md`, 10. This draft adds one field to the shared sheets (`runs/shared/sheets/`); everything not named here stays as it is.
It goes into the sheets only after the medical trial, when the shared rules are corrected and frozen, and then has its own small trial. Coders do not read
this file. The curator settled the borderline cases on 2026-12-25; the one point still marked **[proposed]** waits for them.

## 1. The field

Id: `nature_study`. Definition: *studying living nature to know it: watching, following, describing, collecting, classifying or testing animals, plants or their
environment, in the wild or in captivity, whatever the person's profession or title.* Fossils belong to it. As in every field, what the story presents
decides: living dinosaurs and invented species count.

| Case | Rule |
|---|---|
| a biologist who does none of the work in the story | does not bring in the field |
| the expert who explains an animal that attacks people | the examining, tracking and explaining are acts of the field; the relevance question decides whether it is more than a mention [curator, 2026-12-25] |
| research on animals for a medical or genetic end (a drug tried on monkeys) | `medical` or `genetic` only, unless the story also shows the study of nature |
| the search for a cure in the forest | `medical`; also `nature_study` when plants or animals are studied for themselves **[proposed]** |
| treating a sick or wounded animal | `veterinary` |
| hunting, trade, training for shows, zoos | no field, unless somebody also studies the animals [curator, 2026-12-25] |
| defending nature (against poachers, a dam, whalers) | `nature_study` when done by those who study it or because of what the study found; activism with no study is no field [curator, 2026-12-25] |
| watching animals for pleasure (birdwatching) | counts when the person seeks to know, record or find them [curator, 2026-12-25] |
| studying extraterrestrial life | counts when it is studied as nature; an alien studied as an enemy or a patient does not [curator, 2026-12-25] |

## 2. New slots of an act

For the acts of this field, and for every act on an animal done for knowledge in any other field, so that the groups can be compared.

| Slot | Values | Rule |
|---|---|---|
| `animal_experiment` (exists; wording tightened) | `yes` · `no` | does the researcher **change something to see what happens**? Watching, following, tagging, sampling, collecting and keeping: `no`. Playing calls to see whether whales answer, teaching a chimpanzee to sign, vivisection: `yes` |
| `plant_experiment` | `yes` · `no` | the same question for plants |
| `cost_to_animal` | `none` · `disturbance` (caught, tagged, frightened, moved, kept in captivity) · `injury_or_death` · `not_stated`; `not_applicable` for plants, fossils and remains found dead | what the study itself costs the animal, not what others do to it. The gravest that the story shows for that act |

The two answers are independent: a collector who shoots birds is `no` and `injury_or_death`; the whale recordings are `yes` and `none`.
Each kind of study in a work is one act with its own answers. The program derives the work's most invasive study, by cost first and by experiment second.

The present sheet says "or uses one to learn from it", which would make tagging an experiment. The curator chose the tighter wording for all groups (2026-12-25); it goes in
when the rules are corrected after the trial; the works already coded for genetics were not asked the second question.

## 3. Which acts are coded

- Names of the acts as now: watching and finding out: `discover`; keeping an animal in order to study it: `use`; killing for a collection: `damage`; protecting: `care`.
- **An attack by a wild animal** is on the thread when the field drives the story and the animal is what is studied or explained: agent the animal, agency
  `instinctive`, field `none`. Without this, the facts would show the naturalist and not the danger; the conflicts already keep nature's harm (NV) apart from
  harm that somebody made or released (MV), so no new mark is needed for the source of the danger.
- **Consent** is asked for people only (a people studied by an expedition, a guide put at risk). Harm to an animal is seen in `cost_to_animal` and the outcomes.
- **Defence of nature** is marked on the work: `defends_nature: yes / no`.

## 4. The people

- `profession` (list) gains `zoologist` · `botanist` · `ecologist_naturalist` · `ethologist_primatologist` · `marine_biologist` · `insect_or_bird_specialist` ·
  `palaeontologist` · `biologist_not_stated` · `amateur_naturalist`. Selection never depends on it.
- The traits of the practitioners' sheet hold as they are. `overreach` and `organisation` need an example from this group.

## 5. Judgements

- `portrayal` is given by field, as now: in a work of two lists each is judged by its own acts.
- What counts for or against the field: the work's view of the studying, of what is learnt and of what it costs. Whether an animal that kills
  people speaks against those who study it depends on how the work shows it, as in the genetics works [curator, 2026-12-25].
- Warnings: open the list to the dangers this group may bring (a wild place disturbed or opened to exploitation by its discovery); collect them in the trial.

## 6. Before coding

1. Borderline cases: settled. 2. Shared rules corrected after the medical trial. 3. These rows written into the sheets by their build scripts, and
the slots into the validator, with tests. 4. A small trial, including works that also belong to genetics or medicine. 5. Rules frozen, 100 works coded.
