# Feedback, agent A1 (stage 1b)

Works: tt0008273 *Married in Name Only* (1917), tt0059914 *The Wild, Wild Planet* (1965),
tt0394905 *Star Trek* "Miri" (1966), tt0071508 *Flesh for Frankenstein* (1973), tt0562850
*Doctor Who* "Genesis of the Daleks" (1975).

## 1. Per work

- **Married in Name Only.** The whole genetic thread is a belief that turns out to be false: Robert is
  thought to carry hereditary insanity until he learns he was adopted. `genetic_status` records what
  is true in the story world, so it has to be `none` throughout, and the belief that drives the plot
  has no slot. The eugenic act is a couple's abstention from sex. I coded it as `prevent` with
  technique `selection`, the closest value. Hereditary insanity fits both `claim` health and `claim`
  mind, and that choice alone decides whether the work is `hereditarian` or `unmarked`.
- **The Wild, Wild Planet.** On the dossier's evidence, no genetic act is carried out. The eugenic
  race is the villain's aim, the body graft is a plan that the rescue foils, and the dossier says
  the film never connects the abductions to the aim. Only the abduction of Gomez "to use in
  experiments" has a eugenic purpose, and as a `use` it is not genetic under §2.4. Everything else
  enters the thread only by stretching S1 (c). `thin`.
- **Miri.** The dossier is unsure whether the life extension is genetic ("genetic or biological").
  The plague is the experiment's unintended product. `damage` vs `modify` for a plague that causes
  "violent madness" was a toss-up. The children's sabotage, kidnapping and beating are central to
  the story but sit on the thread only through S1 (e). 15 actions, over the target of 10.
  The vaccine is a `create` under the decision key, which makes it a "genetic action", although
  §4 gives non-genetic therapy direction 0.
- **Flesh for Frankenstein.** The dossier says outright: "No Genetic Intervention". The only
  heredity is the aim of founding an obedient "Serbian race" from a chosen pair, judged by nose
  shape and libido. Assembling the bodies from corpses is a `create` with no technique, so I
  proposed `assembly`. The sex rule ("imposed sex is `use`") and the killing rule ("a killing is
  always `damage`") collide on Otto's killing of the female creature. Several sex acts need a
  purpose that does not exist (proposed: `gratification`).
- **Genesis of the Daleks.** The story's moral centre is the Doctor's hesitation over the wires,
  and the codebook erases it: "a refusal later reversed is not coded". Who the agent is of acts
  the Daleks do on orders also mattered. The subordinate rule would make them disappear as agents
  even though they are the central product. That changes whether product-against-maker acts are
  visible. A Dalek sets off the charge "inadvertently", so the agent of the destruction is unclear.

## 2. Unclear or contradictory rules

1. **§2.3, step 3 vs the sex rule.** "A killing is always `damage`" collides with "imposed sex is
   `use`, with consent coded" when the sex kills (Flesh for Frankenstein, action 8). Under
   `damage`, consent is `not_applicable` by rule, which loses the consent the sex rule wants.
2. **§2.3 / §2.4, `create` of a vaccine is "genetic".** The decision key puts a lab-made vaccine
   under `create`, and §2.4 makes every `create` genetic. So it needs a genetic `technique` and
   `trait`, while §4 gives it direction 0 as non-genetic therapy. The two documents disagree about
   what is genetic.
3. **`technique` on genetic acts whose method is stated but not genetic.** Examples: explosives
   destroying incubating Daleks (a `prevent` of a product), assembling corpses, a couple's
   abstention. The method is stated, so `not_stated` is untrue. `not_applicable` is forbidden on
   genetic acts.
4. **§2.3, "a refusal later reversed is not coded".** This removes hesitation and moral struggle
   from the facts (the Doctor). The judgement analyst then has nothing to cite for `contested`
   except an evidence quote.
5. **§2.2, the subordinate rule vs central products.** "A henchman who only executes is not
   coded" vs the Daleks, a product with minds acting on orders. Who is the agent? (I coded the
   Daleks.)
6. **§3.4 judgement changes.** The `judgements` entry is the starting value. For a participant
   who starts as an opponent and is redeemed (the Onlies in Miri), the minimum-set entry then
   shows `condemned`, and the work's final view appears only in `judgement_changes`.
7. **§1.1 `genetic_status` and believed but false variants.** Robert is believed to carry
   insanity. No slot records a status the characters believe in (compare `knows_origin`, which
   does exist).
