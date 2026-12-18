# Feedback: team-T1-b14-a1 (conflicts, batch b14)

## (a) Where the sheet was unclear, missing something, or forced an unsure choice

1. **Mockery and MV (§1 "mockery" row; §6.2 tension/violation; K5/K6).** *Picnic on the Grass*: Alexis's
   insemination programme is the side the work mocks, so it is not granted and K5 rules out MT-A1. K6 then
   asks for a violation, but the mockery row says "a mocked act is MV only when the work weighs a harm it
   does". Here the "harm" is to the natural order (love, procreation) that the film celebrates, and no named
   person is harmed. I coded MV-received_order with `victims: []`. The sheet does not say whether a
   received-order harm with no shown victim counts as "a harm the work weighs". A sentence on this would
   help, because satires of eugenics will keep raising it.
2. **"An untold fate does not make it mixed" against `outcomes: not_stated` (§7 MV; format).** *Picnic*:
   Alexis is `redeemed` and the cousins' fate is not told. The sheet says an untold fate does not make the
   outcome mixed, but the format lets `outcomes` mark a violator `not_stated`, which only makes sense under
   `mixed`. I coded `mixed` and noted `redeemed` as the alternative. The two rules should be reconciled.
3. **K5 granting on thin evidence (K5; §3 MT-D1 "only when the work grants both").** *The Very Idea*: the
   Goodhues' claim on the baby is shown only through their years of childlessness and the line "the Garvins
   refuse to give up their baby". I granted it and coded MT-D1, but whether this counts as "a scene of its
   own" is a judgement the sheet leaves open for thin dossiers.
4. **Genetic thread for innate traits (§3 genetic thread).** *The Escape*: "naturally sensitive" is innate
   nature with no heredity named. The only genetics is the work's eugenics prologue. I put the AC-H1 on the
   thread through the prologue, but the threshold does not say whether a work's framing prologue is enough
   to make an innate-trait story about heredity.
5. **Single exchanges and AC (§3 "all": "a single warning, a line ... carry nothing"; K2).** *Rabid*: "What
   did they turn you into?" / "I'm still Rose" is one exchange. I coded AC-G2 as secondary. The sheet does
   not say whether a two-line exchange is "argued" for K2.
6. **Self-experiment on an unaware stranger (M2; §6.2 using/harming; §7 answer).** *Rabid*: Rose infects a
   man to learn whether she is the carrier. The sheet does not settle whether a sympathetic protagonist's
   conscience-driven use of a stranger is MT-C1 or MV-dignity, nor whether `tragic` fits when pole 1 has no
   bearer. I chose MT-C1 and `tragic`.
7. **MV `claimed_good` for a villain's stated altruism (§7 MV claimed_good).** *Street Fighter*: Bison says
   "not for power ... but for good" and promises a "Pax Bisonica". The power→security rule requires "a real
   threat", but this is a claim of peace, not a threat. I chose `security`. A rule for a villain who claims
   a common good would help.

## (b) Where the fact coding lacked an act or participant

- **tt0003890 *The Escape*:** no participants for Larry, Jim Joyce or Dr. Von Eiden, and no acts for the
  corruption or the surgery (the fact coder chose this deliberately). The AC-H1 has empty bearers and cites
  only action 1 (the prologue), plus one dossier quote for the corruption.
- **tt0020549 *The Very Idea*:** no act for the Goodhues (or Alan) demanding the baby back. Their pole cites
  actions 2 and 6.
- **tt0052765 *Picnic*:** Gaspard is not coded (I agree; not needed). There is no act for Alexis's institute
  recruiting Nénette as a subject apart from action 3, the measurement by the staff. Action 3 is cited in
  evidence only, because its agent is IS, not a violator.
- **tt0076590 *Rabid*:** there is no act for Rose's "I'm still Rose". Her AC-G2 pole cites action 14 (her
  test, done from conscience).
- **tt0111301 *Street Fighter*:** there is no act for Guile urging Dhalsim and Charlie to leave the base. The
  MT-E3 `help` pole has bearer GU with `acts: []`. There is also no act for Guile's "You call this human?";
  the AC-G1 pole cites action 10.

## (c) Minutes per work

Approximate, reading included (the timestamps were taken while reading; the JSON for all works was written
in one script):
- tt0003890 The Escape: 5
- tt0020549 The Very Idea: 8
- tt0052765 Picnic on the Grass: 10
- tt0076590 Rabid: 10
- tt0111301 Street Fighter: 10
