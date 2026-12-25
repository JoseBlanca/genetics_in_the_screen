# Exploration: observing, altering or creating a being (2026-12-25)

**Promoted 2026-12-25** to `code/analysis/scientist_deeds.py` (results in `results/why_they_fear_us/v1/deeds/`).
Its rules changed in the review (acts that never happened and germs made from a person's cells do not count),
so its numbers differ a little from the ones here.

Question (the curator, 2026-12-25): is a scientist shown differently for observing, altering or
creating a being, when the being pays no cost? The definitions are at the top of `deeds.py`.

- **Works:** the 584 settled in `works/codings/` at commit 9fcb0d02 (pilot to batch 6), not the
  snapshot of `results/why_they_fear_us/v1/inputs/`, which has 192. Tables rebuilt with `codings_tables.py`.
- **People:** individual scientists and clinicians; `people.csv` has one row per person and storyline.
- **Tables:** `people`, `works` and `judged` are counts; the rest are percentages of those judged, one
  vote per work in each cell. Not weighted by the draws. No tests or intervals.
- **Figure:** `panel.svg`, drawn from `people.csv` by `panel.py`; the people who only use a being are left out of it.
- **Not reviewed.** Eight rows were checked by hand against the codings.

Cautions:
- `made_for` was thought of after reading the clean cases, so it needs testing on new works.
- The sheets never count coming into existence as a harm, so a "costless" creation can still wrong
  the being (clones made as spare bodies).
- The sheets tell coders not to endorse a scientist whose genetic work brings disaster.
- A third of the observers are not judged, because they are minor characters.
- Clean cells (no cost, no later harm, nobody else harmed) are small.
