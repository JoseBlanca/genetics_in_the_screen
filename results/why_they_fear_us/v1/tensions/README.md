# How much the stories favour one good, or stay undecided

Written by `code/analysis/tension_sides.py`; do not edit. Inputs: `../inputs/codings/works.csv`, `units.csv`
and `conflicts.csv`; their runs and rules versions are in `../README.md`.

- 353 of 790 storylines stage a moral tension (conflicts MT-* and WK), 11 of them not rated for portrayal (they count: the curator, 2026-12-22), in 524 storyline-tension pairs: a storyline counts once under each tension it stages, so the rows add up to more than the storylines. 0 storylines of works whose conflicts were never coded left out.
- 1 pair left out: the story stops before answering the tension (`no_ending`; the curator, 2026-12-25).
- Every tension of the sheet is staged by some storyline.
- One row per tension: pole 1, the good that limits or is owed, at the left; pole 2 at the right. The bar is
  all the tension's storylines: siding with pole 1 (the work endorses it, not who wins) to the left, undecided
  across the centre, siding with pole 2 to the right (the curator, 2026-12-22).
- Undecided: compromise, open, tragic and differs, all at the middle of the scale (the curator, 2026-12-22).
  Of the pairs, 20 answer a tension in different ways in different entries (two conflicts of the same storyline): `differs`.
- The dot is the mean position, pole 1 = 0, undecided = 50, pole 2 = 100 (the curator, 2026-12-22), as the
  posterior mean under a uniform Dirichlet(1, 1, 1) prior on the three shares; the
  whisker its 95% credible interval, from 1,000,000 simulated draws seeded with 20261222. A
  tension with few storylines is pulled toward the middle: 2 of 2 storylines for pole 2 would show 70, not
  100. `observed_position` in the table is the plain mean.
- The names of the tensions and goods are plain words for the sheet's table (conflicts sheet, §5).
- Plain counts, not weighted by the samples of works (the curator, 2026-12-22).
- `tension_counts.csv`: one row per tension staged, in the order of the figure (storylines, then code).
  `tension_storylines.csv`: the pairs behind it, sorted by work, unit and code.
