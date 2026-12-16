# Judgements, round 2: comparison of the coders

Files read: A1 12; A2 12; B1 12; B2 12.
Alpha (raw percent agreement, number of items). Across sheets: every A x B pair per item, each item weighted once. `flagged` values left out. With n this small, read the percentages next to alpha.

| Measure | within A (A1 x A2) | within B (B1 x B2) | across (A x B) |
|---|---|---|---|
| element judgement (both judged) | 0.87 (91%, n=238) | 0.91 (94%, n=290) | 0.90 (93%, n=276) |
| direction, ordinal | 0.95 (94%, n=191) | 0.94 (95%, n=234) | 0.95 (96%, n=221) |
| direction, nominal | 0.90 (94%, n=191) | 0.92 (95%, n=234) | 0.93 (96%, n=221) |
| fate_earned | 0.96 (98%, n=41) | 0.82 (90%, n=52) | 0.85 (92%, n=56) |
| fate_just | 0.81 (88%, n=41) | 0.85 (90%, n=52) | 0.86 (91%, n=56) |
| overall_portrayal | 0.84 (92%, n=12) | 1.00 (100%, n=12) | 0.92 (96%, n=12) |
| science_valence | 0.84 (92%, n=12) | 1.00 (100%, n=12) | 0.92 (96%, n=12) |
| what_makes_us | 1.00 (100%, n=11) | 1.00 (100%, n=11) | 1.00 (100%, n=11) |
| identity_stance | 1.00 (100%, n=11) | 1.00 (100%, n=11) | 1.00 (100%, n=11) |
| intervention_outcome | 1.00 (100%, n=12) | 0.85 (92%, n=12) | 0.93 (96%, n=12) |
| analyst_reading | 1.00 (100%, n=12) | 0.83 (91%, n=11) | 0.92 (96%, n=11) |
| scientist_ethics (per scientist) | 1.00 (100%, n=38) | 1.00 (100%, n=37) | 1.00 (100%, n=40) |

Values left out as `flagged` or missing: what_makes_us: A1 1, A2 1, B1 1, B2 1; identity_stance: A1 1, A2 1, B1 1, B2 1; analyst_reading: B1 1, B2 1.

## Informativeness (elements judged)

| Pair | works | judged by first | by second | both | union | overlap (Jaccard) |
|---|---|---|---|---|---|---|
| A1-A2 | 12 | 267 | 253 | 238 | 282 | 0.844 |
| A1-B1 | 12 | 267 | 293 | 258 | 302 | 0.854 |
| A1-B2 | 12 | 267 | 300 | 264 | 303 | 0.871 |
| A2-B1 | 12 | 253 | 293 | 249 | 297 | 0.838 |
| A2-B2 | 12 | 253 | 300 | 250 | 303 | 0.825 |
| B1-B2 | 12 | 293 | 300 | 290 | 303 | 0.957 |

## Portrayal (derived) against analyst_reading

Whole entries; units of series counted apart.

| Coder | works | agree | share | differing | units | units agree | units differing |
|---|---|---|---|---|---|---|---|
| A1 | 12 | 12 | 1.0 |  | 2 | 2 |  |
| A2 | 12 | 11 | 0.917 | tt2798920 positive≠neutral | 2 | 1 | tt0388629 [Egghead] negative≠mixed |
| B1 | 11 | 11 | 1.0 |  | 2 | 1 | tt0388629 [Egghead] negative≠mixed |
| B2 | 11 | 10 | 0.909 | tt0275847 mixed≠negative | 2 | 2 |  |

## Spread

| Coder | elements | contested | unmarked | values | portrayal | analyst_reading | intervention_outcome |
|---|---|---|---|---|---|---|---|
| A1 | 267 | 0.191 | 0.082 | condemned 106, contested 51, endorsed 88, unmarked 22 | mixed 2, negative 8, neutral 1, positive 1 | mixed 2, negative 8, neutral 1, positive 1 | mixed 2, negative 8, neutral 1, positive 1 |
| A2 | 253 | 0.206 | 0.107 | condemned 104, contested 52, endorsed 70, unmarked 27 | mixed 2, negative 8, positive 2 | mixed 2, negative 8, neutral 1, positive 1 | mixed 2, negative 8, neutral 1, positive 1 |
| B1 | 293 | 0.174 | 0.143 | condemned 105, contested 51, endorsed 95, unmarked 42 | mixed 2, negative 8, neutral 1, positive 1 | mixed 2, negative 7, neutral 1, positive 1 | mixed 2, negative 8, neutral 1, positive 1 |
| B2 | 300 | 0.157 | 0.12 | condemned 114, contested 47, endorsed 103, unmarked 36 | mixed 2, negative 8, neutral 1, positive 1 | mixed 1, negative 8, neutral 1, positive 1 | mixed 3, negative 7, neutral 1, positive 1 |

