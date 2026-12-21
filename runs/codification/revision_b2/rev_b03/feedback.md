# rev_b03 feedback

**tt0374455 Stargate Atlantis** (about 4 minutes): rule 5, `origin: altered` change records for AC, AN, MK, EXR, EL, SH, OT, MI, TW, HW, WC, AT, KA, TD, TC; rule 6, four germs with their `create` (122 AV, 123 MV, 124 KV, 125 PH); rule 7, KA co-agent of 87, new participant HB co-agent of 111 with `works_under` MI; rule 8, `warning` on 52, 57, 59, 86, 92, 99, 105, and the continued treatment of Michael as its own action (126); rule 9, none.

## Not applied, needs a decision
- **Rule 7, action 118 (McKay).** "Sheppard has McKay disable the pods' release, which will suffocate any occupant." By the letter McKay is a co-agent: the ATA gene therapy makes him `altered` (15) and he carries out a killing on orders. Not recorded: he is not listed in the unit "Keller's gene therapy", the facts validator requires that, and `check_revision.py` reports any change to `units` or `narrative_role` of an existing participant as "which no rule allows". It is also doubtful in substance: his alteration has nothing to do with the act. The rule may need "where its making or alteration matters to the act".

## Hard to apply
- Rule 5, backstory subjects (AC, AN, WC). They were altered before the story as told, but the coding has them enter in the altering act itself (4, 5, 71) and already gives AN and WC other changes after it. Kept `natural` with a change record, to agree with those.
- Rule 5, beings changed back (SH, AT, KA, MK in 69, TD in 120). `altered` is left standing; the sheet does not say whether a full reversal ("I'm 100% John Sheppard again") returns the origin to `natural`.
- Rule 5, not altered: WQ (gas had no effect), TE (inherited Wraith DNA; her queen disguise is reversible surgery), CC (killed while being converted; conversion not stated as done).
- Rule 6, 124: who made the "slightly modified version of the original retrovirus" is not said outright. Keller coded, since Teyla thanks her for the reversion, though she credits "dr.Beckett's retrovirus".
- Rule 6, 122: `backstory: yes` inferred from Beckett having worked on the therapy "for months".
- Rule 6: the Hoffan agent is left out (a protein and drug in the dialogue, per the enrichment), also Keller's pathogen (its origin is only a working assumption) and the nanovirus (a machine, maker unknown).
- Rule 6: `caused_by` of the existing acts that use the new germs (15, 86, 97, 99) was not changed, so they do not yet point to 122-125.
- Rule 7, 77 (the Hoffan drug spread): the Beckett clone was forced to help refine the drug, but no source has him spread it. Not a co-agent.
- Rule 7, 111: the hybrids of "The Prodigal" had no participant; the Athosians (AT) had been cured by then, so HB was added.
- Rule 8, 126: Weir "decides to continue with a higher dose at the Alpha Site", and Michael escapes first. Coded `stopped`, as treatment already under way, not as a plan never carried out.
- Rule 8, 99: the warning ("the untested phage could kill him") comes from Beckett, who is also an agent; it is Sheppard who defies it.
- Rule 8, 109 left at `ban`: the only stated doubt about live trials is Todd's own ("computer simulations and live trials are very different").
- Rule 8, 110 left: when Michael took the boy's DNA is not stated. Action 3 left at `not_stated`: no act of the Asgard research after Jackson's objection is stated.
- Rule 8 marks the first acts that go on after an objection, not every later one (53 left).

## Would have coded differently, left as is
- EXR has `genetic_status: trait_variant` from the start, though action 16 gives them the gene.
