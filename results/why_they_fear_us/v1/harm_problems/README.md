# Harm and problems in seeking knowledge and in applying it

Written by `code/analysis/harm_problems.py`; do not edit. Input: `../inputs/harm_cells.csv`, made by
`code/harm_cells.py` from the codings tables, the naturalists' and the medical works (`../inputs/nature.csv`,
`../inputs/medicine.csv`) and their settled codings; its heading gives the exact rules. The runs and the
versions of the rules are in those two tables and in `../inputs/codings/works.csv`; the works left out before
this table (not rated, not driven by the activity, not coded) in `../fields/README.md`.

- nature_research: 97 works.
- medical_research: 89 works.
- genetic_research: 441 storylines in 346 works; left out: 325 without an act of the cell.
- medical_practice: 98 works.
- genetic_technology: 665 storylines in 509 works; left out: 101 without an act of the cell.
- 400 storylines are in both cells of genetics and 60 of the 766 in neither; 13 works are in two cells or more, not only in those two.

Decided by the curator (2026-12-28):

- The columns: seeking knowledge (science) and applying it (technology). Genetic research is the acts that are
  experiments or aim to learn; every other genetic act is technology. No search was made for applied knowledge
  of nature: its place is empty because nothing was collected, not because there are no such stories.
- Harm not sought is what nobody foresaw and what was accepted as a cost, a story with both counting once; harm
  sought was meant, or was the chosen means (quarantine, restraint). The counts give the two apart too.
- Sought or accepted harm counts only through the field's own work, by those who practise it. Harm meant
  outside it (`outside`: outsiders, a court that punishes a doctor, a practitioner's own crimes) is not drawn.
- What a made being does is unforeseen, also when it escaped. What one made as a weapon does is sought when it means
  the harm, or when somebody used it or set it loose as a weapon; without either, a weapon that got loose or out of
  control does unforeseen harm. Harm to those who practise the field is always unforeseen when a made being does it.
- A being is changed when the act changes it, not when it is only harmed or helped by the change of another, as a
  mother whose unborn child is infected. Where the coding does not show which, a session read the act
  (`../inputs/changed_beings.csv`, with the reasons). Whoever an experiment is done on counts too.
- In genetics the harm of an act of the field counts only in the cell of that act. When research leads to an attack
  with what it found, the harm of the attack is technology's, not also research's. Harm that no act of the field did
  (what a creation does) counts in each cell whose acts caused it.
- Somebody who practises the field and was changed by its work, as a scientist who tries the serum and becomes a
  monster, does unforeseen harm in what is not the work, from the change on, unless with another who was not changed.
- Harm in acts of the field that were stopped counts as that of the others. Nobody is a creation of the work before
  the act that makes or changes them.
- Harm that came later counts only when the story blames it on the work: its act is among those the coders gave
  for a warning about the field. `by_own_acts` in the counts is the harm of the cell's own acts alone.
- Harm to animals apart (`harm_to_animals`), harm in defence left out, also when defending is an act of the field
  (locking up a creature that killed).
- In medical practice what nobody does (the illness, a complication) is no harm of the doctor's.

The problems are the warnings of the stories about the field of the cell, but for those a story shows to be
unfounded; a story counts once under each. The colour is that of the harm in the acts given for the warning, the most
deliberate when there are several; unlike in `harm`, harm to animals is seen too, and in nature and medicine also acts
that the field's acts did not cause or that were stopped. `no_kind` (grey): the warning is only voiced, or no harm that
counts is coded in its acts, or its intention is unclear, or it is done outside the field's work, or, in genetics, by
an act of the other cell. Of the problems of
all the stories, whatever their share: nature_research 26 of 80, medical_research 54 of 176, genetic_research 594 of 1273, medical_practice 66 of 105, genetic_technology 759 of 1708.
In medical practice much refused care is done by others or has no harm coded.

Set by the session:

- The groups of the problems, their short labels, the split by colour with a grey rest and the darkest shade
  (75%). A problem is drawn when at least 10% of the stories of some cell show it; the counts have all.
- In genetics a warning is in research or in technology when one of the acts given for it is of that cell or was
  caused by one that is; it can be in both, or in neither, and then it is not counted.
- Warnings left out, as they are about another field (nature and medicine) or have no such act (genetics, with the
  storylines without an act of the cell): nature_research 30 of 111, medical_research 71 of 248, genetic_research 964 of 2238, medical_practice 26 of 132, genetic_technology 527 of 2238.
- A genetic act whose purpose the coders left open is technology, by the rule above.
- Not asked in genetics: the warnings about care (E) and about nature and animals (F), added after most of its
  works were coded. 0 of the genetics storylines have one of them all the same, not counted.
- Harm whose intention the coders left open is `unclear`; the stories where all of it is, `only_unclear`.
  `none` is no harm that counts, by the rules above: most of those stories have some that does not.
- Plain counts, not weighted by the draws; no tests or intervals. The groups of nature and medicine are small:
  one work is about one point.

Files: `harm_problems.svg`; `harm_counts.csv` (a row per cell, harm counted and kind, with those
not drawn); `problem_counts.csv` (a row per problem, cell where it was asked and answer).
