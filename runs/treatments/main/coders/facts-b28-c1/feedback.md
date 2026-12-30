# Feedback, facts-b28-c1

- **Treatments missing from `treatment_acts` (tt1052344).** The list held only acts 6 and 17, though drugs and electroshock are acts 8, 9, 16 and 18. I added those with a result or an opinion told. The rule leaves out act 8 (medicines with no result told), although a listed act with no result would stay in.
- **Benefit that is really a new symptom (tt1052344, T2).** Tom looks better, but it is mania. I coded `no`; `yes` + `lost_later` is defensible.
- **Benefit when the patient just goes on to other treatments (tt1052344, T3, T4) or dies of the illness (tt0488886, T2).** Is that a "sign" of `no`? I took it as a sign only when the illness is said to have advanced.
- **Harm that passes or belongs to the remedy.** Temporary memory loss (tt1052344) and the pain of chemotherapy (tt0488886) sit between "notable harm" and "distress on the way". I coded both `yes`.
- **`lasts` when the patient is saved and later dies of the same illness (tt1233519, T1).** I used `lost_later`.
- **One course or two (tt1233519, T1).** Nursing and first aid by the same carer: joined, though the remedy could be said to change.
- **A cure that is known but not made (tt0432021).** Alice's blood is central to the plot, but it is only planned, so it is not coded, and what the clones lose for it is lost with it.
- **Breach outside the treatment (tt26756685).** The doctor clones his patient and hides what the cure ran on. I coded `yes`, but the files do not tie the cloning to the care.
- **`stance` when the patient simply undergoes it.** The line between `agreed` and `not_stated` is thin (tt0488886, T2; tt1052344).
