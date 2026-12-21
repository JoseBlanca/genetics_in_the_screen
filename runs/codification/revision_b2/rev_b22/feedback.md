# rev_b22: feedback

Check: `rev_b22: 5 works, 0 errors; records by rule {5: 6, 7: 1, 8: 1, 9: 4}`

Minutes: the five works were read and edited together, about 2 minutes by the clock in all; not timed per work.

## Changes per work
- tt0214137 Wounded: rule 9, action 6 `identity` → `kinship`. Action 5 already had `defies: warning`.
- tt0770828 Man of Steel: rule 5, KE gets a change to `altered` after 6; rule 9, action 10 `identity` → `identity, kinship`.
- tt31425731 Playdate: rule 9, action 6 `identity` → `identity, kinship`; action 8 `identity` → `kinship`.
- tt4600952 Guardians: rule 5, GU `engineered` → `altered`, KU gets a change to `altered` after 3 (the script missed KU); rule 7, CL co-agent of action 6.
- tt7086706 Deep Blue Sea 2: rule 5, SH and BE `natural` → `altered`, DU gets a change to `altered` after 3; rule 8, action 16 added (placed after 6).

## Hard to apply
- **Guardians, rule 7, action 6.** No source says in so many words that the clones fight in the invasion: "Kuratov takes control of military vehicles, invades Moscow". I added them because the settled coding has them deployed as a weapon (action 5, from "You are ready, my clone army, my children"), and action 6 is caused by it. If explicit wording is required, undo this one.
- **Deep Blue Sea 2, rule 8, action 16.** Leslie: "That's absolutely inhumane"; Durant: "not inhumane at all". The research clearly goes on, but the only later step the sources state is the saliva sampling of Bella, "behaving strangely", which is closer to a check-up than to the enhancement. The sources do not give the exact place of the objection relative to it; I followed the order of the coding (5, then 6). Josh takes the sample; he is not coded as co-agent (he only executes).
- **Backstory alterations, rule 5.** "Altered before its first appearance" is unclear when the altering act is itself coded as backstory. Beings whose first coded action is the altering (GU, SH, BE) → `origin: altered`. Durant and Kuratov act before they are altered and their other traits already change after action 3 → a `changes` record.
- **Man of Steel, KE.** The codex bonded into his cells is stored DNA with no stated effect on him; it still changes his body and genome, so `altered` after 6.

## Looked at and left
- Wounded: the hospital doctor's "the risk is so small" is the opposite of a warning.
- Man of Steel, rule 8: Jor-El's "who will decide which bloodlines survive, Zod?" is against the bloodline plan, not the later xenoforming (action 16).
- Playdate, rule 7: CJ is ordered to kill Jeff but refuses, so no harm on orders is carried out; the clones' "feral" swarming has no ordered act. Henchmen and pursuers are not stated to be made beings.
- Playdate, rule 9, action 9: "that's not your son ... A clone": clone status is `identity`, and Jeff already knew he was not the father.
- Guardians, rule 5: VI, the "biological victims" of Kuratov's experiments, stay `natural`: harmed, not stated to be altered.
- Guardians, rule 7: GU are already the agents of action 10, and nobody is said to order it.
- Deep Blue Sea 2, rule 5: the pups inherit the change by birth and stay `natural`. Rule 7: the sharks act on instinct, not orders.

## Would have coded differently, not changed
- Deep Blue Sea 2: the doubt "DU mental_state" refers to a trait the sheet no longer has.
