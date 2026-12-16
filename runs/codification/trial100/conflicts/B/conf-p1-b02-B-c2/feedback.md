# Feedback: conf-p1-b02-B-c2

## (a) Where the sheet was unclear or forced an uncertain choice

1. **Made threats whose makers are not on screen (§3 MV row, K6, §6.2 NV/MV/MT).** The MV threshold asks for "a named, shown violator", but K6 and §6.2 make "its makers" the violators of a made threat. In *The Accidental Spy* (an unnamed American biochemist, "interested buyers") and *Superman: Doomsday* ("its creators"), the makers are only mentioned in dialogue. I coded MV-welfare with them as violators anyway. The sheet should say whether a made threat that is unmade on screen still needs a shown maker, or whether the threat's shown harm is enough.
2. **MV `outcome` when the threat is stopped but the makers' fate is unknown (§7 MV).** `outcome` has no `not_stated` value. *Accidental Spy*: the weapon is secured, the makers' fate is untold, and I coded `defeated`. *Doomsday*: I coded `mixed`, with one violator `not_stated`. It would help to have a rule, or a `not_stated` outcome.
3. **MV victims for a threat to the public at large (format: MV victims required).** Zen's bid for the bioweapon (*Accidental Spy*, MV-security) has no participant for the threatened public, so I left `victims: []`. Either the format allows `[]` for MV-security, or fact coders should add a public participant.
4. **MT-E3 with mercy only shown, not argued (M1, §5).** In *Neon City*, Stark's revenge ends when Reno calms him and they leave. "Revenge alone: no" does not say whether a sparing that the resolution chooses counts as mercy at stake. I coded MT-E3, `implicit`, and recorded the doubt.
5. **A1/B3 versus B1 for GM-food debates (§6.3 A1/B3 row, M7).** In *Degrassi*, Ellie sets the cafeteria's eaters against "the third world" (circles: B1), while Emma's case is "we don't know if it's safe" (waiting: B3). The §6.3 row decided it for B3, but the M7 circles question points to B1. The sheet does not say which governs.
6. **AC-G1 from one accusatory line (K2, §3 AC-G1).** In *Molly*, Buck says "You made her into a person" and Susan answers "She was always a person". It is unclear whether a rhetorical accusation counts as the work "asking whether the being is a person". I coded it as secondary.
7. **AC-G2 versus AC-H1 for a programmed clone (K2, §6.4).** Luthor's line in *Doomsday* ("morality even. But not your mind. Only knows what I've programmed him to know") is both a claim about sameness and a claim about what made the clone. The sheet's K2 example "a clone raised elsewhere" points to H1. I coded G2 only, because Lois's "a fake" is the claim that is argued.
8. **Fold or split (§6.1 "two goods in one act", K7).** In *Neon City*, taking the son away harms freedom and the bond (belonging), and his death harms welfare. I split welfare off because it has acts and scenes of its own, and folded belonging into freedom. This was a judgement call that the sheet leaves open.

## (b) Acts or participants missing from the fact coding

- *Neon City*: Reno, who calms Stark in the standoff, is not a participant, so the MT-E3 mercy pole has no bearer (left `[]`, mode `implicit`).
- *Neon City*: the Authority's harm to the parents' bond is in act 4's patients; no separate act was needed.
- *Accidental Spy*: there is no participant for the threatened public (see a3), and Zen's acquisition of the weapon has no act of its own. I cited act 9 (use of Yong, purpose acquire/weapon) as the violating act.
- *Superman: Doomsday*: Luthor's killing of Mercy Graves to cover up LexCorp's role in the release is not coded. I mentioned it only in a doubt as support for condemning LexCorp, and cited the release (act 2) instead.
- *Superman: Doomsday*: Lois's "A clone. A fake." has no `argue` act. I cited her discovery (act 14) and quoted the line in the dossier field.

## (c) Minutes per work

- tt0104981 Neon City: 12
- tt0143746 Molly: 10
- tt0271946 The Accidental Spy: 9
- tt0557346 Degrassi "Fight for Your Right": 8
- tt0934706 Superman: Doomsday: 11
