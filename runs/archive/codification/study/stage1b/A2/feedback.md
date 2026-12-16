# Feedback, agent A2 (stage 1b)

Works: My Daughter Hildegart (tt0076390), Carnosaur 2 (tt0112634), NightMan "Constant Craving"
(tt0660911), Men in Black: The Series "The Take No Prisoners Syndrome" (tt0909690), Avatar: The Way
of Water (tt1630029).

## 1. Per work: what was hard

- **My Daughter Hildegart.** The eugenics is mostly *upbringing* ("model a superior being through
  education and training"); the conception is only "the fruit of a eugenicist utopia", with no father
  or selection named. I had to choose `create` + `selection` vs `transmit`, `origin selected` vs
  `natural`, and whether the iron-discipline upbringing is `by_heredity` (I said no). The result: the
  film's main target, the training, gets no direction in the portrayal. `backstory` was unclear in a
  frame story (1970s bar → 1933 murder → earlier life). `practice_at_end` had no fitting participant
  (one woman's project, not a practice acted on as a whole).
- **Carnosaur 2.** The dossier's sources contradict each other on the central genetic act: a biotech
  firm cloning from fossil DNA (English source), or a mad scientist making a virus to wipe out
  humanity (Spanish source). Nothing in the rules says which source to follow. Also, McQuade's purpose
  differs by source. Most of the plot is survival action, so S1 kept the coding to the dinosaurs.
- **NightMan.** A vampire's cure framed as "DNA strand manipulation". Taking blood for a DNA sequence
  (`use`, the victim as `source`) is not genetic under §2.4, but it is the material of the genetic act.
  The bite that completes the cure was not intended ("This is not possible"), so the `modify` has no
  purpose. Who destroys Volkov is not stated.
- **MIB episode.** Short and clear. The hard parts were who the agent of the break-out is (the
  "mastermind" Lupo or his clone) and whether Lupo is human or alien (`kind` `not_stated`). The rule
  makes a comic plot device read as a negative view of cloning.
- **Avatar: The Way of Water.** A long family adventure with a thin genetic thread (recombinants,
  Kiri's birth, inherited human traits). S1 left out the antagonist's biggest harms (the Tulkun
  slaughter). Kinship acts by a *copy* (the recombinant Quaritch claiming Spider as his son) have no
  relation to sit in. Jake's own avatar origin is not in the dossier. 19 actions, over the S8 target.

## 2. Unclear or contradictory rules

1. **§2.4 genetic actions vs taking genetic material.** A `use` that takes blood or DNA to feed a
   genetic act (NightMan, action 2) is not genetic by §2.4. So `technique` must be `not_applicable`,
   yet the act is plainly on the genetic thread. S4 (preparation merges) would hide the harm to the
   donor.
2. **`technique` on acts that are genetic only through `by_heredity` or as `reveal`/`conceal`.** A
   hostage taken because he is one's son, children mocked for five fingers, a reveal of a cloning:
   none has a method, but `not_stated` says "the dossier does not give it". A value meaning "no
   technique involved" is needed (or `not_applicable` allowed on these).
3. **`backstory` in frame stories** (§2.1). "Before the first scene of the story as told" makes
   everything backstory when the telling opens in a later frame (Hildegart).
4. **Contradictory sources inside one dossier** (Carnosaur 2). §Evidence does not say whether to
   code one account, the majority, or record both.
5. **The minimum set and S1.** S1 excludes off-thread acts, so the antagonist's worst acts
   (Avatar's Tulkun slaughter) are never judged, although the minimum set is meant to catch
   "every action by an antagonist with a harm". It is consistent, but it means a work's villainy can
   be invisible to the portrayal.
6. **§3.4 judgement changes vs the format.** The format gives one judgement per participant plus
   changes; it is unclear whether the judgement listed is the starting or the final value (I used
   the starting value: ER unmarked, then endorsed; MQ condemned, then contested).
7. **Portrayal rule for products by others** (§4). "A damage to a product by others to end the
   threat: −1" counts Jake strangling the recombinant villain as resistance to genetics. In a war
   story the made being is just an enemy soldier, and the fight is not about its making.
8. **`by_heredity` for kinship acts.** §2.4 says "because of what the patient inherits (genotype,
   origin, lineage...)". Is "because he is my son" lineage? §4 gives kinship acts direction 0, which
   implies they are on the thread, but §2.4 does not say so explicitly.

## 3. Vocabularies

- **Missing:** a purpose for surrendering oneself (Aurora: I used `punish`); a purpose for keeping
  control of a person one has made (Aurora killing rather than lose control: I used `preserve`); an
  act or purpose for a threat or hostage-taking (Avatar: I used `use`); a motive for regaining one's
  freedom (prison break: I used `self_preservation`); `expertise` for a masked vigilante; a relation
  for kinship through a copy (proposed `recognises_as_kin`); an abstract participant for one agent's
  own project (proposed `project`) so that `practice_at_end` has something to point at.
- **Hard to tell apart:** `create` vs `transmit` for a eugenic conception by ordinary descent with
  no named variant; `origin` `selected` vs `natural` when the selection is only implied;
  `social_axis` `race_ethnicity` vs `minority_allegory` for mixed-species children; `time`
  `far_future` vs `other_world` for a future on another planet.
- **`mental_state`** has no `contested`, though a film may be built on "mad or logical?" (Hildegart).
- **`narrative_role`** for an ambivalent figure (McQuade hides the truth, then sacrifices himself) is
  forced into antagonist or supporting.

## 4. What the coding misses or records uselessly

- **Misses:** (a) eugenics through upbringing: the training half of a eugenic project has no
  direction toward genetics, so a film against eugenic *training* scores only on its one act of
  conception; (b) technology the story world takes for granted but the dossier calls non-genetic
  (Avatar's avatars): the portrayal then rests on the villains' one genetic act; (c) the register and
  prominence: a comic subplot clone (MIB) and a vampire's pseudo-DNA cure (NightMan) weigh as much as a
  dramatic cloning film. A weight by prominence or register, or a `token` flag for genetics used as a
  plot device, would help the portrayal and the clustering.
- **Useless or noisy here:** the full scientist and portrayal trait slots on minor characters;
  `expression` on agent-less or unexplained creations (always `not_shown`); per-member `member_of`
  relations for a repair team whose members only die.

## 5. central_conflict first

Easy for all five; one sentence each, written before any coding. The coding did not make me want to
change them. Coding did show that in Avatar and Carnosaur 2 my sentence (family against colonisers;
survival against a cover-up) is barely about genetics. That is a useful signal that the genetic
thread is a subplot, and the sentence should stay as it is for that reason.

## 6. Changes I would make, ranked

1. Make "taking genetic material for a genetic act" (and `use` with a `source` patient) genetic in
   §2.4, and add a technique value for genetic actions with no method (`none_involved`), so that
   `not_stated` keeps its meaning.
2. Add a rule for contradictory sources inside a dossier (code the account of the source the
   synopsis follows, record the other in `doubts`, or flag the work `thin`).
3. Restrict the −1 "product damaged by others" direction to acts that target the being *as a made
   being or a threat of its making* (monster stories), not to fights where it is only an enemy
   combatant.
4. Give eugenic upbringing (an upbringing done as part of a eugenic project) a direction, or allow
   `by_heredity: yes` for it.
5. Define `backstory` against the start of the main story, not the frame.
6. Say whether the judgement in the list is the starting or the final value when there are changes.
7. Add the missing terms listed in §3, or say which existing ones to use.
8. Consider a weight or flag for genetics as a plot device (prominence `mention`/`subplot`, register
   `comic`) in the portrayal.

## 7. Time and effort

Most effort went into segmentation under S1 for the two long films (Avatar, Carnosaur 2): deciding
which family or survival acts are one `caused_by` step from a genetic act, and which ends of stories
are "central to the genetic thread". Next came the rare slots each work raised (`by_heredity` for
kinship and eugenic training, `technique` on non-method acts). The judgements were quick once the
facts were set; the portrayal arithmetic was easy but exposed the rule issues in §2.7 and §4.
