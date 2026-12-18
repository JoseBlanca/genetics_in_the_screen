# Feedback (heroes-facts-B)

## (a) Rules that were unclear
1. **Consent for a pathogen's own damage.** S2E2: "a man has turned up with \"weakness, tremors, loss of abilities\"". The consent key is built for agents with a will; for a nonvolitional virus I used `unaware` (adults) and `no_one` (children). The sheet could say which.
2. **by_heredity for a pathogen.** S2E1: "A plague which targets only these unique individuals." The rule speaks of acts done "because of" what the patient inherits; for a nonvolitional agent "because" is a mechanism. I coded `yes`.
3. **Time travel and story-world order (G6).** S3E12/S3E13: Kaito's plan for baby Claire, Ishi's gift of the catalyst, Arthur's theft and Hiro's tearing of the formula happen in 1991 but are caused by present-day travellers. Ordering by date makes `caused_by` point forward; I ordered by the travellers' timeline.
4. **Abilities taken by a power (Arthur's absorption).** S3E7: "Arthur \"fixes\" Maya by taking her ability for himself". An inherited trait removed without a genetic method: neither `modify` (genome change not said) nor clearly non-genetic. I coded non-genetic `care`.
5. **"I created you" vs infants altered.** S3E3/S3E5: "I created you." / "We used the technology on a number of infants." Create or modify; I chose modify.

## (b) Values needed and missing
- `purpose` for a culling meant to remake the world (Adam: "those of us who are left will be granted a second chance"): I used `reform`; a value like `cull` or `remake_world` would fit better.
- `story_end` for an engineered strain destroyed (strain 138): no fate fits a thing or a microbe population; left `[]`.
- A participant for a character's future self (the future Peter, the future Mohinder): no rule; I made a separate id.

## (c) Places where the sheet did not decide, ranked
1. How many actions per unit in a 12–13-episode arc (S8 gives 15 per serial, 10 per episode): I coded 36 in each.
2. Whether non-genetic blood cures (Claire's "regenerative" blood reviving Maya, Bennet) are on the thread: I kept Maya's (one step from Sylar's genetic self-cure) and dropped Bennet's.
3. The catalyst: genetic material or not ("the light ... in the blood of a human host"); I coded its transfers as non-genetic `use`.
4. Mohinder as a saviour sibling, implied by his own words: coded as `create` with a doubt.
5. Story ends across units for a participant (Adam buried in one arc, killed in the next): two records.

## (e) Minutes
About 13 minutes of wall-clock time (11:27 to 11:40).
