# Pilot: descriptive pies

Made by `uv run code/analysis/pilot_pies.py` on 2026-12-20, from `results/codings/works.csv` and
`units.csv` (the trial100 coding, `runs/archive/codification_trial100`: sheet B with decisions
22-32; the genetic-test rule of 2026-12-18 not applied). 98 works: 91 coded in full, 7 tags only.

- `portrayal.svg`, `portrayal_counts.csv`: the 91 rated works by `overall_portrayal`
  (= `science_valence`, 3_judgements.md §14.6). The 7 tags-only works are not rated.
- `outcome.svg`, `outcome_counts.csv`: the 90 works rated by `intervention_outcome` (how the
  genetic intervention turns out, `evaluate_titles.md`). The outer ring (curator, 2026-12-20)
  groups them as positive, neutral and some negative (mixed + negative);
  `outcome_group_counts.csv` has the group counts. Left out: 1 work with no genetic
  intervention (`not_applicable`) and the 7 tags-only works. Same order and colours as the
  portrayal pie, since the values are the same.
- `tension.svg`, `tension_counts.csv`: the 43 works whose story stages nature, nurture or will
  (an AC-H1 conflict), by `what_makes_us` (3_judgements.md §15.1). 48 coded works have no AC-H1 entry; the 7
  tags-only works have conflicts coded but no `what_makes_us`, and are left out.
  The chart has two rings (curator, 2026-12-20): inside, each value; outside, the broad groups
  Nature, Together, Not nature (nurture, will, heredity defeated with the force unstated, and luck)
  and Open. `tension_group_counts.csv` has the group counts.
- `tension_works.csv`: each work's value and its source.

Series: the 12 series coded in arcs have `what_makes_us` = `flagged` in works.csv. Their value is
pooled from their arcs, one vote per arc, as the portrayal is (docs/rulings.md, "Analysis of the
pilot", 1). Dark Angel comes out `open`; Guilty Crown `none`.

- `weighted_shares.csv`, made by `uv run code/analysis/weighted_shares.py`: the plain share of each value
  and the share weighted by 1/p (the curator, 2026-12-20), for the portrayal, the outcome, what makes us
  and the warnings. `p` is each work's chance of being drawn
  (`inclusion_probability` in `runs/archive/codification_trial100/works.json`). The weighted shares
  describe the works that could be drawn, each series counted once. All 98 works are asked about warnings,
  the tags-only ones too, and a work can have several, so those shares add up to more than 1. Two drawn
  works were ruled out of scope and are not in the tables (tt0359374, tt1242460).

The pies count the pilot works as they are, so they describe the sample: eugenics and nature-nurture works
and early decades were drawn more often.

Run again on 2026-12-20 on the revised codings (pending items 1 and 5-9 applied): no count changed.