8. **S1, works with no genetic act carried out** (Wild, Wild Planet). The thread is anchored on
   genetic actions, so a plan foiled before it is done ("plans not carried out are not coded")
   leaves the thread almost empty. The work's genetic content is then a purpose slot.
9. **`practice_at_end` for an ambiguous ending** (Flesh for Frankenstein: the children "poised to
   continue" the work, or not). No value fits, so I coded `continues_covert`.
10. **Abstract participants that only appear in `practice_at_end`.** A practice "coded only when
    something is done to it as a whole" still has to exist as a participant to be the `of` of
    `practice_at_end`.
11. **§4, heredity_stance "natural human heredity".** Does a humanoid alien race's purity ideology,
    written as an allegory of Nazism (the Kaleds), count?

## 3. Vocabularies

- **Missing (proposed):**
  - motive `propriety` (avoiding shame: Madeline) and `jealousy` (Miri);
  - purpose `gratification` and `reward` (sex given as a reward, Flesh for Frankenstein);
  - technique `abstention`, `assembly`, `destruction`;
  - origin `assembled`;
  - some act or slot for a moral hesitation.
- **Hard to tell apart:**
  - `damage` vs `use` for theft of an object (Jahn's communicators);
  - `confine` vs `use` for a capture meant to supply a donor;
  - `claim` health vs mind for hereditary insanity;
  - `trait` disease vs behaviour for the same.
- **`instigator` vs agent for an order refused.** The Baron orders his creature to kill, and it
  kills the Baron instead. There is no way to code the order, so `defies` had to stretch `ban`
  to cover a maker's command.
- **Never used:** `expression` contrary, `by_omission` yes, consent `proxy`, and most technique
  leaves. These works are pre-molecular.

## 4. What the coding misses / records uselessly

- **How genetic a work is.** Flesh for Frankenstein comes out `negative` on science_valence from
  eight condemned "genetic" acts, yet its dossier says there is no genetics. The portrayal rule
  cannot tell a surgical Frankenstein from a cloning film. A "genetic framing" flag on the act,
  or using `prominence` in the derivation, would help.
- **Belief vs fact about heredity.** This drives the 1917 eugenic melodrama and probably many
  early works: the feared taint that proves absent.
- **Moral hesitation and dilemmas** (the Doctor), which are the core of the episode.
- **Useless or forced here:**
  - consent and beneficiary on many non-genetic plot acts (stolen communicators, a beating);
  - full trait rows for unnamed populations (the corpses, the abductees).

## 5. central_conflict

Easy to write for all five. The coding did not make me want to change any of them. For Married in
Name Only, the coding made me notice that my sentence framed the story as Madeline's dilemma (shame
vs a childless marriage), while the codebook pushes towards the eugenic act. I would keep the
sentence: it records what the story is about for the viewer. For Flesh for Frankenstein, the
sentence has no genetics in it, which matches the dossier. I take that as a sign the work's
genetic content is marginal.

## 6. Changes I would make, ranked

1. Make the portrayal derivation sensitive to how genetic an act is (a `genetic_framing` value on
   create/modify: `explicit` · `implied` · `none`). Otherwise non-genetic creation stories decide
   science_valence.
2. Settle the vaccine and therapy contradiction between §2.3/§2.4 (`create` = genetic) and §4
   (direction 0). For example, `create` is genetic only for beings and genetic products.
3. Allow `not_applicable` or a `physical` technique on genetic acts whose method is stated but not
   genetic.
4. Code moral hesitation: either code a reversed refusal as an `argue` by the agent with itself,
   or add a `hesitated: yes` slot on the act.
5. Add a slot or value for a believed but false genetic status (`believed_variant`).
6. State that a sex act that kills is `damage`, with consent coded anyway (or `use`, with the
   life outcome).
7. Keep central products as agents even when acting on orders (exception to the henchman rule).
8. Add the final judgement explicitly to participants whose judgement changes.

## 7. Time and effort

Most of the effort went into deciding what is on the thread in works with little or doubtful
genetics (Wild, Wild Planet; Flesh for Frankenstein), and into the actions of Genesis of the
Daleks (17, with agent questions). Participants' full trait rows are slow but mechanical. The
judgements were quick once the directions were clear. The direction rules for acts on a product
by its maker vs by others worked well.
