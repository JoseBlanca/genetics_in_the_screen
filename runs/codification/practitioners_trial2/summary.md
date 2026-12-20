# Practitioners recode: summary (2026-12-20)

Sheet draft 4 (with the seven decisions taken after the first trial). Two blind Opus coders per
batch and one Opus adjudicator per batch: 25 batches, 93 works, 342 people, 411 person-unit
records. Every file passed `code/practitioners.py check`. The settled codings are in `adj_bXX/`,
with the reason for each settled disagreement in its `adjudications.md`.

## Agreement between the two coders (before adjudication)

`agreement.csv`, `disagreements.csv`; the first trial is in `../practitioners_trial/`.

- 382 differing cells of 6576 (first trial: 455). In 284 of them at least one coder gave
  `not_shown`, 11 others involve `not_applicable`, and 87 are two different values.
- Krippendorff's α on every value: 0.85 (redemption) to 0.96 (manner, practical sense); first
  trial 0.81 to 0.95.
- Capacity: 16 splits (first trial: 15).
- Mental state: both coders gave a value in only 28 records, and there α is 0.52.
- Recorded changes over time are not in the agreement measure. Coder 1 recorded 76, coder 2 75,
  63 the same; every difference has a written decision in the adjudications.
- Both coders are the same model with the same sheet, so this is an upper bound on agreement with
  a human reader. The curator's spot-check is still to do.

## Settled values, after the curator's three decisions

The final codings are in `settled/`. `adj_bXX/` keeps the codings before the decisions
(`decisions.md`); the recheck logs are in `recheck_1/` to `recheck_4/`. 326 values were rechecked
and 96 changed: 51 to `heads`, 34 capacities to `other`, 11 `sound` to `not_shown`.

- Capacity: scientist 175, authority 93, other 72, clinician 42, parent 29.
- Organisation: aligned 148, not shown 94, independent 82, heads 51, against 29, coerced 7.

Counts are records, not people or works: a person in several storylines counts once in each.
People coded `other` because they do no genetic work (34 records) still carry values for attitude,
organisation and the endings: an analysis of practitioners keeps `other` apart.

Definition problems raised by the coders: `session_notes.md`.