## Per work

A row marked **≠** has disagreement among the coders who coded the work.

### tt3967856 Okja

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | negative | negative | negative | negative |
| science_valence | negative | negative | negative | negative |
| what_makes_us | none | none | none | none |
| identity_stance | person_defines | person_defines | person_defines | person_defines |
| intervention_outcome | negative | negative | negative | negative |
| analyst_reading | negative | negative | negative | negative |
| ethics JW | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics LS | indifferent | indifferent | indifferent | indifferent |
| elements judged | 29 | 28 | 33 | 33 |
| format errors | 0 | 0 | 0 | 0 |

### tt3847626 Code of a Killer

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | positive | positive | positive | positive |
| science_valence | positive | positive | positive | positive |
| what_makes_us | none | none | none | none |
| identity_stance | unmarked | unmarked | unmarked | unmarked |
| intervention_outcome | positive | positive | positive | positive |
| analyst_reading | positive | positive | positive | positive |
| ethics AJ | unmarked | unmarked | unmarked | unmarked |
| elements judged | 10 | 10 | 10 | 10 |
| format errors | 0 | 0 | 0 | 0 |

### tt1334260 Never Let Me Go

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | negative | negative | negative | negative |
| science_valence | negative | negative | negative | negative |
| what_makes_us | none | none | none | none |
| identity_stance | person_defines | person_defines | person_defines | person_defines |
| intervention_outcome | negative | negative | negative | negative |
| analyst_reading | negative | negative | negative | negative |
| ethics KH |  |  | not_applicable |  |
| ethics SO | indifferent | indifferent | indifferent | indifferent |
| elements judged | 23 | 24 | 29 | 30 |
| format errors | 0 | 0 | 0 | 0 |

### tt2798920 Annihilation

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal **≠** | neutral | positive | neutral | neutral |
| science_valence **≠** | neutral | positive | neutral | neutral |
| what_makes_us | none | none | none | none |
| identity_stance | contested | contested | contested | contested |
| intervention_outcome | negative | negative | negative | negative |
| analyst_reading | neutral | neutral | neutral | neutral |
| ethics AN | unmarked | unmarked | unmarked | unmarked |
| ethics CA | unmarked | unmarked | unmarked | unmarked |
| ethics JO | unmarked | unmarked | unmarked | unmarked |
| ethics LE | unmarked | unmarked | unmarked | unmarked |
| ethics SR | not_applicable | not_applicable | not_applicable |  |
| ethics VE | unmarked | unmarked | unmarked | unmarked |
| elements judged | 15 | 14 | 18 | 19 |
| format errors | 0 | 0 | 0 | 1 |

### tt0083959 Forbidden World

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | negative | negative | negative | negative |
| science_valence | negative | negative | negative | negative |
| what_makes_us | none | none | none | none |
| identity_stance | unmarked | unmarked | unmarked | unmarked |
| intervention_outcome | negative | negative | negative | negative |
| analyst_reading | negative | negative | negative | negative |
| ethics BG | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics CR | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics CT | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics GH | indifferent | indifferent | indifferent | indifferent |
| ethics JS | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics RT | indifferent | indifferent | indifferent | indifferent |
| ethics TB | not_applicable | not_applicable | not_applicable | not_applicable |
| elements judged | 12 | 13 | 15 | 15 |
| format errors | 0 | 0 | 0 | 0 |

### tt3469798 Orbiter 9

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | negative | negative | negative | negative |
| science_valence | negative | negative | negative | negative |
| what_makes_us | none | none | none | none |
| identity_stance | unmarked | unmarked | unmarked | unmarked |
| intervention_outcome | negative | negative | negative | negative |
| analyst_reading | negative | negative | negative | negative |
| ethics FA | indifferent | indifferent | indifferent | indifferent |
| ethics HU | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics OP | indifferent | indifferent | indifferent | indifferent |
| ethics SI | indifferent | indifferent | indifferent | indifferent |
| ethics XI | unmarked | unmarked | unmarked | unmarked |
| elements judged | 21 | 19 | 24 | 26 |
| format errors | 0 | 0 | 0 | 0 |

