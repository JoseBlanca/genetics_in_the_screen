# Feedback: judgements adjudication judg-p2-b23-chosen-adj

Work: tt6045840 (series, six arcs). About 45 minutes.

## Recurring disagreements and their causes

1. **Optional elements (11 of 30 records).** Each analyst judged a different handful of reveals, tests and natural transmissions outside the minimum set (Inheritance 2, 10, 57, 58, 62; Rebuilt Jennifer 83, 86; Pod children MK, TW; Harvesting GA). The "usually worth judging" list (§6) and "or does its judgement matter to the work's perspective" (J6) leave it open, so the two sets overlap only in part. None of these changes the portrayal; they only add noise to agreement.
   *Change:* in §6, say that outside the minimum set an analyst judges only genetic acts that create, modify, select or use a product, and the abstract participants that entries cite. Reveals, identifying tests and natural transmission are judged only when an entry cites them.

2. **`minimum_set` flag on participants (4 records).** Analyst 2 left `minimum_set: no` on protagonists and antagonists whose value it overrode or carried. The rule (§6) is clear, but it is not repeated where overrides are written.
   *Change:* add to §2 step (9) "every participant with narrative_role protagonist or antagonist in the unit carries `minimum_set: yes`, whatever its source". The validator could also set the flag mechanically.

3. **The protagonist scientist (Lynn) across arcs (3 records).** The analysts split on endorsed or contested in three arcs. §5's override "a bearer of both poles whom the work clearly endorses, cost shown" and §6's "a practitioner's act ... bringing the harm ... never endorsed" pull in opposite directions when a sympathetic scientist's work is exploited by villains or sabotaged by a colleague. Neither rule says whose harm it is when another agent deceives her (act 28) or misuses her work (78).
   *Change:* in §6, add a reading: "harm brought by another agent's deceit or misuse of the scientist's work counts against the deceiver; the scientist's act is condemned only when the work lays the harm at her door (an MV naming her as violator, or the story blaming her)". Also add that a victim listing in an entry (here Lynn in Jace's MV-welfare) is evidence against condemning that participant.

4. **Directions for tests, reveals and identity arguments (4 records).** Act 14 (a test that uncovers a programme), act 18 (an argument against suppressing a gene, phrased as identity), act 45 (a metagenic drug taken for focus) and act 50 (a killing that enforces a genetic detention). D2 ("a test used only to identify"), D3 (identity ideas 0) and D5 against D5b overlap.
   *Change:* in D2, say that "a test used only to identify" covers persons and kin only, and that a test which uncovers a programme goes to D5. In D3, say whether an `argue` against a concrete intervention, voiced as identity, takes 0 or -1. Put D5b before D5, or say that enforcing a genetic classification regime is D5 even when the act itself is not genetic.

5. **`expertise` format (all scientists).** The fact coding gives a list. The format (§2) asks for one string "as in the fact coding", so one analyst took the first value and the other joined them all.
   *Change:* make `expertise` a list in the format, copied from the facts.

6. **`weighs_people_first` for a maker acting out of love with no trade-off (Gambi).** §10 does not say whether a benevolent motive without a choice is `yes` or `not_shown`.
   *Change:* state that `yes` needs a shown choice where people's good is put before another aim.

## Minutes per work

- tt6045840 Black Lightning: about 45 minutes. Six arcs, 30 adjudication records.
