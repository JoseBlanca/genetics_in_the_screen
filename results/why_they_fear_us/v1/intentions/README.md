# Do good intentions turn out well?

Written by `code/analysis/intention_outcome.py`; do not edit. Input: `../inputs/practitioner_intentions.csv`, made
by `code/practitioner_intentions.py`, whose heading gives the exact rules, and `../inputs/harm_cells.csv`, for the
works with an act of each cell. The runs and the versions of the rules are in `../inputs/codings/works.csv`,
`../inputs/medicine.csv` and `../inputs/nature.csv`; the works left out before (not rated, not driven by the
activity, not coded) in `../fields/README.md`, and the storylines of genetics without an act of a cell in
`../harm_problems/README.md`.

Decided by the curator (2026-12-28):

- Intentions are read from the practitioner's own point of view: a eugenicist who believes he helps humanity
  means well, and so does somebody who wants to cure a loved one.
- They are those of the person's acts in each cell: a geneticist who makes a weapon is not selfish for it in
  research too.
- What is made does not tell what its maker seeks. Making food, labour, a spectacle or material is for money only
  when the story shows that motive. A weapon is not made to harm when it is also to protect or contain, or when
  its maker only follows orders, unless cruelty is shown.
- An army that defends means well; one that invades is selfish.
- Telling shared knowledge from prestige waits for a later recoding.

Set by the session:

- To mean well: to help, for knowledge, for a cause, or a private goal for a loved one (with to help, or with love
  or compassion among the motives). Selfish: money, power, revenge, to harm, any other private goal, and
  prestige (reputation or ambition among the motives of the acts of the cell).
- The unit is the work, once in a cell, with the central practitioners of all its storylines who do or order an act
  of the cell. `all_mean_well`: all of them do. `somebody_selfish`: one at least is selfish, also when they mean
  well too. `not_stated_for_some`: the intention of one is not stated and nobody is selfish; not drawn. The other
  groups are parts of `all_mean_well`, by the aims somebody has; they overlap.
- The outcome is the coders' judgement of how the work of the field turns out in the whole work, not of these
  people's acts: one judgement for a series, and the same for both cells of genetics.
- What somebody sought in an act that was stopped is not read. Reading it too would give, in genetic research, 81%
  harmful when all mean well and 85% when somebody is selfish; in genetic technology, 70% and 85% (2026-12-28).
- Whether an army defends or invades was read by a session in the plots (`../inputs/army_stances.csv`).
- 86 central people have a military aim and no stance in that table; their other aims decide. In
  13 works the group would change if they invaded: Battle for the Lost Planet, Carnivore, Deadline, Doghouse, No One Sleeps, Pandemic, Piranha II: The Spawning, Search and Destroy, The Butcher's Knife Cares Not for the Lamb's Cry, The Crazies, The Gorge, Virus, WXIII: Patlabor the Movie 3.

Limits:

- The outcome is not judged alike in every field. By the coder sheets the side effects and accidents of proper care
  do not count against medical practice, but every harm of an experiment counts against medical research. So part
  of the contrast between those two is in the coding, not in the stories; compare the two bars of one field.
- The coders know the plot when they judge, so intention and outcome are not independent: a story that ends badly
  may make its scientist look more selfish.
- Knowledge for its own sake and for fame cannot be told apart: the sheets' `curiosity` has both.
- Many acts have no motive stated, so money and prestige are undercounted, and many intentions in genetic
  technology are not stated. When several people do an act together, each has all its motives.
- Self-preservation, jealousy and pleasure are not counted, neither as selfish nor as meaning well.
- Some groups are small, as the shares below show with their counts. Plain counts, not weighted by the draws; no
  tests or intervals.

- Works with an act of the cell but no central practitioner who does or orders one, left out:
  nature_research 40 of 97, medical_research 20 of 89, genetic_research 38 of 346, medical_practice 46 of 98, genetic_technology 48 of 509.
- Of the works counted here, 284 are in both cells of genetics, and 4 in cells of different fields.

