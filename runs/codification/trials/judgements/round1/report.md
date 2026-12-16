# Judgements loop, round 1: report

2026-12-15. 13 works (4 anchors, the 9 works of conflicts round 1), four coders: A1, A2, B1 (Opus)
and B2 (Sonnet). Inputs: shared fact codings and the adjudicated conflicts (`../conflicts/`).
Comparison: `comparison.md` (script `../compare_judgements.py`; derivations `../derive_A.py`,
`../derive_B.py`). All 52 files pass their format's checks.

## 1. Measures

| Measure | within A | within B (Sonnet) | across | target |
|---|---|---|---|---|
| element judgement | 0.96 | 0.88 | 0.90 | ≥ 0.67 |
| direction (ordinal) | 0.94 | 0.99 | 0.92 | |
| fate_earned / fate_just | 0.90 / 0.90 | 0.73 / 0.76 | 0.85 / 0.86 | |
| overall_portrayal | 1.00 | 1.00 | 1.00 | ≥ 0.8 |
| what_makes_us, identity_stance | 1.00 | 1.00 | 1.00 | |
| intervention_outcome | 0.58 | 0.72 | 0.76 | |
| scientist_ethics | 0.95 | 0.76 | 0.61 | |

The plan's targets are met. Part of the agreement is by design: the coders share the facts and the
settled conflicts, and most judgements are carried over from them. The weak values are the two
judged without that support: `intervention_outcome` and `scientist_ethics` (the B coders mark
`weighs_people_first` far more often, which turns `unmarked` into `scrupulous`).

Informativeness: 197–247 elements judged per coder over 13 works (B2 the fewest); about 10%
`contested`, 12–19% `unmarked`.

## 2. Validity

- Derived portrayal against the coder's own `analyst_reading`: equal on every whole entry except two
  of B2's ("Home", *Eureka*). In *Stargate SG-1*'s units they part 2–5 times per coder.
- Against the site (6 of the 13 works have a site value): 5 agree. *Annihilation*: derived and read
  `neutral` by all four coders; the site says `negative`.
- Heredity-only works (*The X-Files* "Home", *La Bête Humaine*, *The Marching Band*) derive `neutral`:
  natural breeding, ideas about heredity and identification tests all point 0. The coders' own
  readings agree, and the site has "Home" as `neutral`.

## 3. Points raised by both teams

- Directions by purpose or by effect: Kline releasing his own bioweapon to end germ warfare
  (*Hawaii Five-O*: all coders +1); funding refused out of racism or cost that keeps a gene therapy
  from a child (*The Good Fight*).
- The override list read as closed: Mija (*Okja*), carried `contested` from a secondary open entry,
  overridden to `endorsed` by three coders though no listed case covers it.
- "The action that ends a participant's story" is not visible in the facts; coders guessed it.
- `weighs_people_first` has no value for a scientist who does no science (no `not_shown`).
- Participants carry no unit in a series; `intervention_outcome` is one value per work even in units.
- Natural or alien genetic change (*Annihilation*): no rule for its direction or for
  `intervention_outcome`.

## 4. Script findings (formats)

Neither format's example includes `intervention_outcome`; A's example breaks its own `aims` rule;
`scientist_ethics` counts WK dilemmas in A but not in B or `3_judgements.md` §15.3; where AC-H1
entries differ with none central, A flags and B gives `open` (§15.1 supports B); nature against
nurture is flagged (the scope groups are not available to the script).

## 5. Cost

About 210,000–270,000 tokens per coder for 13 works (Sonnet the cheapest: 211,000 tokens, eight
minutes, against eleven to thirteen for Opus).
