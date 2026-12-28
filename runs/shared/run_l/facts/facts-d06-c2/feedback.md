# Feedback of facts-d06-c2 (tt3148266, 12 Monkeys)

## (a) Rules that were unclear
- **Story-world order in a time-travel story (G6, `order`, `caused_by`).** Calendar order puts effects before their causes, and `caused_by` takes only earlier orders. "Causal loops: the hero's attempt to stop the purchase causes it" (tt4188922). I placed acts from before the travellers' story at their calendar date and the rest in the order the travellers live them. A loop (Olivia's body, action 142, is the source of the virus of action 6) cannot be written in `caused_by`; it is only in a relation.
- **Undone events.** Cassie's death in 2017, the killings in the repeating day (2.8), the first release at the airport (4.9): the sheet does not say whether an act that is later undone counts, nor which `success` it has.
- **`practice_status` on acts by non-practitioners (§5.5).** The sheet gives `not_applicable` to an attack or an exclusion by someone who is no scientist or clinician; the validator refuses it on any act of a field (35, 91, 98, 104, 107, 135, 139, 144). I followed the validator.
- **Research whose aim is not health (Jones's trials, tt4135960, tt7013660).** The definition of `medical_research` does not cover it; I followed the settled fields.
- **A cure that changes a genome (tt4189062, "corrupted his genetic composition").** `modify` or `care`: I followed the order of the key.
- **An experiment that alters its subject by accident (action 53).** The rule on accidents makes it an outcome; the rule on experiments that change genes makes it a `modify`.
- **A natural germ spread on purpose (Haiti, tt4188922).** Genetic by the rule on natural germs used as weapons, though it makes a genetic act out of one line in a medical episode.

## (b) Values needed that the lists did not have
- `technique`: time travel or paradox (used `unexplained`).
- `act`: torture to make someone speak (used `damage`, purpose `know`).
- `purpose`: to end time (used `mastery`).

## (c) Where the sheet did not decide, ranked
1. Order and cause under time travel.
2. The field of Jones's serum and trials.
3. Events that are undone.
4. Whether a claim that heredity made someone what he is, told as destiny, is `by_heredity` (the Witness, tt5964102).
5. Whether a death blamed on a treatment only by a reviewer and by the character's own "scenario" is an outcome of the treatment (Eliza, tt6165756).
6. Hospital cases in episodes whose settled unit is another field's arc.

## (d) Units and files
- No unit was too thin to code. The shortest are Ep 4.1 and Ep 4.5 (four actions each).
- No dossier exists for tt6165730, tt6165750 or tt7178250, which the prompt lists for the fields of the storylines.
- Medical acts of 2.4 (Ramse in hospital) and 2.12 (Lyme disease, Cassie's coma) are not coded: the settled fields count them as medical, but no settled unit holds them.

## (e) Minutes
- tt3148266: about 11 minutes from the first writing of `central_conflict` to the final validation; the reading before it was not timed.

## Notes on the work
- Every quote was checked by script against the listed files. Three relations add a remark in brackets to the quote, to say who does not know (§6).
- Two small helper scripts in `scratch/` (`join.py`, `fix_and_check.py`) assemble the file and check the quotes. They were written without reading the project's `coding` skill, because the prompt allows no other file to be opened. `scratch/join.jq` was not used.
