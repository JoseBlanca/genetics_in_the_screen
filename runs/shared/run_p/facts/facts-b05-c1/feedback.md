# Feedback of facts-b05-c1

## (a) Rules that were unclear
- **Adventure plots around one kept animal (S1 c, f).** tt0097053: "On the family's last night the men take Ted's whistle and capture Duma". The theft and the rescue are one step from the raising, but the caging of the children, the race and the arrest are further off. I coded the theft, the rescue, the attack on Abdallah and his arrest, and left out the caging of the children.
- **Stopping a harm to a place without knowledge of nature (`halt` in §5.2, against §2.1).** tt0100067: "Chris says he will not build the condos, calling it 'just bad business'". The table of hard cases gives `halt`; the field definition asks for knowledge applied. I coded `halt`, field `none`.
- **Growth by a hormone.** tt0097371: §4.1 keeps a being "grown faster" out of `altered`, which I applied to Bobby and the rats; whether growth to a giant is an `injury` for `cost_to_animal` is not said.
- **A genetic mention inside a non-genetic act.** tt0097371: "seeks a 'D.N.A. match' while making the antidote". The field is settled as a mention, but the word DNA would by §5.4 make an unclear remedy `biologic`. I put `genetic` on the analysis only.
- **`halt` with no one ending anything.** tt0101628 ("the station explodes") and tt0105298 ("A cub knocks over a paraffin lamp and the fire destroys 60% of the original negative"): A7 asks for the `halt`, but the agent is none, or an animal by accident.
- **`practice_status` of acts by aliens.** tt0101628: the order under the preservation law is given by an alien, so the value is `not_applicable`, although the enrichment describes the law as established.
- **`agency` of an animal's accident.** tt0105298, the lamp: `instinctive` or `nonvolitional` is not decided.

## (b) Values needed and missing
- `practice_kind`: a value for releasing one raised animal; `one_animal` and `species_introduction` both fit by their definitions (tt0097053, tt0105298).
- `affiliation`: a non-profit research station or conservation body (tt0100067).
- `act`: funding or keeping alive a project (tt0105298, Christine's own money).
- `fate`: lost, outcome unknown (tt0105298, Little Boy).
- No formal `proposals` entries were written: the closest value was usable each time.

## (c) Where the sheet did not decide, ranked
1. How much of a chase or theft plot around a studied or raised animal is on the thread.
2. `defends_nature` when the animals defended are two hand-raised wild orphans but the talk is of wilderness and survival (tt0105298: `no`).
3. A break-in meant to wreck a laboratory whose shown effect is an escape: `free` or `halt` (tt0097371: `free`).
4. An official who states an existing law as cover for a private deal: `rule` or `argue`, field or none (tt0105298: `rule`, `nature_practice`).
5. `based_on_real_events` when people play themselves and no source says which events are real (tt0105298: `dramatised_real`).
6. `practice_status` when the dossier only says that something is unusual or difficult (tt0097053).

## (d) Units too thin to code
None: no work is in units.

## (e) Minutes per work
By the clock, reading included. The files of each work after the first were read in the same step that closed the one before, so the limits between works are approximate.
- tt0097053: 2
- tt0097371: 2
- tt0100067: 1
- tt0101628: 2
- tt0105298: 2