### tt0119567 The Lost World: Jurassic Park

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | negative | negative | negative | negative |
| science_valence | negative | negative | negative | negative |
| what_makes_us | none | none | none | none |
| identity_stance | unmarked | unmarked | unmarked | unmarked |
| intervention_outcome **≠** | negative | negative | negative | mixed |
| analyst_reading | negative | negative | negative | negative |
| ethics MA | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics RB | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics SH | not_applicable | not_applicable | not_applicable | not_applicable |
| elements judged | 27 | 24 | 28 | 28 |
| format errors | 0 | 0 | 0 | 0 |

### tt0275847 Lilo & Stitch

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | mixed | mixed | mixed | mixed |
| science_valence | mixed | mixed | mixed | mixed |
| what_makes_us | nurture | nurture | nurture | nurture |
| identity_stance | unmarked | unmarked | unmarked | unmarked |
| intervention_outcome | mixed | mixed | mixed | mixed |
| analyst_reading **≠** | mixed | mixed | mixed | negative |
| ethics JU | indifferent | indifferent | indifferent | indifferent |
| elements judged | 30 | 27 | 32 | 30 |
| format errors | 0 | 1 | 0 | 0 |

### tt0088960 Creator

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | negative | negative | negative | negative |
| science_valence | negative | negative | negative | negative |
| what_makes_us | none | none | none | none |
| identity_stance | unmarked | unmarked | unmarked | unmarked |
| intervention_outcome | neutral | neutral | neutral | neutral |
| analyst_reading | negative | negative | negative | negative |
| ethics HW | conflicted | conflicted | conflicted | conflicted |
| ethics SK | not_applicable | not_applicable | not_applicable | not_applicable |
| elements judged | 14 | 12 | 12 | 12 |
| format errors | 0 | 0 | 0 | 0 |

### tt0388629 One Piece

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | negative | negative | negative | negative |
| science_valence | negative | negative | negative | negative |
| what_makes_us | flagged | flagged | flagged | flagged |
| identity_stance | flagged | flagged | flagged | flagged |
| intervention_outcome | negative | negative | negative | negative |
| analyst_reading | negative | negative | — | — |
| ethics LL [Egghead] | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics MA [Egghead] | unmarked | unmarked | unmarked |  |
| ethics SAT [Egghead] | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics SV [Egghead] | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics VE [Egghead] | conflicted | conflicted | conflicted | conflicted |
| ethics YO [Egghead] | not_applicable | not_applicable | not_applicable | not_applicable |
| ethics JU [Whole Cake Island] | indifferent | indifferent | indifferent | indifferent |
| ethics MA [Whole Cake Island] |  | unmarked | unmarked | unmarked |
| ethics VE [Whole Cake Island] |  | unmarked | unmarked |  |
| portrayal [Whole Cake Island] | negative | negative | negative | negative |
| reading [Whole Cake Island] | negative | negative | negative | negative |
| portrayal [Egghead] **≠** | mixed | negative | negative | mixed |
| reading [Egghead] | mixed | mixed | mixed | mixed |
| elements judged | 58 | 54 | 60 | 64 |
| format errors | 0 | 1 | 0 | 0 |

### tt0098107 Looking for Eternity

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | mixed | mixed | mixed | mixed |
| science_valence | mixed | mixed | mixed | mixed |
| what_makes_us | none | none | none | none |
| identity_stance | unmarked | unmarked | unmarked | unmarked |
| intervention_outcome | mixed | mixed | mixed | mixed |
| analyst_reading | mixed | mixed | mixed | mixed |
| ethics AN | indifferent | indifferent | indifferent | indifferent |
| elements judged | 17 | 17 | 20 | 20 |
| format errors | 0 | 0 | 0 | 0 |

### tt1706680 The Terror Beneath

| | A1 | A2 | B1 | B2 |
|---|---|---|---|---|
| overall_portrayal | negative | negative | negative | negative |
| science_valence | negative | negative | negative | negative |
| what_makes_us | none | none | none | none |
| identity_stance | unmarked | unmarked | unmarked | unmarked |
| intervention_outcome | negative | negative | negative | negative |
| analyst_reading | negative | negative | negative | negative |
| ethics JF | indifferent | indifferent | indifferent | indifferent |
| ethics JS | unmarked | unmarked | unmarked | unmarked |
| elements judged | 11 | 11 | 12 | 13 |
| format errors | 0 | 0 | 0 | 0 |

## Format errors

- A2 tt0275847: minimum set: action 11 (a protagonist's or antagonist's harming act) not judged in unit not_applicable
- A2 tt0388629: minimum set: action 37 (a protagonist's or antagonist's harming act) not judged in unit Egghead
- B2 tt2798920: scientists: SR (the Southern Reach) has expertise scientist/clinician and is not listed
