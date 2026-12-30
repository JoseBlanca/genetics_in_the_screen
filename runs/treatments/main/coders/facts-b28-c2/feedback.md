# Feedback, facts-b28-c2

- **Treatments missing from `treatment_acts`.** Ça se soigne? lists only two of six care acts, and I added four. In Resident Evil: Extinction I added the serum given to the infected: its maker says it reverses the virus's effects, but wants a workforce. The sheet could say whether a remedy with a mainly practical aim is a treatment.
- **Passing harm.** "Distress on the way that is over by the end" is not harm, but the sheet does not say what to do with passing damage, such as the memory loss after electroshock (Ça se soigne?), or with pain from chemotherapy that lasts until death (Kung Fu Master Is My Grandma!). I coded both `yes`.
- **Side effects only named** (Ça se soigne?, the new drugs): nothing says whether they are notable. I coded `yes`, with doubt.
- **One illness turned into another.** Lavoisière's prescription lifts the depression and brings mania (Ça se soigne?). I coded a benefit, lost later, and harm.
- **`lasts` when the patient dies later of the illness.** In Caregiver, I coded the rescue as `lost_later` and the nursing as `yes`. A rule for death from the illness would help. In Denizden Gelen the ending is not told, so `not_told`.
- **Breach by hiding where a cure comes from** (Revice Forward): I took it as keeping something that matters from the patient.
- **`pay_test` against `pay_supply`** for clones both bred for blood and put through tests (Resident Evil: Extinction): I coded both.
- **`pay_crime` for a crime after the treatment was given**, to go on with it (Resident Evil: Extinction): not covered. I coded `taken`.
