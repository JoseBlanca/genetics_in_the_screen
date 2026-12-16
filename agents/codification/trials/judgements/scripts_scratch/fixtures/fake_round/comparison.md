# Judgements, round 1: comparison of the coders

Files read: A1 1; A2 1; B1 1; B2 1.
Alpha (raw percent agreement, number of items). Across sheets: every A x B pair per item, each item weighted once. `flagged` values left out. With n this small, read the percentages next to alpha.

| Measure | within A (A1 x A2) | within B (B1 x B2) | across (A x B) |
|---|---|---|---|
| element judgement (both judged) | 0.90 (94%, n=16) | 0.90 (94%, n=16) | 0.95 (97%, n=17) |
| direction, ordinal | 1.00 (100%, n=13) | 1.00 (100%, n=13) | 1.00 (100%, n=14) |
| direction, nominal | 1.00 (100%, n=13) | 1.00 (100%, n=13) | 1.00 (100%, n=14) |
| fate_earned | undefined (100%, n=1) | undefined (100%, n=1) | undefined (100%, n=1) |
| fate_just | undefined (100%, n=1) | undefined (100%, n=1) | undefined (100%, n=1) |
| overall_portrayal | 0.00 (0%, n=1) | 0.00 (0%, n=1) | 0.50 (50%, n=1) |
| science_valence | 0.00 (0%, n=1) | 0.00 (0%, n=1) | 0.50 (50%, n=1) |
| what_makes_us | undefined (100%, n=1) | undefined (100%, n=1) | undefined (100%, n=1) |
| identity_stance | undefined (100%, n=1) | undefined (100%, n=1) | undefined (100%, n=1) |
| intervention_outcome | undefined (100%, n=1) | undefined (100%, n=1) | undefined (100%, n=1) |
| analyst_reading | 0.00 (0%, n=1) | 0.00 (0%, n=1) | 0.50 (50%, n=1) |
| count_check | undefined (100%, n=1) | undefined (100%, n=1) | undefined (100%, n=1) |
| scientist_ethics (per scientist) | 1.00 (100%, n=2) | 1.00 (100%, n=2) | 1.00 (100%, n=2) |

## Informativeness (elements judged)

| Pair | works | judged by first | by second | both | union | overlap (Jaccard) |
|---|---|---|---|---|---|---|
| A1-A2 | 1 | 17 | 16 | 16 | 17 | 0.941 |
| A1-B1 | 1 | 17 | 17 | 17 | 17 | 1.0 |
| A1-B2 | 1 | 17 | 16 | 16 | 17 | 0.941 |
| A2-B1 | 1 | 16 | 17 | 16 | 17 | 0.941 |
| A2-B2 | 1 | 16 | 16 | 16 | 16 | 1.0 |
| B1-B2 | 1 | 17 | 16 | 16 | 17 | 0.941 |

## The count against the judgement

The tier count (first) against the coder's portrayal judgement (second); in rounds before the judgement, the formula's portrayal against `analyst_reading`. Whole entries; units of series counted apart.

| Coder | works | agree | share | differing | units | units agree | units differing |
|---|---|---|---|---|---|---|---|
| A1 | 1 | 1 | 1.0 |  | 0 | 0 |  |
| A2 | 1 | 0 | 0.0 | tt3967856 negative≠mixed | 0 | 0 |  |
| B1 | 1 | 1 | 1.0 |  | 0 | 0 |  |
| B2 | 1 | 0 | 0.0 | tt3967856 negative≠mixed | 0 | 0 |  |

## Spread

| Coder | elements | contested | unmarked | values | portrayal | analyst_reading | intervention_outcome |
|---|---|---|---|---|---|---|---|
| A1 | 17 | 0.176 | 0.059 | condemned 10, contested 3, endorsed 3, unmarked 1 | negative 1 | negative 1 | negative 1 |
| A2 | 16 | 0.25 | 0.062 | condemned 8, contested 4, endorsed 3, unmarked 1 | mixed 1 | mixed 1 | negative 1 |
| B1 | 17 | 0.176 | 0.059 | condemned 10, contested 3, endorsed 3, unmarked 1 | negative 1 | negative 1 | negative 1 |
| B2 | 16 | 0.25 | 0.062 | condemned 8, contested 4, endorsed 3, unmarked 1 | mixed 1 | mixed 1 | negative 1 |

## Per work

A row marked **≠** has disagreement among the coders who coded the work.

### tt3967856 Okja

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal **≠** | negative | mixed | negative | mixed |
| science_valence **≠** | negative | mixed | negative | mixed |
| what_makes_us | none | none | none | none |
| identity_stance | person_defines | person_defines | person_defines | person_defines |
| intervention_outcome | negative | negative | negative | negative |
| analyst_reading **≠** | negative | mixed | negative | mixed |
| count_check | negative | negative | negative | negative |
| ethics JW | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics LS | indifferent | indifferent | indifferent | indifferent |
| elements judged | 17 | 16 | 17 | 16 |
| format errors | 0 | 0 | 0 | 1 |

## Format errors

- B2 tt3967856: judgements[1] (action 7): carried value 'contested' but the entries carry 'condemned'
