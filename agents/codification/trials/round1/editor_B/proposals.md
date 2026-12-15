# Sheet B, round 1: rule changes for the curator (editor B)

Each proposal is a change of rule. None is applied in the sheet; the round 2 sheet says what the
sources say. Works are the round 1 works where the problem arose (B1, B2 = the coders).

## P1. When a barely voiced side makes a tension rather than a violation

- **Problem.** K5 ("a dispute the work lets stand = yes", 6 §11 Disputed framing) lets one line for
  the user's or violator's side make a tension, while 6 §11 Presence says "a single warning … an
  objection only implied by a reply carries nothing" and 6 §1.4 asks that "someone the work does
  not condemn argues or acts for each good, or the work shows the loss of each as a loss".
- **Works.** Never Let Me Go (recipients' gain has no scene; both coded MT-C1 only because the sheet
  named the film), Okja (the ALF's plan), Hawaii Five-O (the Army's "necessary deterrent power",
  one scene).
- **Options.** (a) As now: a dispute let stand is enough. (b) The granted side needs a bearer the
  work does not condemn who argues or acts for it in a scene of its own (not one line), or its loss
  shown as a loss. (c) (b), and when it fails, MV with the side as `claimed_good`.
- **Recommendation.** (c). It makes the presence threshold and the grant test say the same thing.
- **Source changed.** 6 §11 "Disputed framing" (last sentence) and 6 §9 step 3.

## P2. A person acting as the instrument of heredity or disease

- **Problem.** K3 asks for "a force without a will"; a person who kills in a hereditary fit is a
  named agent. 6 §12's NV pointers already list "agents with agency `nonvolitional`, `instinctive`
  or `none` harming the victims", but 6 §3.2 does not say it.
- **Works.** La Bête Humaine (both coded NV, both logged the doubt).
- **Options.** (a) NV when the agent acts without will (agency nonvolitional or instinctive) and the
  work does not condemn the person; MV-welfare when it does. (b) Always MV-welfare by the person.
  (c) Both.
- **Recommendation.** (a).
- **Source changed.** 6 §3.2 (one sentence) and 6 §10 Violations (a test "a person in a fit").

## P3. NV with no harming act in the facts

- **Problem.** Fact codings often have no action for a disease. The round 2 sheet writes `acts: []`
  then, and counter-acts in `evidence` (a reading of the sentinel rule).
- **Works.** The Marching Band (`[]`), The Good Fight and La Bête Humaine (`transmit`).
- **Options.** (a) As in the round 2 sheet. (b) `acts` holds the counter-acts (cures, struggles)
  when the force has none. (c) The fact sheet must code an onset action for every NV.
- **Recommendation.** (a) now; (c) for the facts sheet's next revision.
- **Source changed.** 6 §12 NV fields (add "the harming acts, or none").

## P4. Mixed outcomes of a violation

- **Problem.** `outcome` takes one value; violators may meet different fates, and "redeemed" is not
  defined for a bare confession.
- **Works.** X-Files "Home" (two brothers die, one escapes: B1 `defeated`, B2 `prevails` for the
  burial), The Good Fight (found liable, appeal stalls), Eureka (a confession, nothing more),
  Hawaii Five-O (caught, then dies containing the leak).
- **Options.** (a) The fate of the chief violator (the one the work dwells on). (b) The fate of the
  violation: does the wrong stop or go on (practice at end)? (c) Add `mixed`. (d) (a), with
  `redeemed` only when repentance is shown in acts (amends, self-sacrifice), not a confession alone.
- **Recommendation.** (b) with (d)'s definition of `redeemed`, and precedence redeemed > defeated >
  prevails when the violators differ. (b) matches 6 §4 MT-E3's impunity rule, which reads the
  outcome of the wrong.
- **Source changed.** 6 §12 MV `outcome`.

## P5. Thin units in a series

- **Problem.** One-sentence units: when to code them, and how to judge centrality.
- **Works.** Stargate SG-1 (Covenant, Harcesis, Prototype, Insiders left out by both; all coded
  units `central` by default).
- **Options.** (a) No rule beyond the thresholds. (b) Code a unit's conflict only when the dossier
  states the harm (or the argument) and something of the work's judgement of it. (c) Centrality:
  the conflict a unit's text is about is central to that unit; others secondary. (d) Thin units
  always `secondary`, with a doubt.
