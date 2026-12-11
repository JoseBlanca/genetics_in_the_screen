# Feedback, agent A7 (stage 2)

Works: tt0220107 Tomorrow's Children, tt0076210 The Island of Dr. Moreau (1977), tt0088960 Creator,
tt0111301 Street Fighter, tt0708912 Voyager "In the Flesh", tt0374455 Stargate Atlantis,
tt1329675 Family Guy "Family Gay", tt2331143 Like Father, Like Son, tt3967856 Okja,
tt25728230 Chicago Med "We All Know What They Say About Assumptions".

Derived portrayal compared with my own reading: they agree in 6 works and differ in 4: Creator
(derived negative, my reading neutral), In the Flesh (mixed vs neutral), Stargate Atlantis
(negative vs mixed), Family Gay (positive vs neutral).

## 1. Per work

- **Tomorrow's Children.** The facts were easy. The idea "a corrupt bloodline is inherited" was hard: the film condemns the
  policy, but its story never refutes the idea (the family is all "unfit", and the one fit child turns out not to be of
  their blood). `borne_out` has no value for "the twist sidesteps the test", and the work's view of the idea is not the
  same as its view of the policy. Mrs. Mason's drunken revelation has no `agency` value (it is neither deliberate nor
  without a goal).
- **The Island of Dr. Moreau.** It produced 22 actions, because the protected categories (maker against product, product
  against maker, ends of stories) fill the S8 target on their own. Maria's nature is deliberately left open, but `hybrid`
  and `knows_origin` have no `contested` value. M'Ling's origin is not stated. It was unclear whether the beings killing
  their maker point −1 (they end the practice) or 0 (§4 says the acts of a product are 0).
- **Creator.** The two sources disagree on whether the clone was made. The halt, the moral hesitation and the rival's
  sabotage each count as renouncing genetics, so the derived value is negative. The film, though, is a warm comedy about
  grief with a lovable Nobel-winning scientist.
- **Street Fighter.** Most of the plot is off the thread, so the coding misses Bison's off-thread crimes. When the agent
  is not the instigator, it is unclear whose design `expression` is measured against: Dhalsim secretly preserves
  Charlie's humanity, which matches his own design (`as_predicted`) and goes against Bison's (`contrary`). The decline of
  the rescue (Dhalsim and Charlie stay behind) needed the "help declined" rule stretched.
- **In the Flesh.** The genetic content is the means of a Cold War parable. Two incidental acts of equal weight (an
  extraction I judged condemned, an exchange of techniques I judged endorsed) give `mixed`, where the episode is
  indifferent to genetics. Purposes are missing for improving a disguise and for trading knowledge.
- **Stargate Atlantis.** This took the most work: five seasons, three successive genetic projects, 45 actions. It is
  hard to tell an arc from a stand-alone episode when a technology recurs (the ATA gene, Teyla's Wraith DNA). Many
  dossier sentences are dialogue lines or passive sentences with no named speaker or doer, so many agents are
  `not_stated`. The arc's derived value is negative partly because two endorsed cures (Sheppard restored, the Athosians
  turned human again) count −1 as "reversing an alteration".
- **Family Gay.** The gene is a comic device. Condemning conversion therapy counts as condemning resistance to a genetic
  alteration (direction −1 × condemned = +1), so the derived value is positive. The `claim` slot has no value for sexual
  orientation, and "sexuality is inborn", endorsed, becomes `hereditarian`.
- **Like Father, Like Son.** The coding works, but almost everything gets direction 0 (kinship acts, a test used to
  identify kin), so it comes out `neutral`, which is right. `substitute` (switched babies) is not among the genetic acts
  of 2.4. `identity_stance` is defined for made beings and copies, not for kinship ("blood ties make a family").
- **Okja.** The forced breeding is hard to class: is a `use` that propagates an engineered line genetic? The dossier
  also contradicts itself on whose piglet it is. Several acts have no fitting act: a sale (Nancy sells Okja's life), a
  resignation (Lucy). The ALF has no `affiliation` value.
- **Chicago Med.** Thin and simple. `by_heredity: yes` on a thiamine treatment ("to counter what the patient inherits")
  makes a drug therapy a genetic action.

## 2. Rules that were unclear or contradictory

1. **§4 directions: "reversing an alteration −1".** When the heroes cure the damage of a genetic act with genetic
   medicine (Stargate actions 13 and 38), the cure counts against genetics. Likewise "an upbringing that overcomes an
   engineered nature −1" makes condemning conversion therapy count *for* genetics (Family Gay). The question in §4
   treats resisting one alteration as resisting genetics as such.
2. **§4: renouncing a personal project.** A scientist who gives up his own cloning project for love (Creator) is coded
   like a ban on cloning.
3. **The threshold for `mixed` on tiny tiers.** With two contributions, any disagreement gives `mixed`
   (In the Flesh). A minimum weight (say three non-zero contributions) before `mixed` or a sign is allowed would help.
4. **`borne_out` against the work's judgement.** There is no value for an idea the twist sidesteps (Tomorrow's
   Children). §1.2 says the work's endorsement "usually follows `borne_out`"; this is a case where it does not, and
   there is no slot to record why.
