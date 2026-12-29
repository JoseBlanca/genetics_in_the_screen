# Feedback, judgements-b01-c2

## (a) The sheet
- §9, practitioners of `veterinary`: "lay people are not practitioners" does not settle an owner trained in animal husbandry who examines her own flock (tt0029602, Sandra and her classmates: recorded), a kennel owner who orders a dog put down (tt0055793, Haggin: recorded) or a warden who reports a suspected disease (tt0043682, Payton: not recorded).
- §9 and appendix C2, two ways of working the land: "arguing for one way against another" gives `1`, "stopping the work" gives `-1`. Ranchers who keep sheep off the range do both (tt0029602, acts 2, 4, 7, idea IS). I used `1`. A warden who leaves game control to found a park is a similar case (tt0043682, act 3).
- §9: posing once as a dentist to hide a killing (tt0054033, Seymour). "Someone who takes part once for another job" is said only of the study of nature; I applied it to `medical` too.
- §10, `weighs_people_first`: no value fits someone who hesitates over people and then puts the cause first (tt0043682 Payton; tt0053177 Aristarkhov). For `nature_practice` it is also unclear whether animals count, as they do in `veterinary`.
- §2 J4: it asks for a starting value over the violating acts, "usually `condemned`". For comic or sympathetic violators (tt0054033 Seymour, tt0055793 Haggin) `contested` from the start is nearly as good, and coders may split here.
- §4: carrying a value to relations gives odd results: "Zarudny member_of the villagers" `contested` (tt0053177), a marriage `contested` (tt0043682).
- §4: an act a pole cites may be only loosely an act for it. I overrode the painted-flock diagnosis (tt0029602, act 9) and the farewell summons (tt0053177, act 2).
- §6: with two acts of a thin field it is not said how to pick the "main act" (tt0043682, `veterinary`: acts 15 and 20; I listed 15 only).

## (b) The scientist descriptions
- Three to six sentences fit. Payton (tt0043682) and Seymour (tt0054033) needed all six, and long ones.
- Too thin: the vet and Gwyl Davies (tt0043682); the three classmates and the ranchers (tt0029602); the builders and the state (tt0053177). These say what the sources hold and what they lack.
- Speakers are unlabelled in the dialogue, so some lines of Aristarkhov and Grekov (tt0053177) are attributed with a caution.

## (c) Facts and conflicts
- tt0029602: Thorpe and Briggs have no `story_end`, though the dossier says Thorpe and his men are brought to justice; no fate could be given.
- tt0043682: one participant holds both the government that orders the shooting and the committee that grants the park; hence an override.
- tt0053177: Golik is an antagonist only through conduct that no action codes; his judgement rests on the dossier.
- tt0054033: acts 13 and 16 feed the plant but have no field, so their direction is `0`.
- tt0055793: MV outcome `defeated` leaves out Haggin's change of heart, which J4 then has to supply.

## (d) Minutes per work
The five works were read together and written in one pass, so no separate time was measured for each. By the clock, reading and coding took roughly 5 minutes in all, about 1 minute per work.
