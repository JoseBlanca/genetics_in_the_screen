# Feedback, facts-b31-c1 (tt3148266, 12 Monkeys)

## (a) Rules that were unclear
- **Story-world order with time travel (G6, `order`, `backstory`).** Cole, sent from 2043, makes Goines buy the remains in 1987 [tt4188922: "Cole's question tells him that this body holds a virus, and he buys it"]. I put 1961 and 1987 by the calendar and everything else in the order the travellers live it, with `backstory: no` for acts by travellers.
- **Causal loops (`caused_by` cites earlier orders only).** The remains are Olivia's body [tt8400858: "it is the corpse from which the virus was taken"], so the making of the virus follows from her death at the end of the series. This cannot be written in `caused_by`; it is in a doubt.
- **Acts undone by a reset (2.8, 3.1, 3.9).** Jones is killed in a repeating day, Cassie jumps and is brought back, Eliza is saved and dies again. I coded one act, without the undone outcome.
- **An act of a field that the unit's settled fields leave out.** Jones treats Cole (1.10) and Cassie (2.7) in "Jones's serum and test subjects", which has no `medical`. By §2.1 I gave them `medical_research`, which distorts them.
- **`modify` against `care` for a cure that restores the genome (1.12).** A2 comes first, but the example of a gene therapy declined is a `care`.
- **`halt` when a project dies as a by-product (2.9).** The bomb is meant for Peters; the vaccine "dies with him". A7 asks for a halt of its own, so one act is coded twice.

## (b) Values missing
- `relation`: the same person at two ages (the boy and the grown Cole). Used `shares_genome_with`; proposed `same_person_as`.
- `purpose`: to end time or the world. Used `mastery`; proposed `end_time`.
- `fate` and `story_end`: an ending in one timeline that another undoes (Cassie dies in 2017 and lives at the end).

## (c) Where the sheet did not decide, most important first
1. The order of actions and `backstory` in a time-travel story.
2. Whether trials whose aim is travel, not health, are `medical_research` (the settled fields decided it).
3. Whether being kept or raised for a claimed inherited gift is `by_heredity` (Athan, 3.1).
4. Whether the CIA or Wexler is the agent of the release in Chechnya.
5. Whether the clot that kills Eliza is a harm of the antibiotic: only a reviewer says so outright.

## (d) Units and episodes
- No unit was too thin to code. The shortest is "After" (4.5), with three actions.
- Thin evidence: "What made the Witness" rests on 3.1 and 3.7. tt7178250, tt6165730 and tt6165750 are listed with the settled fields but have no episode dossier.
- Medical episodes outside the settled units, not coded: Ramse in hospital (2.4, tt4866402); the coma and Lyme disease (2.12, tt5248880).
- "The virus" and "Olivia and the Messengers" have more than 15 actions each; both run over four seasons.

## (e) Minutes
- tt3148266: about 11 minutes.
