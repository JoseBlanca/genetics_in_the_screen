# Feedback from coder A1 (judgements sheet A, round 2)

Works: Okja, Code of a Killer, Never Let Me Go, Annihilation, Forbidden World, Orbiter 9, The Lost
World, Lilo & Stitch, Creator, One Piece (two arcs), Looking for Eternity, The Terror Beneath.

## 1. Carry-over gives absurd values to protagonists in open or compromise tensions (§4, §5)

§4 carries `contested` to every bearer and cited item of a tension answered `open` or `compromise`.
Often one side is the work's heart even though the answer is not a clean `pole_x`:
- *Okja* MT-C1 (open): Mija, the protagonist the film backs throughout, is carried `contested`.
- *Lilo & Stitch* MT-B3 (compromise): Lilo, Nani, the adoption (7), Stitch's ohana speech (16), the
  idea IO and the relation `LI rearing_parent_of ST` are all carried `contested`, though pole 1 wins
  in substance (Stitch stays in the family) and AC-H1 is borne out on nurture.

I overrode them all (8 overrides in Lilo & Stitch alone). None of the §5 override cases fits
("bearer of both poles" is the nearest), so I used the general "clearly departs" rule. If this is
expected, add a §5 case: "a protagonist or the work's message on one pole of an open/compromise
tension, clearly endorsed elsewhere in the work → `endorsed`". Otherwise every such work produces a
row of overrides for the curator that are not real disagreements.

## 2. Entries that cite an item on the pole that opposes it (§3, §4)

- *Creator* MT-A1 cites PR (the cloning project) on pole 1 (letting the wife go, the endorsed pole),
  presumably because act 5 halts it. Carry gives `endorsed` to the cloning project, the reverse of
  the work. Overridden to `contested`.
- *Lilo & Stitch* MT-B3 cites PX (Jumba's illegal genetic experimentation) on the security pole,
  as what security guards against. Carry gives `contested` to a practice the Federation convicted.
  Overridden to `condemned`.

§3 should say whether `other.cited` lists what the pole is *for* or what it is *about*. If either is
allowed, carry-over needs a rule (or the conflicts sheet should cite only what a pole defends).

## 3. Redeemed violators: §4, §6.3 and §8 pull apart

- §4: a redeemed violator is not pre-filled. But in *Lilo & Stitch* Jumba is also a bearer of MT-B3,
  which still carries `contested`. Is that a clash (Q2), a plain carry, or should the MV's
  "not pre-filled" win? I treated it as a carry, overrode it to `condemned`, and added a change to
  `endorsed`.
- §8 says a redeemed violator "changes here", which usually means to `endorsed`. §6.3 says a
  practitioner is "never `endorsed`" (Hobbs & Shaw). For Jumba (*Lilo & Stitch*), Vegapunk (*One
  Piece*, Egghead) and Silvia (*Orbiter 9*) I recorded changes to `endorsed`. Please say whether a
  redeemed *practitioner* can end `endorsed`, or should end `contested`.
- D8 flags "an MV `redeemed` for a scientist with `repents_after: none`". For Vegapunk the redemption
  (giving Bonney command of the Pacifista) appears only through someone else's act (35). Can
  `repents_after` point to another participant's act that reveals the repentance?

## 4. The coder cannot tell who is a practitioner (§9, §10, format D9)

Directions are required "for practitioners", and `aims` for practitioners with several classes. But
whether an action is genetic is decided by D §2.4 in the script, and the coder never sees that
result. Uncertain cases this round:
- *Annihilation* act 6 (the expedition, a `discover` of genetic knowledge): are Lena, Ventress and
  Josie practitioners? Their purposes span classes (know, heal; love, curiosity).
- *Never Let Me Go* acts 2 and 4 (`by_heredity: yes`, technique upbringing/none): are Miss Emily
  and Madame practitioners?
- *One Piece* act 21 (Reiju and the brothers give Sanji the Raid Suit, technique engineering): this
  makes two victims of the practice "practitioners" with +1 directions and aims.
- *Terror Beneath* act 5 (Stein identifies the modification).
- *Orbiter 9* act 24 / *One Piece* act 24 (non-genetic experiments with technique not_applicable).

I gave numeric directions "just in case", which risks adding weight to tier 3. Suggest either (a) the
script lists the practitioners and central practitioners for the coder before pass 3, or (b) a
plain rule: "a participant gets a direction if it is agent or instigator of an action whose
`technique` is a genetic technique or whose `by_heredity` is yes". The same list would tell the
coder which practitioners need an `aims` row (D9 rates only central ones; §10 asks for all).

## 5. Directions that the rules leave open (§9)

- **Discovering a forensic method** (*Code of a Killer*): "a test used only to identify a person →
  0" is clear for the manhunt (4), but is the *discovery* of DNA fingerprinting (2) "knowledge gained
  by testing" (+1) or forensics (0)? With 0 everywhere the derived portrayal is neutral, against an
  obvious positive reading. I gave act 2 and KF +1, the uses 0.
- **Alien genetic change** (*Annihilation*): "genetic change with no human agent → 0" and "others
  ending a threat that comes from the being's making → −1" both seem to apply to Lena destroying the
  Shimmer (15). I chose 0. E2b also does not say whether an alien genetic agent's acts count as
  "genetic actions" for `intervention_outcome` (I said negative; `not_applicable` is arguable).
- **A maker recapturing its product to contain it** (*Lilo & Stitch* 5, 13, 15): "a maker controlling
  its product +1" against "ending a threat from its making −1". The purpose (contain) decided −1.
- **A maker selling its product** (*Okja* 16, Nancy releasing Okja for the gold pig): exploiting the
  product (+1) or a deal that only touches it (0)?
- **A product's family uses** (*One Piece* 13, Judge using his "failed" son in a marriage): the facts
  coder kept it as "maker exploiting its product"; I read the purpose (an alliance) as 0.
- **IVF** (*Looking for Eternity* act 1): the appendix lists creating and testing, but not plain
  assisted reproduction. I gave +1.

## 6. Instinctive acts of a made threat carried `condemned` (§4 against appendix B)

MV entries for a "made threat" list the creature's kills as violation acts (*Forbidden World* 3, 7,
9; *Lost World* 10, 15; *Terror Beneath* 4, 7), so they carry `condemned`. Appendix B says
instinctive attacks are "usually `unmarked`" and the Jurassic Park example judges act 6 `unmarked`.
I confirmed the carried values (direction 0, so no effect on the portrayal), but the two rules
disagree. *Forbidden World* act 9 also holds the creature's self-destruction, which the work
welcomes, in the same act as Dr Timbergen's death.

