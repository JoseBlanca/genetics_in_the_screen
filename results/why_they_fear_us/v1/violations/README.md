# The goods the stories show violated

Written by `code/analysis/violation_pie.py`; do not edit. Inputs: `../inputs/codings/works.csv`, `units.csv`
and `conflicts.csv`; their runs and rules versions are in `../README.md`.

- 201 of 246 storylines show a good harmed by someone and condemned (conflicts MV-<good>), 5 of them not rated for portrayal (they count: the curator, 2026-12-22). The other 45: 10 whose only harm is by no one (NV, left out: the curator, 2026-12-22), 35 with no violation.
- 33 storylines show a harm by no one (NV); 0 storylines of works whose conflicts were never coded left out.
- Violators not human (aliens, creatures) count. Keeping only the entries with a human among the violators
  moved the angles by under 1 point and the legend's shares by up to 2.5 (welfare, 86% to 84%) on the codings
  of 2026-12-22 (`runs/explore/violations/human_check.py`).
- A storyline counts once under each slice, so the slices add up to 551 storyline-slice pairs;
  a slice's angle is its storylines over that sum, its share in the legend its storylines over the storylines
  with a violation. The 555 storyline-good pairs are more: a storyline that harms two of the other
  goods counts once in their slice. Central and secondary entries alike.
- Other goods, one slice: esteem, possession, security, integrity, cleanliness (the curator, 2026-12-22, for the four smallest;
  cleanliness, harmed by no storyline so far, with them).
- Plain counts, not weighted by the draws (the curator, 2026-12-22).
- `slice_counts.csv`: per slice, in the order of the pie. `good_counts.csv`: per good of the sheet, with its
  slice. `violation_storylines.csv`: the storyline-good pairs, sorted by work, unit and good.
