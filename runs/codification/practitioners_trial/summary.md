# Practitioners trial: summary (2026-12-20)

Two blind Opus coders per batch, 25 batches, 93 works, 411 person-unit records; sheet draft 3 with
rulings 7–8. Every file passed `code/practitioners.py check`. Agreement: `agreement.csv`
(`uv run code/practitioners.py agree runs/codification/practitioners_trial`); every disagreement
with both evidence lines: `disagreements.csv` (455 cells of 6576).

- Krippendorff's α on every value: 0.81 (attitude to own work) to 0.95 (capacity). On the value
  where both coders gave one: 0.79 to 1.00. On shown or not: 0.74 (manner) to 0.91 (warmth).
- Of the 455 disagreements, 321 are one coder giving a value and the other `not_shown`, 110 are two
  different values, 24 come from a capacity split turning the scientist-only traits off.
- Capacity: 15 splits, 3 of them across the scientist line (switching eight traits).
- Sparse traits: both coders gave a value for manner in 27 records, practical sense 25, mental
  state 38, life outside work 38.
- Caveat: both coders are the same model with the same sheet; agreement between them is an upper
  bound on agreement with a human reader. The curator's spot-check is the other half.

Definition problems the coders raised: `session_notes.md`.