- **Recommendation.** (b) and (c). (c) is what both coders did and agreed on; (d) would make most
  series entries secondary and lose information when units are pooled.
- **Source changed.** `1_foundations.md` Units; 6 §11 Central or secondary (one line for units).

## P6. Missing vocabulary: `whose` for those in an institution's care; `authority` for a school or a firm

- **Problem.** No `whose` for pupils or wards (B1 used `kin`, B2 `group`); no `authority` for a
  school (B2 used `employer`, B1 `parent`) or a private company ruling over people.
- **Works.** Never Let Me Go; Okja (a company over its pigs: `maker` worked).
- **Options.** (a) Keep the lists; the round 2 glosses send pupils to `group`. (b) Add `whose:
  in_care` and `authority: institution`.
- **Recommendation.** (a) for `whose` (fewer values, and the gloss settles it); (b) for
  `authority: institution` (school, care home, company), since no listed value fits and coders
  scatter.
- **Source changed.** 6 §12 Fields, "Every entry", the authority list.

## P7. A work that mocks a view rather than condemning it

- **Problem.** K6 asks whether the work "condemns it or dwells on the harm as a wrong"; a comedy
  that laughs at a character's prejudice does neither, and grants it nothing.
- **Works.** Dobie Gillis "It Takes Two" (Poppy rejects Dobie for his father's genes; both coders
  kept only the AC-H1).
- **Options.** (a) Ridicule counts as condemnation: MV if a harm is shown. (b) Ridicule denies the
  side any grant (so no tension), but an MV still needs a harm the work weighs; otherwise no entry
  beyond the account. (c) A tension, since nothing is condemned.
- **Recommendation.** (b): it is what both coders did, keeps MV for harms the work weighs, and
  reads mockery as part of the creators' view (genre and register cue).
- **Source changed.** 6 §11 MV threshold (one sentence); `1_foundations.md` creators' view cues.

## P8. `remainder` against `answer`

- **Problem.** `answer` is "the side the work endorses, not who wins"; `remainder` is "yes when the
  work makes the winning side bear the loss of the other good". When the endorsed side loses in the
  story, the two readings differ.
- **Works.** Never Let Me Go MT-C1 (dignity endorsed, harvesting goes on); I'm Not Jesus Mommy
  (B1 `yes`, B2 `no`).
