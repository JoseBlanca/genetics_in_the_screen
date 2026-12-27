# Feedback, facts-b03-c1

## (a) Rules that were unclear
1. **Transformation by a serum** (tt0075859, "men whose skin turns to metal after being injected with Ngai's special formula"; tt0081572, "a serum that gives superhuman strength"). §4.1 `origin` lists "a transformation by a serum" as `altered`, and A2 lists "serum" under `modify`, which is always genetic. §5.4 says an unclear serum without biological words is a drug, not genetic. The settled fields have these as `medical_research`, so I coded `use` {drug}, origin `natural`.
2. **Made beings as co-agents** (tt0075859, "pits the three clones against one another"). §5.3 makes made beings who execute an order co-agents. Here they act under mind control and are also the patients. I coded the maker alone.
3. **A clinician whose guilt is only alleged** (tt0075763, "What Doc Roades knew ... not told"). The sheet does not say whether other characters' accusations are enough for `intended`. I accepted them.
4. **`decided_by` for ideas about a practice** (tt0079339, scientific medicine against folk healing). Its values explain what outweighs heredity; for `practice` ideas only `not_stated` was left.
5. **A care paid for but not shown** (tt0081254, "she gives him all her money for a cure in Pest"). Is the payer the agent or the instigator of an unnamed healer? I took the agent.
6. **Consent in delirium after an earlier request** (tt0079339, "Meg, delirious, begs her not to cut"). The key asks whether the patient could decide, not which of two contrary wishes counts. I coded `overridden`.
7. **End of a central participant unrelated to the field** (tt0081254, Psyche's carriage death). S1 (d) and S9 admit it; it adds an action foreign to the medical thread.
8. **`backstory`** when the childhood may be shown or only remembered (tt0079339, the orphanage; tt0081254, Gaston's abuse, told later).

## (b) Values needed and missing
- `technique_mind`: control of the mind by a device or conditioning (tt0075859; in `proposals`). Coded `other`.
- `technique_care`: folk remedies such as bleeding, smoke, needles and maggots (tt0079339) all fall in `other`.

## (c) Where the sheet did not decide, ranked
1. Strength or metal serum: drug or genetic change (tt0075859, tt0081572).
2. Alleged guilt of a clinician: `damage` or `care` with harm (tt0075763).
3. Consent when an earlier request and a later refusal conflict (tt0079339).
4. Made beings under control: co-agents or only patients (tt0075859).
5. A subject who finds his own antidote: `care`, `medical_research` or `medical`, when the settled fields leave out `medical` (tt0081572).

## (d) Units too thin to code
None: no work is in units.

## (e) Minutes per work
From clock times between validator runs, reading included, rounded.

| Work | Minutes |
|---|---|
| tt0075763 | 1 |
| tt0075859 | 2 |
| tt0079339 | 1.5 |
| tt0081254 | 1 |
| tt0081572 | 1 |
