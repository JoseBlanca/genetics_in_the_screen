# Feedback, facts-b06-c1 (tt0285331, *24*)

Numbers are the `order` of the actions in `tt0285331.facts.json`.

## (a) Rules that were unclear
1. **Care withheld with the wish that the patient die** (§5.1 A3, §5.2 "declining"). "Sherry holds her hands: 'This is your way out.'" (tt0502215). A killing is always `damage`; a help withheld is `care`, `stopped`. Coded as the second (59).
2. **A patient woken, cut or left for what others need.** Paula (tt0502187, tt0502190), Dubaku (tt1091258), President Palmer (tt0933919). Medical, but not for the patient's good. Coded `use` when something is done to the patient (31, 130, 145, 148) and `care` `stopped` when treatment is refused (29, 99, 191). The purpose kept from the declined act (`heal`) then hides the real aim.
3. **A clinician forced at gunpoint** (Spire, Besson, Levine). No rule. For Spire and Levine: a `use` of the clinician, `coerced`, then the clinician's `care` with the forcer as instigator (41-42, 44-45, 182-185). For Besson the force is an outcome on 99.
4. **A made germ used only as a threat** (tt0502221, tt0502211, tt1091243). §5.4 makes its "use" genetic; it does not say whether a threat is a use. Coded genetic (71, 81, 159).
5. **A chemical change to an engineered virus** (tt0502221: "It was combined with another chemical"). `create`, `modify` or neither. Coded `create` (66).
6. **Consent of someone who declines their own treatment**, and of those whom a germ infects. Coded `not_applicable`.
7. **Consent of a patient in a coma who had refused beforehand** (tt1091251). The key gives `proxy`; only `defies: refusal` keeps the refusal (179).
8. **A field in an action that is not among the unit's settled fields.** The validator rejects it, the sheet (§5.4) allows it ("whether or not that field drives the story"). Dr. Hill's medical examination (112) had to be coded psychiatric.
9. **practice_status when the agent is a human who is not named** (6, 7). The validator warns as if there were no human agent. Kept `established`; these are the two warnings left.
10. **Mentions in a work coded in units.** The work's settled fields include reproductive and psychological mentions, which belong to no unit. Left out of `fields`.

## (b) Values missing from the lists
- `purpose`: to silence someone (16, 111, 113, 149, 153). Used `evade`.
- `kind`: a prion. Used `microbe`.
- `story_end`, `fate`: a coma or an illness with no end told (President Palmer, 134). Used `loss`, for the office lost.
- `agency` or `defies`: acting under threat. Only the patient's consent can say `coerced`; the agent's motive became `self_preservation`.

No `proposals` entry was written for these: the closest value was usable in each case.

## (c) Where the sheet did not decide, ranked
1. Care bent, withheld or forced for the sake of information (a.1 to a.3). It is the core of most medical storylines of this series.
2. A germ as threat, and its chemical alteration (a.4, a.5).
3. The donor treatment: genetic because the donor is "genetically compatible", or an ordinary stem-cell transplant (162, 179). The settled fields decided it.
4. Refusal before a coma (a.7).
5. The wound that starts a medical case. Coded as a `damage`, field `none`, by S1 (c).

## (d) Thin units
- **Henry Taylor's operation**: 3 actions; the operation is seen only through the prognosis and a later line on his recovery.
- **Ep 4.24 Jack's feigned death**: 3 actions; how he was made to seem dead is not told.
- **Tony Almeida's neck wound**, **Janet York's operation**, **Ep 3.14 Nina Myers operated on**: 4 actions each, codable, but one act of care in each.

Over the target: the Cordilla virus (28 actions) and the prion variant (20).

Two storylines rest on guides alone for an episode, as its dialogue is missing: 5.12 (tt0502265) and 7.24 (tt1091251).

## (e) Minutes
tt0285331: about 15, reading included.

## Note on the helper files
`scratch/` holds a short notation that builds the JSON. The project asks for the `coding` skill to be read before writing code; it was not read, because the prompt allows no other file. The scripts are only for this coding. They also check that every quote is verbatim in the files listed (source labels removed); all are.
