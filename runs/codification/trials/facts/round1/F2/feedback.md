# Feedback, coder F2, facts round 1

All eight works coded; files parse, no `null`, every cited id and `order` exists, every `story_end.action` has its participant as agent or patient (checked with `scratch/check.py`). Each file holds only my own coding; I wrote the `central_conflict` before the rest, and the Python helpers live in `scratch/`.

## (a) Rules that were unclear

1. **Consent on non-medical acts.** §5.6 says consent applies to "genetic actions". Several genetic acts have no obvious consenting patient: `reject` by_heredity (Dobie Gillis), `reveal` and `conceal` (addressees), `rule`, `damage` by a creature (Forbidden World). I used `overridden` for the rejection, `deceived` for a `conceal` addressee, `not_applicable` for a `reveal` addressee and for courts' `rule`. A line is needed: does consent apply to `reveal`, `conceal`, `reject`, `argue`, `rule`, and to a killing?
2. **Declined help versus the agent.** §5.2 says a refused trial place or funding is `care` stopped by the decliner. In *The Good Fight* the doctor declines because of the FDA's rule (tt21209692, "I don't have authorization for patients under 12"). I coded the doctor as agent and the FDA as `instigator`, but the instigator definition is "ordered or paid for this act", which does not fit a rule. Which one is the agent: the rule-maker or the person applying it?
3. **`halt`.** It is in the A7 key but not in the §5.4 list of genetic actions, so its `technique` and `trait` are undefined. In *Creator* (pouring Lucy's cells into the sea) I used technique `none` and trait `none`.
4. **`argue` and technique/trait.** §5.4 does not list `argue` as genetic, yet S7 makes speech about heredity an action and §5.5 gives `stance`. I coded `technique: not_applicable`, `trait: none` throughout, and the idea carries the claim. That seems wasteful: the `trait` of an `argue` about "heredity of character" is the point of the action.
5. **Several society values.** I did not need the per-society form, but in *One Piece* (Germa / the World Government / MADS) it was tempting. The rule does not say what "contrasts societies" requires.
6. **What counts as the `instigator`.** "The person before the organisation": in *One Piece* the Pacifista were ordered by Saturn (a person) for the World Government (the organisation). I listed both. Is that allowed, or only one?
7. **Unit vs backstory (§2, "in units").** "Backstory shared by units is coded once, in the first unit it serves." For Egghead's own backstory (Pacifista, satellites, Saturn's experiments) I put it in the unit it serves; their relative `order` against the other arc's backstory is unknowable from the dossier, so `order` carries little meaning across units.
8. **`works_under`.** "Coded for everyone acting on another's orders in a coded action." In *One Piece* that would add a relation for every sibling, soldier and clone; I coded only the ones the dossier names (Reiju, the Germa soldiers, Vegapunk).
9. **`story_end` for the agent "gaining or losing by it".** Needed for the Okja ending (Mija gains Okja) and *Creator* (Harry marries Meli). I had to add the participant as an extra patient with a `bonds` outcome in one case. A line saying that the agent does not need to be listed as patient would help (it already says "or its agent gaining or losing by it" in §4.3, but §5.6 says the agent is a patient "when ... gaining or losing", so they agree; I only noticed late).
10. **Pronouns and sex.** The sheet says `sex`: `not_stated` when not said. For named characters with he/she in the dossier I coded the sex; for names alone (Dr. Bettencourt) `not_stated`. Fine, but not explicit.

## (b) Values needed and missing

