# Feedback, facts-b31-c1

- **Adding treatments missing from the list.** "The files tell what came of it or what somebody thinks of it" is easy to meet for minor care. I added therapies and hospital care in Borderline, Forensic, Hunger Point, The Tick and The Lost Patient. In Lee Dae-ro the child's enteritis is "treated" and she is well later, but nobody says so; I left it out.
- **A fake remedy given by an enemy** (The Tick: the villain swaps the pills). "What whoever gives it presents as a treatment is one" seems to include it, but the giver is no carer, so `breach` and `harm_from` are awkward.
- **Harm by a former carer** (Forensic: the counsellor drives his ex-patient to suicide years later). "Occasion" of harm fits; whether `died` = `yes` then follows is not said.
- **Harm that is a patient's attachment to the therapist** (Borderline). The obsession may be the illness or an effect of the therapy. I coded harm from the remedy.
- **Worsening during care** (Hunger Point, The Lost Patient). When a character blames the carer but the damage could be the illness, the sheet does not say how much a character's accusation weighs. I coded `not_shown` in both.
- **`benefit` when the improvement is brief** (Hunger Point: one outing, then decline). `no` or `yes` with `lost_later` are both defensible.
- **`care` when the profession is "therapist, not stated"** (Borderline, Hunger Point). I used `psychological`.
- **`risk` when harm is `not_shown` but a danger is voiced** (The Lost Patient). I took the voiced danger as enough.
