# Feedback, facts-d03-c2

## (a) Rules that were unclear
- **Fighting an animal with what was learned of it** (§2.1 `nature_study`, "studying or testing animals or plants in order to control them or fight them"). tt11116912: "Nora proposes church bells, from the old tales"; "build a trap with UV lamps". tt0733492: "play them through Larry's car sound system; the swarm falls silent and follows". The sheet covers the study made in order to fight, not the use of its result as a weapon. Coded `nature_study` for the bells, the lamps and the lure; `none` for burning the insects with gasoline.
- **`cost_to_animal` when the act is a weapon.** The slot asks what the study costs the animal; in Troll's bells and lamps the harm is the purpose. Coded `injury_or_death`.
- **Agency of a studied animal that has a will** (S1 (f): "agency `instinctive`"). tt11116912: the Troll King has a family, seeks his home, and is "lured with a spared child". Coded `instinctive`.
- **Killing animals to contain a natural epidemic** (tt0310851: "had the bats poisoned by coating captured ones with toxin"). The containment is `medical`, but the act on the bats is `damage`; `technique_care` has no value for it (coded `other`).
- **An official who rules against a study and then changes his mind** (tt0707078: "Paul first rules for the road"). The rule on reversed refusals is about consent. Coded `rule`, `stopped`.
- **An official or helper as agent of a `nature_study` act** must have a profession of the study of nature, although he studies nothing (tt0707078 Paul; tt11116912 Andreas, Kris; tt0733492 Larry). Coded `other`.
- **`practice_status` of an amateur** (tt0887596 Gerry): "an inquiry by someone who is no scientist" is `not_applicable`, yet amateurs do the study of nature. Coded `established`.

## (b) Values needed that the lists did not have
- `technique`: an accidental blending of the genomes of several species (Mixmaster, tt0733492). `mutagenesis` used.
- `technique_care`: control of an animal carrier of disease (tt0310851). `other` used.
- `claim`: harm done to nature brings its answer (tt11116912, "Nature will push back."). `natural_order` used, though it is defined for heredity, life and death.

No `proposals` entries were written for these: the closest values were used, and the choices are explained in the works' doubts or here.

## (c) Most important places where the sheet did not decide, ranked
1. Whether using a finding about an animal as a weapon against it is `nature_study` (tt11116912, actions 19 and 21; tt0733492, actions 10 and 11).
2. Whether the death of the troll belongs to the trap or to the sun, once Nora has given up the trap (tt11116912, action 23).
3. Whether a series of ordinary murders is on the thread when its motive comes from the disease (tt0310851, action 10).
4. How far to follow the comedy around a study, such as the quarrel over the credit (tt0707078, actions 6 and 7).
5. Whether reading wounds is `nature_study` when a detective's companion does it (tt0310851, action 16). The sheet says yes; the enrichment calls it detective work.

## (d) Units of series too thin to code
None: no work was coded in units. The thinnest evidence was for tt0887596 (six actions; the end of the episode in the dialogue file is an estimate) and tt0733492 (no dialogue).

## (e) Minutes per work
By the clock, from reading the dossier to the validator, rounded up:

| Work | Minutes |
|---|---|
| tt0310851 | 2 |
| tt0707078 | 1 |
| tt0733492 | 2 |
| tt0887596 | 1 |
| tt11116912 | 2 |