- `kind` for a made lifeform of mixed human and synthetic DNA (Subject 20, *Forbidden World*): I used `animal`. A neutral "organism/creature" is missing.
- `affiliation`: pirates, a kingdom, activists (ALF), a school, a legal firm. I used `criminal`, `military`, `community`, `academia`, `independent`, but none is clean. A "kingdom" is a state (`civil_government`) and an army (`military`) at once.
- `mind` and other slots take `not_stated` by G3, but the lists do not show it, so I used it for Subject 20 and the clone of Lucy. Fine, but the format table could say so.
- `purpose`: nothing for "end a pregnancy/embryos" (the father's request to destroy embryos, tt0098107), for "compensate" (court order to pay, *The Good Fight*), or for "disprove a claim" (Dobie: I used `prove`).
- `act`: nothing for "arrange a spoken or written plea" (the clones asking Madame for a deferral: I used `argue` with topic a practice). Nothing for "marry" other than `accept`.
- `role` for the person whose organs/eggs are used as a source: I used `source` for donors; embryos used in cloning `source` too. OK.
- `technique` for "chemical counter-drug to a genetic surgery" (*One Piece*, Sora's drug): the sheet says drugs are not genetic. I coded `care`, technique `none`, via S1 (c). Probably a gap: a drug whose whole purpose is undoing a genetic modification.
- `fate`: nothing for "survives and keeps going" with a significant gain, e.g. Okja freed: `freedom` was the nearest.
- `relation`: `partner_of` has no "marriage" begin/end beyond `changes`; I used `changes` with `status: begins` after the action. The `after` for a relation that ended before the story (Lucy and Harry) has no valid order: I wrote `0`.

## (c) Places where the sheet did not decide, with my choice (ranked; the full list is in each file's `doubts`)

1. **Which acts of a story are on the genetic thread in a long series.** *One Piece*: 25 actions in two arcs with shared backstory; S8's target of 15 is exceeded. I kept ends, makers against products and origin reveals, and dropped Devil Fruits, Caesar's SMILE fruits, Yonji's explanation, Pudding and the wedding trap beyond one `confine`. The line between "genetic" and "a thriller that follows from one genetic act" is the hardest judgement call.
2. **Success of a cloning whose outcome the dossier cannot settle** (*Creator*: the English source says Harry pours the cells away; the French source says he succeeds then interrupts). I coded `create` with success `unresolved` and a product participant that may not exist.
3. **Court rulings and legal fights as acts** (*The Good Fight*, `rule`; suing is `argue` with a practice as topic; an appeal is a declined `care`). Many choices with little guidance.
4. **A child's consent in `confine`/`raise`** (Sanji, the Hailsham pupils): `no_one`, because the agent may not be proxy; it reads oddly for an upbringing arranged to help them (`raise` of clones by Miss Emily).
5. **Plans not carried out versus attempts**: Colby's decision to destroy Subject 20 (not coded), Sid Kuhlenbeck's bid to reassign Harry (coded as `halt`, failed), Nancy's slaughter of Okja (coded `damage`, stopped).
6. **Classification of non-person organisations** (kind `human` for the FDA, the NIH, Technogen, a school). The `kind` list has no value for an organisation; I used `human` with collectivity `organisation`, as the *Jurassic Park* example does.
7. **Idea participants and `built_to_test`** when the dossier's "framing" section is a fan-wiki synthesis (*One Piece*); I listed the idea as built to test but G4 forbids using critics' readings.
8. **Realism of *Never Let Me Go*** (`extrapolated`) and its time (`other_world`, alternative history). The time key says "relative to the production year"; an alternative past is not covered.

## (d) Rules never needed or redundant

- `anthology`, `thin`, `minor` coding bases: not used (all `complete`). The `transmit` rule S10 and `expression` for `transmit`: not used (no ordinary-descent story in my eight).
- `variant_origin` `new_mutation`, `recombination`, `swap`, `mutagenesis`, `contagion` techniques: not needed.
- The "serial part" rule in §2: not needed.
- `revealed_late`: no dossier calls any reveal a twist, so `no` everywhere; the rule is clear but almost never fires.
- `by_omission`: never `yes`.
- Portrayal traits: used only for `label`s in One Piece, Creator and Okja; the plot rarely shows them. The five-trait rule is long for what it gave.
- `facts_notes.md`, which I did not read as the prompt told me, was not missed.
- The §3 trace tags and §0 table duplicate what §5 says: G5 and G8 are restated in the format file.

## (e) Minutes and length

Timing is approximate (the clock was not read per work; the whole run took about 25 minutes of wall time): Dobie Gillis 2, Forbidden World 3, Creator 3, One Piece 10 (24 KB dossier, 25 actions, 33 participants), Looking for Eternity 3, The Good Fight 2, Never Let Me Go 3, Okja 3. I did not count the initial read of the sheet (about 3 minutes).

The sheet is long (34 KB plus format and appendix) but, once read, it was a usable reference; I did not re-read the whole text, I searched §5.2 and §5.4 often. What cost time was not looking things up but the number of mandatory slots per action (about 25) and per participant (about 30): a small work of 5 actions needs roughly 35 filled participant-slots per person. A "defaults" block that lets the coder omit the default-valued slots (and let the script fill them) would cut most of the typing; I used a helper with defaults for exactly that reason, so the risk is that defaults hide real choices (for example, `consent` or `defies` for non-genetic acts).
