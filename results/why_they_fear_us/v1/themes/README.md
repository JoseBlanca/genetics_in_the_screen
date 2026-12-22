# Themes of genetics fiction over time

Written by `code/analysis/themes_over_time.py`; do not edit. Its input is `../inputs/population.csv`, a
snapshot of every entry of the database (see `../manifest.json`).

- 1315 works from 1600 entries in scope (353 entries out of scope: documentaries, and
  works where genetics is only mentioned and that are in neither the eugenics nor the nature-nurture group).
- A series and its episodes are one work, dated by the earliest year among them, with all their tags.
- Themes: the entries' thematic tags (AI-assigned; about a third double-coded and agreed or adjudicated;
  none reviewed by the curator). Eugenics or nature vs nurture: a work with either tag (the curator,
  2026-12-22).
- The whole database, not the coded sample: what the collection holds, not all fiction ever made.
- Periods: the decades, those before 1960 merged; the first two are small and drawn hollow.
- Events (the curator, 2026-12-22), each on the point of its period: Eugenics or nature vs nurture: 1946-47 Nuremberg Doctors' Trial; Mutants: 1952 first H-bomb test; Cloning: 1978 first test-tube baby; Genetic engineering: 1975 Asilomar: recombinant DNA reaches the news.
- `themes_by_period.csv`: one row per period and theme, in the order of the chart. Plain counts.
