# Feedback, fact-p1-b05-c2 (Clone High, tt0305011)

## (a) Unclear rules
- Clone High (series, units): the sheet says each "stand-alone genetic episode" is a unit, but the enrichment lists a recurring theme (clonefather) carried across episodes. I made it an `arc` unit with one idea (ID1). Sheet §2 does not say whether a recurring theme is a unit.
- `argue` and `by_heredity` (§5.4 vs §5.5): `by_heredity` includes "the agent's own heredity" (Abe: "I have the DNA of Abraham Lincoln"), but an `argue` is never genetic. I coded `no` on every argue.
- A `conceal` of a plan about the product (Scudworth hides Cloney Island, action 10): not genetic by §5.4 (trait none), yet central. Kept through S1(c); unclear if allowed when the concealed fact is not genetic.
- Agents of a contested act: the sheet says `contested` + candidates; the validator accepted `["contested","SC","STA"]`, but the format file does not show how to write it.
- Backstory order across units ("backstory coded once in the first unit it serves", "order in story-world order"): I put all backstory actions first (1-6), even from different units.
- `unresolved` for the `success` of a long-running project (the clone army) vs `achieved`.

## (b) Values missing
- A drug-dream or vision participant (the original Lincoln, the Olsen twins in a hallucination) has no `kind` or `origin` that fits; I left them out.
- `mutagenesis` vs `spontaneous` for "mutated DNA" with no stated cause.
- `confine` of a creature taken from its owner (a kidnapped mascot): no value for kidnapping/theft; used `confine` with the owner as `affected` (wealth).

## (c) Where the sheet did not decide (ranked)
1. Who made the clones: the Board, Scudworth, or both (three sources disagree); action 1.
2. How many jokes and speeches count as `argue` for the clonefather idea (actions 8, 11, 12, 18, 19, 20). Several are throwaways; I coded each where the dossier gives the line and the character.
3. Whether the freeze (action 24) is `damage` or `confine`, and who the agent is (Scudworth, Stamos, contested).
4. `borne_out` of ID1: mixed (Abe fails, Joan's voices are radio, Gandhi succeeds by imitation, the fates are jokes).
5. Whether the human-sheep teacher and the engineered peanut belong to the Cloney Island unit (they are one-liners in ep 1, not part of the experiment).
6. `realism` (impossible vs extrapolated) and `regime` (clandestine vs exceptional).

## (d) Units too thin to code
- Episodes tt0542913 (ep 5, PXJT conspiracy), tt0542911 (ep 7, brain-wave transmitters never implanted), tt0542912 (ep 8, only the clonefather lines, coded in Clonefather), tt0542909 (ep 10), tt0542914 (ep 11): premise only; no genetic act.

## (e) Minutes
- tt0305011: about 40 minutes (reading the series and 13 episode dossiers took about half).
