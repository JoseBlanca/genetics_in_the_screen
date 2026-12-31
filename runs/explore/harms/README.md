# Exploration: the harms shown in genetics, in medical treatment and in medical research (2026-12-27)

Question (the curator, 2026-12-27): compare the harms shown in genetics, in medical healing and in medical experimentation.
`harms.py` prints the tables and writes `harms.csv` (a row per story) and `harms.svg`. Not reviewed; plain counts, unweighted.

- A story shows a harm when an act of the field that happened, or something caused by it down the chain, harms somebody so.
  It counts once per kind, whoever suffers it: patients, bystanders, practitioners, beings that were made.
- Genetics: rated storylines where a practitioner does a genetic act (60 without are left out), in research or not.
  Treatment and medical research: the works listed for each; the acts of that field, whoever does them.
- An illness's own harm is not an outcome of the treatment, but it counts as following from it when the coder linked the two
  (corrected after the review; the note under `harms.svg` here is wrong on this).
- The printed comparisons leave out made beings, keep only research acts (genetics) or practitioners' acts (medicine), and split by
  portrayal. The order of the three fields holds for death and loss of freedom in all of them.

## Promoted to v1 (2026-12-27)

The figure is now `results/why_they_fear_us/v1/harms/`, from `code/story_harms.py` and `code/analysis/field_harms.py`, with the same
rules. Only *Planet of the Apes* (tt0063442) differs, because it was coded again.

## Other ways to show it (2026-12-27)

The curator finds v1's 27 bars hard to read and wants to see that genetics stories show several harms at once.
`harms_together.py` reads v1's table (its counting, without what nobody does after a treatment) and writes:

- `how_many.svg`: how many kinds of harm a story shows (none, 1, 2 or 3, 4 or more), and which, as dots;
- `together.svg`: for each two kinds of harm, the share of the stories that show both; `pairs.csv` has all the pairs, with the
  share expected if the harms fell in the stories independently.

Not reviewed; to be judged by the curator. In genetics most pairs are little above the expected share (death and body 50%, expected 45%):
the pairs are common mainly because each harm is. The clearest exception is body and mind in treatment (26%, expected 16%; 25 works).