5. **`expression` (C4) when the agent and the instigator have different designs** (Street Fighter, Dhalsim and Bison).
6. **S1 and `by_heredity` (C5) "to counter what it inherits, including what it was given by design".** It made genetic,
   among other acts, Moreau's whippings, a kidnapping to a conversion camp, a drug for an inherited disease, and a
   suicide to hide what one is. It is very broad.
7. **Units (Foundations).** It is unclear whether recurring participants belong to every unit's minimum set. I judged
   them once, in the arc. It is also unclear what to do with a technology that recurs across episodes without one
   continuing story (the ATA gene).
8. **S8 with protected categories.** In works with a maker and a product, the protected acts alone exceed the target
   (Moreau: 22, Okja: 20, Stargate: 45).
9. **2.2 agents that are dialogue lines without a speaker.** Coding them `not_stated` loses purpose and motive. Coding a
   named regular would rely on memory of the series, not on the dossier.
10. **Evidence for judgements.** "How the work presents them" mixes plot facts with critics' labels ("Villainous",
    "Sympathetic victim"). §1 rule 4 forbids critics' sentences, but these labels are often the only cue. I cited them as
    cues; the rule needs to say whether that is allowed.

## 3. Vocabularies

- **Missing terms.**
  - `affiliation: activist` (the ALF in Okja).
  - `agency`: no value for an involuntary or drunken disclosure.
  - `hybrid` and `knows_origin`: no `contested` value (Maria in Moreau).
  - `claim`: no value for sexual orientation.
  - Acts: a sale or exchange (Okja), a resignation (Lucy), a grant or funding (Creator), a lawsuit (Like Father); I used
    `free`, `reject`, nothing, and `argue` for them.
  - Purposes: improving a disguise, trading knowledge, harming out of envy (the switch: I used `punish`).
  - `foresight`: no `not_stated` value listed (I used the sentinel).
- **Terms I never used.** `swap`, `recombination`, `prevented` (the role was coded only as a participant), `gender`
  values, `legal`.
- **Hard to tell apart.** `raise` vs `rule` vs `damage` for a maker's laws and punishments (Moreau). `reform` vs `heal`
  vs `weapon` for turning a Wraith into a human. `confine` vs `use` for taking a product to market. `mind` vs
  `identity` for sexuality.

## 4. What the coding misses, and what seems useless

- **Missed.** Genre and register count heavily in my reading (comedy in Creator and Family Gay, camp in Street Fighter),
  but nothing in the derivation uses them. In series, the coding does not record that the heroes' genetic medicine is
  routine and trusted, the background against which their failures stand out. The villain-geneticist as a *product*
  (Michael) becomes visible only by combining participant changes.
- **Useless or costly.** Full portrayal traits for every minor participant. Relations such as `member_of` for every crew
  member. The `knows_origin` slot for beings whose origin is not at issue.

## 5. central_conflict

Writing it first was easy for the films and hard for the series, where one sentence must cover five seasons. The coding
did not make me want to change any sentence. For In the Flesh it confirmed that the conflict (mutual fear, first strike
against truce) is not genetic at all, and the derived `mixed` misses this. For Chicago Med I wrote that no conflict is
tied to genetics, which the coding bears out.

## 6. Changes I would make, ranked

1. Revise the §4 direction rule so that a cure, a reversal or a renunciation of one bad or personal project is not read
   as resisting genetics as such. Ask instead whether the element shows genetic science or its practitioners in a good
   or bad light.
2. Require a minimum number of non-zero contributions before `mixed` (or any sign) is derived; otherwise derive
   `neutral`.
3. Let `register` (comic, satirical) enter the derivation, or at least the analyst's reading, through an explicit rule.
4. Add a slot for how the work treats an idea when this differs from `borne_out` (e.g. `work_stance`), and a `borne_out`
   value for a test the story sidesteps.
5. Narrow C5 `by_heredity` to acts whose reason, as the story states it, is the inheritance or design.
6. For series: list protected acts per unit, set an S8 target per season or per unit, and say how recurring
   participants enter each unit's minimum set.
7. Add the missing terms of §3.

## 7. Time and effort

Stargate Atlantis took about a third of the whole effort, mostly in segmenting units and in attributing unnamed agents.
Across the works, the most time went to the doubts (rules that did not decide) and to the directions in the judgement
phase. The fact templates themselves were quick once each act was named.
