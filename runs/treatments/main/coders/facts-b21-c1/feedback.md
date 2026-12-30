# Feedback, facts-b21-c1

- **Carers killed for giving care** (Men with Guns, T1 and T5). `pay_supply` covers what the treatment "costs them to give", but what "an enemy does" is excluded for those who look for it. I coded `taken`; the sheet could say it outright.
- **Threats** (Dying of the Light, T1; Men with Guns, T2). Is somebody threatened, but not hurt, a payer? I used "somebody forced to help give it" (`pay_supply`), with `pay_risk` = `deceived` for "forced".
- **Harm by a betrayed confidence** (Dying of the Light, T2). The doctor sends the records and the patient loses his post. I coded `harm` = `yes`, `carer`; "harm in life" could be read as life and health only. `risk` is then hard to fill.
- **A set of patients in one act** (Broken Vessels, T1). The act covers all the ambulance calls, "sometimes cheating, robbing or abandoning them", and some calls are also separate acts. It is unclear whether `breach` in the general act should count those.
- **Leave from hospital** (Sorrow and Joy, T3). The killing happens during a leave agreed with the doctor. I took it as the illness that the care fails to stop, not as harm.
- **Care by court sentence** (Sorrow and Joy, T1). `stance` for a cooperative patient under sentence, and `punishment` or `control` in `other_end`, were uncertain.
- **`lasts` in single episodes** (Predestination, Episode #1.2). I judged it at the end of the episode.
- **Assessment or therapy** (Dying of the Light, T4). A session needed for approval to return to work, with advice, was added with no order; the sheet does not say whether an assessment counts.
- **`given` when the work ends as the carer sets off** (Men with Guns, T4). I used `not_told`.
