# Exploration: how genetics is portrayed (2026-12-22)

The pilot pies (`code/analysis/pilot_pies.py`, unchanged) run on the snapshot `results/why_they_fear_us/v1/inputs/` of
2026-12-22: 192 works (pilot 98, batch 2 94), **before** the targeted revision of 2026-12-22 (a few portrayals may move).
Plain counts, one vote per work (series from their arcs); not weighted by the draws (the combined weight is not decided).
The subtitles were edited by hand ("all batches"). `by_batch.py`: pilot against batch 2.

`storylines.py` (2026-12-22): the portrayal by storyline (the unit, curator 2026-12-21) and the outcome by work
(coded once per work), with the revisers' 5 portrayal changes read from `runs/codification/revision_1222/merged/`
(not settled); plain and weighted (1/inclusion probability, normalised within each draw: one candidate reading,
the combination of the draws is not decided). `acts_harm.py`: act by act, the share of genetic acts that are in
the chain (`acts`) of at least one warning entry; before the revision (it removes 4 entries).
