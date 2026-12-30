# Feedback, facts-b43-c2

- **A cover presented as a treatment (Camp Dread).** The listed act is only the counselling, but the whole camp is presented as rehabilitation and is the means of paid killings. I coded the whole camp (`died` = `yes`, `death_meant` = `not_asked`); with the sessions alone almost every slot changes. The sheet could say which to take.
- **An intake talk and then a refusal (Episode #1.1).** `given` = `yes` or `refused`? With `refused`, `stance` must be `against_will`, which sits badly with somebody who came for help and left over the fee.
- **Forced treatment and `risk` (Lunacy, What Remains).** `deceived` covers "or forced", so it repeats `stance` = `against_will`. It is also unclear whether `not_applicable` wins when the danger is only claimed by one character.
- **Distress or harm (What Remains).** A patient says that he is being tortured with shocks, with no later damage told. I coded `not_shown`, but `yes` is defensible.
- **Harm through false confessions (What Remains).** The film leaves open whether he killed, so the harm rests on the conviction after the betrayed confidence.
- **Seizing an asylum to run a therapy (Lunacy).** I coded the locked-up staff as `pay_crime` = `taken`; it may be only a struggle for power.
- **Several endings (The Ape Woman).** `benefit` depends on the version; I followed the one in `acts.json`. The sheet does not say.
- **Reproduction.** It is unclear whether fertility treatment (What Remains), an abortion advised for heredity or shaping an unborn child (The Ape Woman) are treatments. I added only the first.
- **Adding treatments.** "What somebody thinks of it" lets in bare mentions, such as Adrienne's committal (Camp Dread).
- **`lasts`** for a good result told once and not taken up again (Avsnitt 7, the earlier couple talks) is a guess between `yes` and `not_told`.
