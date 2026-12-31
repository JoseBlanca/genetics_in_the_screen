# Feedback, warnings-b17-c2

Work: tt0131613 Teenage Mutant Ninja Turtles (30 units, 63 entries, 2 units without an entry: Ep 4.42 and Ep 5.2).

## Where the sheet was unclear or forced a choice

- **B10 used as a weapon** (Origin, Ep 3.31, 3.40, 5.5, 8.8). The villains force a "cure" on the Turtles to be rid of them, not to make them normal. The sheet defines B10 by the act (a cure forced on a made nature) and does not speak of the motive. I coded B10; no other code fits.
- **A5 or A9** (Ep 5.5, 6.13, Dregg in the last arc). "No longer themselves" is a matter of mind in the rule of §3, but the code A5 also says "something no longer human", which is a matter of body. Someone with a monster's body and their own mind falls between the two. I used A9 when their powers harm others (Muckman, Dregg) and A5 otherwise; Cobrato (6.13) is the doubtful one.
- **A5 beside A6** (The unstable mutations). The same unstable bodies give both a loss of self and a failing condition. I kept both.
- **A5 beside B5** (Ep 4.40). Being experimented on and becoming a fish woman are one act. "One harm, one entry" and "each different kind of harm is its own entry" pull in opposite directions here. I kept both.
- **A1 or B3 for a creature not made as a weapon but used as one** (Ep 3.24, 5.6, 5.10, 5.11). The rule speaks only of creatures made as weapons. I coded A1 when the making had another aim or was an accident, and B3 when it was meant for the attack.
- **A7 "or escape their control"** (Ep 5.19). Two mutants refuse orders and leave, without attacking their makers. I coded A7, but it is a weak case.
- **Harm to animals** has no code: B4 and B5 speak of people.
- **`sufferers` for B3**: "those attacked" are mostly the Turtles, so the value is `made_beings`, though the danger the work shows is to the city.
- **`framing` for "mutagen", "mutant", "mutate"**: I took them as `genetic` (the sheet lists mutation), even in episodes that name no genes. Only Ep 2.12, 6.11 and 6.13 are `not_genetic`.

## Dangers under `other`

- Ep 4.44 "What's Michelangelo Good For?": "Genetics will deform animals and make them suffer for human ambition." The zoo's animals are joined into hybrids, and the vet pities them.

## Evidence

Some quotation marks hold the episode dossier's own words, not a line of dialogue (for example "both turn into large rats", Ep 4.35). They keep the source label the dossier gives, or the main one where it gives two. All quoted text was checked word for word against the files.

The fact coding was read through a condensed listing made by `scratch/prep.py` (order, agents, act, technique, patients, outcomes, purpose, success, causes and the start of the evidence), not field by field.

## Time

About 5 minutes for the one work, reading included.