- **Options.** (a) "Winning" = the pole the answer names (the endorsed side bears the loss of the
  other good: Williams's remainder). (b) "Winning" = the side that prevails in the plot.
- **Recommendation.** (a): `remainder` is defined only for a pole answer and exists to tell "pole
  with a cost" from `compromise`, both statements about the endorsed side.
- **Source changed.** 6 §12 MT fields, `remainder`.

## P9. MV-belonging when the one who severs the bond owes nothing

- **Problem.** 6 §3.1 defines MV-belonging as "what kin, a partner, a group or a maker owes"; a
  stranger who takes a beloved being away severs a bond but owes nothing.
- **Works.** Okja (B1 coded MV-belonging, B2 found no code: a presence disagreement).
- **Options.** (a) MV-belonging covers anyone who severs a bond the work honours (the kind is the
  good violated, 6 §3). (b) Such harm is MV-welfare (peace of mind). (c) As now: no entry.
- **Recommendation.** (a), adding "severing a bond" to the forms.
- **Source changed.** 6 §3.1 table, MV-belonging row.

## P10. Victims of a violation whose good has no holder

- **Problem.** `victims` is required on every MV; a broken taboo (received order) or a defilement
  (cleanliness) may harm no one.
- **Works.** X-Files "Home" (both put the deformed baby).
- **Options.** (a) `victims: []` allowed for MV-received_order and MV-cleanliness. (b) Victims are
  those the work shows harmed by the act, if any.
- **Recommendation.** (b), with `[]` when none is shown.
- **Source changed.** 6 §12 MV fields.

## P11. Populations as victims

- **Problem.** The presence threshold asks for "someone the story names and shows"; arcs' main
  threats often fall on a population (a town, Earth, "the public").
- **Works.** Okja ("the public"), Hawaii Five-O (Oahu), Stargate SG-1 (Ori plague, Nightwalkers),
  I'm Not Jesus Mommy ("the earth's people", left out by both).
- **Options.** (a) A population counts when the fact coding has it as a participant and the plot
  shows it at risk, with a named, shown violator. (b) A named, shown member must be harmed.
- **Recommendation.** (a).
- **Source changed.** 6 §11 Presence.

## P12. A made threat never released

- **Problem.** 6 §11 "a threat never carried out carries nothing" against 6 §3.2 / K6 "a made
  threat counts: its makers violate".
- **Works.** Hawaii Five-O (the Army made the strain, never used it; Kline tried to release it).
- **Options.** (a) Making is "starting to act": the makers violate once the threat exists. (b) The
  makers violate only when the threat is released or set loose, by anyone. (c) (b), and a making
  the work weighs as a wrong in itself is MV-received_order or MT-A1 by the A1 threshold.
- **Recommendation.** (c).
- **Source changed.** 6 §3.2 "A made threat", 6 §11 Presence.

## P13. What makes an account "tested"

- **Problem.** K2 / 6 §9 "argued or tested". When no character states the claim, is a plot that
  bears it out (twins raised apart; a hereditary fit) a test? Both coders coded AC-H1 in La Bête
  Humaine and The Marching Band, at different centralities.
- **Options.** (a) Tested = the plot sets up a situation that puts the claim to the proof (a
  prediction, a swap, siblings raised apart, a claim to be cured) and shows its outcome, stated or
  not. (b) Only when a character states the claim.
- **Recommendation.** (a); 6 §12's AC-H1 pointers already list swaps and twins raised apart.
- **Source changed.** 6 §9 step 1; 6 §6 AC-H1 (one sentence).

## P14. AC-G1 for an animal the work treats as someone

- **Problem.** AC-G1's pole is `person`; 6 §2.1 grants dignity to "a being the work treats as
  someone". Is "meat or family" the person-or-thing question?
- **Works.** Okja (both coded AC-G1 `person` borne out, both logged the doubt).
- **Options.** (a) `person` = someone, any being the work treats as someone. (b) AC-G1 only for
  beings argued to be persons in the human sense; an animal's standing goes to dignity (MV, MT-C1).
- **Recommendation.** (a), keeping the value name.
- **Source changed.** 6 §6 AC-G1 (one sentence).

## P15. Close decision 13 (AC-G2 pole order)

- **Problem.** The pole order of AC-G2 is still open in 6 §6; coders read "OPEN" as a licence to
  doubt `borne_out`. The round 2 sheet says "use this order as written".
- **Works.** I'm Not Jesus Mommy.
- **Recommendation.** Decide it (the reviewers recommend the flipped order now in 6 §6).

## P16. Deterrence and state weapons in the MT sub-key

- **Problem.** "Our nation's security against everyone's lives" fits neither circles nor a count
  cleanly; M7 gives MT-B1 mechanically.
- **Works.** Hawaii Five-O (both MT-B1, low confidence).
- **Options.** (a) MT-B1 (my people against outsiders) when those at risk are outsiders; MT-B3 when
  the count decides; MT-D1 when the critic's own good is a side. (b) A near-miss pair in the sheet
  once the curator chooses.
- **Recommendation.** (a) and (b).
- **Source changed.** 6 §10 "MT-B1, MT-B2 or MT-B3?" (one example).

## Readings applied in the round 2 sheet, for confirmation

Wordings that settle an ambiguity from an existing source passage (changes.md marks them
"Reading"). If the curator disagrees with one, it becomes a proposal.

1. Centrality judged within the unit (from F Units: each unit its own `central_conflict`); the fact
   coding's `central_conflict` as a help to name the main plot; centrality is plot position, not
   the dossier's explicitness.
2. Mode read from the bearers; a bearer argues or acts for the pole in a described scene; one who
   only suffers the loss is not a bearer (6 §11 "carried", "only harmed").
3. `whose` said from the agent who chooses or acts, with one-phrase glosses (`kin` a family as a
   whole; `partner` a spouse alone; `group` a group or kind as such) (6 §4 "relational").
4. `authority` only when an authority's rule is part of the conflict; `maker` covers an owner;
   `legitimacy` defined from 6 §2.1's three violations and two tensions.
5. NV `acts: []` when the facts give the force no act; counter-acts in `evidence`.
6. `framing_disputed: no` for accounts (6 §11's dispute is over tension or violation).
7. A scene or line of dialogue reported inside a critic's sentence is a plot fact (F Evidence).
8. AC-G2: `body` borne out = the copy is the original (or the changed one still herself); `mind`
   borne out = the copy is another (or the changed one no longer herself).
