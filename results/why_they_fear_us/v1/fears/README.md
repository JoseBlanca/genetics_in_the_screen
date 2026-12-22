# What the storylines fear

Written by `code/analysis/fear_wheel.py`; do not edit. The inputs, their runs and rules versions are in
`../README.md` and `../manifest.json`.

- 234 rated storylines (the unit, as in `../portrayal/`); 7 warnings of storylines
  not rated left out.
- The fears group the warnings of the warnings sheet (the curator, 2026-12-22); `warning_counts.csv` gives
  each warning's fear. A storyline counts once under each warning it carries and once under each fear, so
  the shares add to more than 100%. The warnings outside the list (`other`) count as one warning.
- 11 warnings the story rejects (shows unfounded) left out: no fear (the curator,
  2026-12-22).
- 11 rated storylines carry no warning shown: 9 have none, 2 only the cover-up.
- Not shown: the cover-up (B8): 58 storylines. It hides the problems the other warnings show.
- Examples: among works whose genetics is the plot's theme, with the warning central and endorsed, the most
  IMDb votes (`../inputs/votes.tsv`); each work once, the warnings with fewest candidates first.
- The pictograms are drawn for this project (`code/analysis/pictograms.py`); defying death, fear turned on
  science and the other warnings have none, and no name on their segment (the curator, 2026-12-22).
- `fear_counts.csv` is in the order of the fears below; `warning_counts.csv` is sorted by code as text;
  its `example` is `none` when no work qualifies and `not_applicable` for `other`.
- Plain counts, not weighted by the draws (how to combine the two draws is not decided).

| fear | storylines |
|---|---|
| Science gone wrong | 121 |
| A society ranked by genes | 102 |
| Biological weapons | 86 |
| Altered human nature | 68 |
| The creation turns against us | 68 |
| Defying death | 7 |
| Fear turned on science | 3 |
| Other warnings | 14 |
