# Feedback, agent A8 (stage 2)

Works: tt0029957 La Bête humaine · tt0076390 My Daughter Hildegart · tt0090293 Warning Sign ·
tt0112634 Carnosaur 2 · tt0909690 MIB "The Take No Prisoners Syndrome" · tt0572179 Enterprise
"Borderland" · tt1376282 L&O UK "Unloved" · tt2758950 Helix · tt2798920 Annihilation ·
tt8589698 TMNT: Mutant Mayhem.

Derived / my reading: neutral/neutral, negative/negative, negative/negative, negative/negative,
neutral/neutral, negative/negative, neutral/neutral, negative/negative, neutral/neutral,
**negative/mixed** (TMNT).

## 1. Per work: what was hard

- **La Bête humaine.** The only genetic fact is an inherited "homicidal mania". The hard part was
  agency: he kills in a "seizure" or "fit". It is goal-directed but has no deliberation, so I coded
  `instinctive`, a value defined for animals and zombies. I could not tell `disease_variant` from
  `trait_variant` for hereditary insanity. Most of the plot (the Grandmorin murder, the affair) is
  off the thread, so the thread is thin and its links are weak (Séverine's urging, S1 c).
- **My Daughter Hildegart.** A eugenic project carried out mainly by upbringing. I was unsure
  whether the conception is a `create` (no selection of the father is stated). The idea's
  claim/polarity was also unclear: a eugenic project whose method is nurture fits neither
  "heredity decides" nor its denial. It was also unclear whether killing the product to keep
  control is +1 (maker controlling its product) or −1 (maker destroying its product). Backstory is
  confusing because the whole story is a flashback inside a 1970s frame.
- **Warning Sign.** S1(e) puts almost the whole outbreak thriller on the thread (24 actions). The
  antidotes are drugs, but `create` is the only act for "a vaccine made in a lab", which makes
  them genetic. I could not tell whether the infected are intentional or instinctive. The sources
  conflict on whether this is "genetic" at all (a designed bacterium, mechanism not stated).
- **Carnosaur 2.** The English and Spanish sources give contradictory origins (a biotech firm
  cloning, or a mad scientist's virus). The containment of the eggs reads as `confine` in one
  source and `use` (kept for analysis) in the other, which flips the direction.
- **MIB episode.** Cloning as a comic plot device. Under the device rule the derived value is
  neutral; without it, two acts give negative. The device rule's exception ("nobody acting on it as
  a product of science") is hard to apply when a character taunts the clone *as* a clone.
- **Borderland.** Part 1 of a serial. I did not use C17, because the following part is
  unresolved too. It was unclear whether Soong engineered the Augments or grew stolen engineered
  embryos. Malik's Nietzsche line is the only "idea", and the heredity_stance rule turns its
  condemnation into `anti_determinist`, which reads wrong.
- **Unloved.** The dossier gives no verdict, so the one genetic question (genes absolve violence?)
  has no answer: `borne_out` has no value for "the dossier does not say". Only four actions are
  possible, and the work cannot be judged on its central point.
- **Helix.** A two-season arc with season 2 only set up. It is unclear whether Ilaria released the
  virus deliberately. Julia's change of side has no scene. `thin` is the only way to say
  "unfinished".
- **Annihilation.** DNA is rewritten by an alien presence. `natural_only` is the closest regime but
  is not nature, and `unexplained` is the closest technique. Josie "allows herself to be
  transformed": the change is the Shimmer's and the choice is hers, and one agent slot cannot hold
  both. The ending makes Lena's own identity contested, which needs `kind: contested` as a change.
- **TMNT.** There are many maker/product acts, and I went over S8 (20). Whether the reversal by
  retro-mutagen is −1 (reversing an alteration) or +1 (genetic technology used heroically) was
  unclear. The derived value (negative) differs from my reading (mixed), see section 4.

## 2. Unclear or contradictory rules

1. **§2.3 / §2.4, `create` for non-genetic products.** "A vaccine or virus made in a lab" is
   `create`, and every `create` is genetic. So a drug antidote (Warning Sign; Helix's cure) becomes
   a genetic action with technique `none`. Meanwhile §4 says therapy that does not alter genes
   points 0. The fact layer and the judgement layer disagree about what is genetic.
2. **§4, the drug-cure readings collide.** "A biotechnology that ends a pandemic portrays the
   science as the rescuer" collides with "therapy that does not alter or select genes: 0". In
   Warning Sign the cure is pharmacology found by a former bioweapon scientist. I chose 0.
3. **§2.2 agency for a person in a compulsive fit or under infection.** The key (goal? deliberates?)
   sends a man strangling in a seizure, and infected workers who plan ambushes, to `instinctive`.
   Neither fits well.
4. **§4 heredity_stance rule.** It derives `anti_determinist` from "condemns ideas that assert it".
   A villain's supremacist slogan that the story never tests (Borderland) becomes
   anti-determinism. The rule should require that the idea be tested (borne_out not `not_tested`),
   or that the work actually argues the other side.
5. **§4, device rule against acting on a clone as a clone** (MIB). It is unclear whether taunts
   about a copy's worth count as "acting on it as a product of science".
6. **§2.3, maker against product.** "Destroying it renounces the work (−1)" and "punishing or
   controlling it carries the practice on (+1)" overlap when a maker kills a product *because* it
   escaped the design (Hildegart). The work is ended to keep control.
7. **§2.1 backstory in frame narratives.** When the whole story is a flashback (Hildegart, and
   Annihilation's interrogation), "the first scene of the story as told" is the frame, so
   everything would be backstory. I used the start of the main narrative instead.
8. **The tiers ignore judged non-maker practitioners.** A sympathetic scientist who is not the
   maker (Fairchild, Phlox), or an official who covers up (Connelly), gets a direction but enters
   no tier. The format asks for a direction on every judgement, yet some never count.
9. **`practice_at_end`** must be a non-empty list, but works with no practice (La Bête humaine,
   Unloved) have nothing to put in it. I used `[]`.
10. **S1(e) and S8** pull against each other in outbreak works: every act against the pathogen is
    protected, so ~15 actions is not reachable.

## 3. Vocabularies

- **Missing terms:**
  - `act`: a "make" for non-genetic products (drugs, antidotes, devices), as proposed.
  - `purpose`: `justify` (defending one's own past act: Aurora's narrative).
  - `regime` / `technique`: a value for alien (non-human, non-natural) genetic change
    (Annihilation).
  - `coding_basis`: `unfinished` (a series whose later part is only set up).
  - `borne_out`: a value for "the dossier does not report the answer" (Unloved). I used the
    sentinel `not_stated`.
  - A value for a past relation (an "old flame").
  - `topic` for an `argue` that urges a plan (Séverine urging a murder): the topic must be
    knowledge, an idea or a practice, so I had to turn her claim into a knowledge participant.
- **Never used:** `transmit` apart from Lantier; `substitute`; `prevent`; `rule`;
  `assisted_reproduction`; `swap`; `molecular_test`; `spare_parts`; `access` (always
  `not_applicable`).
- **Hard to tell apart:**
  - `confine` vs `use` for a product kept "for analysis" (Carnosaur 2), or for an adult daughter
    kept under watch (Hildegart).
  - `contain` vs `protect` vs `punish` as purpose for stopping escaped products (Borderland).
  - `disease_variant` vs `trait_variant` for hereditary insanity.
  - `affiliation` for workers of a front company that belongs to the military.

## 4. What the coding misses or records uselessly

- **The portrayal misses the warmth toward what genetics made.** In TMNT the mutation creates the
  heroes, and a retro-mutagen (genetic technology) saves the city. But the creation of the
  heroes is agentless (0), and sympathy for the products goes to `identity_stance`. The reversal
  is −1 by rule, so the derived value is negative while the film reads as double-edged. Works whose
  made beings are the heroes will drift negative.
- **The device rule is decisive but fragile.** MIB is neutral or negative depending only on
  whether the device rule applies.
- **Thin dossiers can't answer the one genetic question** (Unloved). The coding records a debate
  with no answer, and the work is "neutral" by absence, not by content.
- **Useless or noisy:**
  - `beneficiary` and `defies` on every off-thread fight in outbreak films.
  - The `trait` slot for pathogens and drugs. Its values are features of beings, so "behaviour"
    for a bacterium that maddens people is a stretch.
- **Missing for typical plots:**
  - Who knew what about a secret programme: the cover-up is recorded only as `conceal` acts, not as
    a property of the institution.
  - Whether a product turns against third parties *because of* its design. The "violent Augments"
    question is left implicit.

## 5. central_conflict first

It was easy for all ten. The coding made me want to change none of them, but two looked narrower
after coding:
- **Annihilation.** My sentence ("survive and destroy it while its changes undo the boundary
  between herself and what it copies") is accurate. The coding, though, shows the genetic thread
  as wholly agentless.
- **Warning Sign.** My sentence centres the government's willingness to let the workers die. The
  coding confirms this (Protocol Two is a help declined), and that act is one of the few that
  decides the portrayal.

## 6. Changes I would make, ranked

1. Separate making a non-genetic product from `create`, or let `create` of a drug be non-genetic,
   so that facts and §4 agree on what is genetic (Warning Sign, Helix).
2. Require a tested idea (borne_out yes, no or mixed) before a condemned or endorsed idea sets
   `heredity_stance`.
3. Add an agency value, or a rule, for persons acting in a compulsion or fit or under a mind-taking
   infection.
4. Let some acts toward made beings count in `science_valence`: the heroes' own origin in the
   science, and a genetic tool used to save. Or state explicitly that these go nowhere, so that
   the derived value can be compared fairly with readings like mine on TMNT.
5. Give the tiers a place for judged practitioners who are not makers or sponsors, or drop their
   `direction`.
6. Allow `practice_at_end: []` explicitly, and add a `borne_out`/`coding_basis` value for
   "dossier lacks the answer" and "unfinished series".
7. Clarify backstory in frame narratives (count from the start of the main narrative).

## 7. Time and effort

Roughly: 15% reading, 50% fact coding, 25% judgements, 10% feedback. The heaviest parts were:
- outbreak and monster films (Warning Sign, TMNT, Helix), where S1(e) and the maker/product rules
  protect many acts;
- the `beneficiary`, `defies`, `instigator` and consent slots on non-genetic fights;
- the `doubts` in every work: the vocabulary rarely decides purpose and agency for the off-thread
  acts.

The judgements went faster once the facts were coded. The direction question (§4) was quick
except where two worked readings applied at once (drugs, the reversal, maker kills product).
