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
- 400 storylines are in both cells of genetics; 13 works are in two cells or more, not only in those two.

Decided by the curator (2026-12-28):

- The columns: seeking knowledge (science) and applying it (technology). Genetic research is the acts that are
  experiments or aim to learn; every other genetic act is technology. No search was made for applied knowledge
  of nature: its place is empty because nothing was collected, not because there are no such stories.
- Harm not sought is what nobody foresaw and what was accepted as a cost, a story with both counting once; harm
  sought was meant, or was the chosen means (quarantine, restraint). The counts give the two apart too.
- Sought or accepted harm counts only through the field's own work, by those who practise it. Harm meant
  outside it (`outside`: outsiders, a court that punishes a doctor, a practitioner's own crimes) is not drawn.
- What a made being that escaped does is unforeseen. What one made as a weapon does to others is sought when it
  means the harm or somebody used it or set it loose as a weapon; if it got loose or out of control, unforeseen.
- Harm that came later counts only when the story blames it on the work: its act is among those the coders gave
  for a warning about the field. `by_own_acts` in the counts is the harm of the cell's own acts alone.
- Harm to animals apart (`harm_to_animals`), harm in defence left out.
- In medical practice what nobody does (the illness, a complication) is no harm of the doctor's.

The problems are the warnings of the stories, but for those a story shows to be unfounded; a story counts once
under each. The colour is that of the harm in the acts given for the warning, the most deliberate when there
are several. `not_told` (grey): the warning is only voiced, or no harm is coded in its acts, or its intention is
unclear, or it is done outside the field's work. Of the problems of all the stories, whatever their share:
nature_research 27 of 80, medical_research 54 of 176, genetic_research 498 of 1273, medical_practice 66 of 105, genetic_technology 684 of 1708.
In medical practice much refused care is done by others or has no harm coded.

Set by the session:

- The groups of the problems, their short labels, the split by colour with a grey rest and the darkest shade
  (75%). A problem is drawn when at least 10% of the stories of some column show it; the counts have all.
- In genetics a warning is in research or in technology when one of the acts given for it is of that cell or was
  caused by one that is; it can be in both, or in neither, and then it is not counted.
- Not asked in genetics: the warnings about care (E) and about nature and animals (F), added after most of its
  works were coded. 0 of the genetics storylines have one of them all the same, not counted.
- Harm whose intention the coders left open is `unclear`; the stories where all of it is, `only_unclear`.
- Plain counts, not weighted by the draws; no tests or intervals. The groups of nature and medicine are small:
  one work is about one point.

Files: `harm_problems.svg`; `harm_counts.csv` (a row per cell, column of the table and kind of harm, with those
not drawn); `problem_counts.csv` (a row per problem, cell where it was asked and kind of harm).
