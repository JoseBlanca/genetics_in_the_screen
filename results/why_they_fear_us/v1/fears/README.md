# What the storylines fear

Written by `code/analysis/fear_wheel.py`; do not edit. The inputs, their runs and rules versions are in
`../README.md` and `../manifest.json`.

- 766 rated storylines (the unit, as in `../portrayal/`); 7 warnings of storylines
  not rated left out.
- The fears group the warnings of the warnings sheet (the curator, 2026-12-22); `warning_counts.csv` gives
  each warning's fear. A storyline counts once under each warning it carries and once under each fear, so
  the shares add to more than 100%. The warnings outside the list (`other`) count as one warning.
- 54 warnings the story rejects (shows unfounded) left out: no fear (the curator,
  2026-12-22).
- 34 rated storylines carry no warning shown: 31 have none, 3 only the cover-up.
- Not shown: the cover-up (B8): 158 storylines. It hides the problems the other warnings show.
- Examples: among works whose genetics is the plot's theme, with the warning central and endorsed, the most
  IMDb votes (`../inputs/votes.tsv`); each work once, the warnings with fewest candidates first.
- The pictograms are drawn for this project (`code/analysis/pictograms.py`); defying death, fear turned on
  science and the other warnings have none, and no name on their segment (the curator, 2026-12-22).
- `fear_counts.csv` is in the order of the fears below; `warning_counts.csv` is sorted by code as text;
  its `example` is `none` when no work qualifies and `not_applicable` for `other`.
- Plain counts, not weighted by the draws (how to combine the draws is not decided).

| fear | storylines |
|---|---|
| Science gone wrong | 424 |
| A society ranked by genes | 301 |
| Biological weapons | 294 |
| Altered human nature | 259 |
| The creation turns against us | 214 |
| Defying death | 31 |
| Fear turned on science | 18 |
| Other warnings | 37 |