| cell | group | works | positive | neutral | mixed | negative |
|---|---|---|---|---|---|---|
| nature_research | all_mean_well | 30 | 63% (19) | 10% (3) | 13% (4) | 13% (4) |
| nature_research | somebody_selfish | 24 | 33% (8) | 4% (1) | 25% (6) | 38% (9) |
| nature_research | not_stated_for_some | 3 | 67% (2) | 0% (0) | 33% (1) | 0% (0) |
| nature_research | all_mean_well_some_to_help | 18 | 83% (15) | 6% (1) | 0% (0) | 11% (2) |
| nature_research | all_mean_well_some_for_knowledge | 29 | 62% (18) | 10% (3) | 14% (4) | 14% (4) |
| nature_research | all_mean_well_some_for_a_cause | 6 | 100% (6) | 0% (0) | 0% (0) | 0% (0) |
| nature_research | all_mean_well_only_for_knowledge | 11 | 27% (3) | 18% (2) | 36% (4) | 18% (2) |
| medical_research | all_mean_well | 29 | 14% (4) | 0% (0) | 10% (3) | 76% (22) |
| medical_research | somebody_selfish | 39 | 5% (2) | 3% (1) | 21% (8) | 72% (28) |
| medical_research | not_stated_for_some | 1 | 0% (0) | 0% (0) | 0% (0) | 100% (1) |
| medical_research | all_mean_well_some_to_help | 19 | 21% (4) | 0% (0) | 11% (2) | 68% (13) |
| medical_research | all_mean_well_some_for_knowledge | 26 | 15% (4) | 0% (0) | 8% (2) | 77% (20) |
| medical_research | all_mean_well_some_for_a_cause | 4 | 0% (0) | 0% (0) | 0% (0) | 100% (4) |
| medical_research | all_mean_well_only_for_knowledge | 8 | 0% (0) | 0% (0) | 12% (1) | 88% (7) |
| genetic_research | all_mean_well | 134 | 4% (6) | 2% (3) | 13% (18) | 80% (107) |
| genetic_research | somebody_selfish | 168 | 0% (0) | 1% (1) | 14% (24) | 85% (143) |
| genetic_research | not_stated_for_some | 6 | 0% (0) | 0% (0) | 17% (1) | 83% (5) |
| genetic_research | all_mean_well_some_to_help | 53 | 6% (3) | 2% (1) | 19% (10) | 74% (39) |
| genetic_research | all_mean_well_some_for_knowledge | 118 | 5% (6) | 3% (3) | 11% (13) | 81% (96) |
| genetic_research | all_mean_well_some_for_a_cause | 20 | 0% (0) | 0% (0) | 10% (2) | 90% (18) |
| genetic_research | all_mean_well_only_for_knowledge | 61 | 5% (3) | 3% (2) | 7% (4) | 85% (52) |
| medical_practice | all_mean_well | 36 | 67% (24) | 14% (5) | 6% (2) | 14% (5) |
| medical_practice | somebody_selfish | 12 | 25% (3) | 0% (0) | 17% (2) | 58% (7) |
| medical_practice | not_stated_for_some | 4 | 50% (2) | 0% (0) | 0% (0) | 50% (2) |
| medical_practice | all_mean_well_some_to_help | 35 | 69% (24) | 11% (4) | 6% (2) | 14% (5) |
| medical_practice | all_mean_well_some_for_knowledge | 14 | 64% (9) | 29% (4) | 0% (0) | 7% (1) |
| medical_practice | all_mean_well_some_for_a_cause | 1 | 100% (1) | 0% (0) | 0% (0) | 0% (0) |
| medical_practice | all_mean_well_only_for_knowledge | 1 | 0% (0) | 100% (1) | 0% (0) | 0% (0) |
| genetic_technology | all_mean_well | 62 | 11% (7) | 2% (1) | 13% (8) | 74% (46) |
| genetic_technology | somebody_selfish | 296 | 0% (1) | 0% (1) | 15% (44) | 84% (250) |
| genetic_technology | not_stated_for_some | 103 | 3% (3) | 5% (5) | 11% (11) | 82% (84) |
| genetic_technology | all_mean_well_some_to_help | 52 | 12% (6) | 2% (1) | 13% (7) | 73% (38) |
| genetic_technology | all_mean_well_some_for_knowledge | 1 | 0% (0) | 0% (0) | 0% (0) | 100% (1) |
| genetic_technology | all_mean_well_some_for_a_cause | 16 | 0% (0) | 0% (0) | 6% (1) | 94% (15) |

Files: `intention_outcome.svg`; `outcome_counts.csv` (a row per cell, group and outcome).