## 7. Minimum set and fates

- "Actions that end a participant's story" (§6.2): does this include things and collectives (the
  closing of Hailsham, a population of victims)? I included them.
- A violator who "prevails" (Nancy in *Okja*, Hugo in *Orbiter 9*, Technogen) has no "significant
  outcome", so no fate, but §7 treats `prevails` as evidence for an undeserved escape. Should
  prevailing violators get a fate row with the ending action of their last act?
- `fate_just` when the entry is answered `open` (Miss Lucy fired for honesty, *Never Let Me Go*), and
  for participants who are both violators and victims (Ludlow's hunters, *Lost World*, MV-dignity
  defeated and MV-welfare victims): I used `unmarked`. A line in §7 would help.

## 8. Changes (§8)

- When the change is the act itself (Ruth's confession, *Never Let Me Go* 9; Roland's refusal, *Lost
  World* 13), should `after` be the previous order and `because_of` that act, or `because_of`
  `development`? I used the previous order. One example in the format would settle it.
- Ruth's starting judgement rests on spite that is not a coded action; "or from its first acts"
  does not cover that.
- Bearers who cross poles at the end (the Grand Councilwoman and Pleakley in *Lilo & Stitch*): I
  kept the carried `contested` as the starting value and added a change. Please confirm that
  changes may be added to carried values.

## 9. Units (§11 E2)

*One Piece*: Vegapunk is a scientist in both arcs, but in Whole Cake Island he appears only in the
backstory acts (1, 2). Does he need a `scientists` row in each unit? I gave him one only in Egghead.
The `units` list is not in the facts file (the labels appear only on actions), so I built it from
the action labels with `kind: arc`.

## 10. Length and use

The core sheet (about 250 lines) plus the format and the appendix read once in about 15 minutes. The
decision key works. In use, the time goes on: (a) a direction and a one-line reason for every
action, abstract participant and practitioner, which is most of the writing; (b) checking carried
values by hand. I wrote a small script to check carry-over against §4, and it found no
discrepancies, but a coder without one would struggle with works like *One Piece* (7 entries, 58
judgements). Suggestion: let the script pre-fill the carried values (they are mechanical by §4) and
ask the coder only to confirm or override them. Coding them by hand adds nothing but copying errors.
