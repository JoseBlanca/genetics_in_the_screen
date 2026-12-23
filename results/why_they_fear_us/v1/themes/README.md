# Themes of genetics fiction over time

Written by `code/analysis/themes_over_time.py`; do not edit. Its input is `../inputs/population.csv`, a
snapshot of every entry of the database (see `../manifest.json`).

- 1315 works from 1600 entries in scope, the draws' scope (353 entries out of scope: 16 documentaries, 263 with genetics only mentioned, 74 in no group of the site).
- The scope is applied to each entry, as in the draws; then a series and its episodes in scope are one
  work, dated by the earliest year among them, with the union of their tags. An episode out of scope
  neither dates its series nor adds its tags.
- Themes: the entries' thematic tags (AI-assigned; about a third double-coded and agreed or adjudicated;
  none reviewed by the curator). Eugenics or nature vs nurture: a work with either tag (the curator,
  2026-12-22). A work can carry several themes, so the panels do not add up.
- The whole database, not the coded sample: what the collection holds, not all fiction ever made.
- Periods: the decades, those before 1960 merged; periods of fewer than 20 works, drawn hollow: before 1960 (18), 1960s (17).
- Events (the curator, 2026-12-22; cloning's 2026-12-23), each on the point of its period: Eugenics or nature vs nurture: 1946-47 Nuremberg Doctors' Trial; Mutants: 1952 first H-bomb test; Cloning: 1971 Watson: “Moving Toward the Clonal Man”, 1997 Dolly the sheep announced; Genetic engineering: 1975 Asilomar: recombinant DNA reaches the news.
- `themes_by_period.csv`: one row per period and theme, in the order of the chart. Plain counts.
