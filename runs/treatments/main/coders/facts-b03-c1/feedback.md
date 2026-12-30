# Feedback, facts-b03-c1

- **More than six treatments (tt0100879).** Every order must be in a treatment or in `left_out`, but `left_out` is defined as acts that are no part of any treatment. I put the orders of the treatments beyond six there too; the sheet could say so.
- **Complications that pass (tt0100879 T3).** A near-fatal shock after an operation, then recovery: "distress on the way that is over by the end" or notable harm? I coded harm. The same doubt holds for a near suicide during therapy (tt0118041 T1), which I coded as no harm. A rule for grave but passing danger would help.
- **Hinted deaths (tt10887736 T2).** A suicide after sessions, with no link told: `died` = `not_told` together with `harm` = `not_shown` looks odd, though the sheet seems to allow it.
- **Harm from a false remedy (tt10887736 T1).** The drug was iced tea and the visions may be supernatural: `carer` or `both` is hard to tell.
- **Treatment entered under threat (tt0118041 T1).** He enters to avoid a charge and later asks to come back. The sheet does not say whether legal pressure makes it `against_will`.
- **Recipients changed by their condition (tt0719102).** Monsters who "don't particularly want to be cured": `against_will` or `cannot_decide`?
- **"Receives, or needs" (tt1265647 T1).** The packet leaves open whether the remedy is given, so most slots end as `not_told`.
- **`implied_donor` for blood.** An ordinary gift of blood is no payment, but a transfusion still needs a donor the files do not mention; I used the note in tt0100879 T5 and tt1265647 T1.
- **`risk` when a danger is mentioned but avoided (tt6676480 T1):** `not_told` or `not_applicable`?
