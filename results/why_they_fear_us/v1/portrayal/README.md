# How the storylines portray genetics

Written by `code/analysis/storyline_portrayal.py`; do not edit. The inputs, their runs and rules
versions are in `../README.md` and `../manifest.json`.

- 234 storylines in 180 works; 12 works not rated (tags only) left out.
- The storyline is the unit (the curator, 2026-12-21): a film, an episode or a series not split
  into units is one storyline, with its whole-entry portrayal; a series coded in units gives one
  storyline per unit. Here 15 series coded in units counted by their 69 units; their
  whole-entry values are not counted.
- A storyline is a coded unit, not a storyline of the scope check: a series the coders did not
  split counts once, even where the scope check lists several storylines in it (the split step
  is still pending).
- The ring puts mixed and negative together as some negative (the curator, 2026-12-22).
- Plain counts, not weighted by the draws (how to combine the two draws is not decided).

Files: `portrayal.svg`; `portrayal_counts.csv` and `portrayal_ring_counts.csv` (storylines by
value and by ring group; the not-rated row counts works, each one storyline); `storylines.csv`.
