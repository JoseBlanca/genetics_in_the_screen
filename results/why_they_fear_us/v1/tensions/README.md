# Which good the stories side with

Written by `code/analysis/tension_sides.py`; do not edit. Inputs: `../inputs/codings/works.csv`, `units.csv`
and `conflicts.csv`; their runs and rules versions are in `../README.md`.

- 106 of 246 storylines stage a moral tension (conflicts MT-* and WK), 7 of them not rated for portrayal (they count: the curator, 2026-12-22), in 143 storyline-tension pairs: a storyline counts once under each tension it stages, so the rows add up to more than the storylines. 0 storylines of works whose conflicts were never coded left out.
- Every tension of the sheet is staged by some storyline.
- One line per tension: pole 1, the good that limits or is owed, at the left; pole 2 at the right. The dot is
  the share of the storylines that take a side (the work endorses pole 1 or pole 2, not who wins) which take
  pole 2; the whisker its 95% interval (Wilson). Compromise, open, tragic and differs are not ranked:
  counted beside the line, they do not move the dot.
- Of the pairs, 5 answer a tension in different ways in different entries (two conflicts of the same storyline) and count as not ranked (`differs`). Central and
  secondary entries alike.
- The names of the tensions and goods are plain words for the sheet's table (conflicts sheet, §5).
- Plain counts, not weighted by the draws (the curator, 2026-12-22).
- `tension_counts.csv`: one row per tension staged, in the order of the figure (storylines that take a side,
  then all, then code). `tension_storylines.csv`: the pairs behind it, sorted by work, unit and code.
