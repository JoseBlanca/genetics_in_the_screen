# Feedback, agent B2 (stage 1)

Works: tt0751137 Home (X-Files), tt0119177 GATTACA, tt0275847 Lilo & Stitch, tt0289043 28 Days Later,
tt0399201 The Island, tt1017460 Splice, tt0118480 Stargate SG-1 (series).

## 1. Per work: what was hard

- **Home.** No genetic intervention, only natural inbreeding. S10 makes the breeding nonvolitional
  unless the parents knew the risk, but the breeding is deliberate and has a stated purpose
  ("continue her lineage"). I coded it intentional, and then no foresight value was honest (no
  `not_stated`). The rule for sex (accept, with consent) forces a mutual incestuous union into
  agent and patient. The derived portrayal is **mixed**, an artefact: an endorsed forensic test (+1)
  against a condemned infanticide counted as "selection by heredity" (+1 × condemned).
- **GATTACA.** The two swimming contests test the idea the film is built to test, and no act fits a
  contest; I used `discover` + purpose `prove`. Irene's test gives a false result (success
  `failed`?). Vincent dropping Irene's hair is both a declined test and an argument against
  determinism. 20 actions, against a target of 15, because nearly every scene tests the idea. The
  idea's `claim` (mind or body) decides `heredity_stance`, and "what one can achieve" is both.
- **Lilo & Stitch.** S1(b) requires the dossier to name the product's genetic status as the
  reason for an act. Strictly, most of the film (Stitch's mischief, the custody plot) is off the
  thread, though the whole film is about the made being. Stitch's destructiveness: `instinctive`
  ("programmed creatures") or `intentional`? `life_stage` has no fitting value for an engineered
  alien and no `not_stated`. The portrayal came out **mixed** only because condemned hunts of the
  product count +1.
- **28 Days Later.** The dossier never frames the virus genetically ("does not state if the virus
  was genetically engineered"), yet §2.3 step 2 makes a transforming pathogen a `modify`, so the
  work becomes plot_theme. S5 versus the "free of a pathogen: outcomes on that act" rule: the spread
  can be coded on the release, on the virus's own `modify`, or as one action per named victim. The
  antagonist's sexual-slavery scheme lies two steps from the pathogen; S1(e) admits the lie but
  S1(c) only follows steps from (a) and (b) actions.
- **The Island.** Who kills Tom: Laurent shoots, deceived by Lincoln. The henchman rule (§2.2)
  covers subordinates, not deceived third parties. `by_heredity: yes` on every act done to clones
  because they are clones makes almost every act genetic. Merrick's extermination order is "decided",
  and whether it is carried out is not stated.
- **Splice.** Many acts by the maker against the product and by the product against the maker
  (S8: never dropped), so I coded 20 actions. Pheromone seduction: `accept` or `use`, and what is
  Dren's capacity to consent? A `by_omission` act (the neglect that kills Fred and Ginger) has no
  rule for `purpose`. The portrayal came out **mixed** because Elsa's condemned mutilation of Dren is
  "a damage to a product" (direction −1, so +1).
- **Stargate SG-1.** A ten-season series entry. The units rule offers "one continuing arc" or
  "anthology", and this is neither: one arc (the Asgard's degeneration) and a dozen unrelated
  genetic episodes. I coded the arc plus four episode lines that have endings; consents and motives
  are almost all `not_stated`. A self-cloning species (agent = source = product) has no clean roles.

## 2. Unclear or contradictory rules

1. **§4 direction of `argue`** (3_judgements). "−1: argue with stance against" ignores the idea's
   polarity. Daniel argues *for* "cloning dooms the race" (a natural_order idea that asserts),
   which is an argument against intervention. Stance against a kinship idea ("blood ties make a
   family") is not about genetics at all. Direction must be stance × polarity, and only for ideas
   about intervention.
2. **§4 "a damage to a product to end the threat" = −1.** This produced a spurious **mixed** in
   three of my seven works (Lilo & Stitch, Splice, and in The Island I had to override it). When the
   work condemns a maker's or hunter's cruelty to the product, the rule reads that as approval of
   genetics. The condemnation is sympathy for the product, which §4 itself says belongs in
   `identity_stance`. It also misfires when the damage serves the programme (The Island,
   extermination to preserve it).
3. **"Both signs in the top tier → mixed, whatever the sum"** turns one marginal +1 (a forensic
   test, a vaccine) into mixed. With many judged actions, mixed becomes the default.
4. **The "resist" direction (−1) does not separate opposition to research from recklessness.**
   28 Days Later: freeing laboratory animals resists the experiment (−1), so the condemned release
   would make the work positive. I set it to 0 and recorded a doubt.
5. **S10 versus deliberate breeding** (2_facts §3): agency follows from knowledge of the risk, not
   from whether reproduction is chosen (Home, GATTACA's natural conception "decision").
6. **S1(b) for product-centred films** (Lilo & Stitch, Splice): the status must be named "as a
   reason for the act"; the product's ordinary acts are then off the thread, although the stories
   are about them.
7. **S5 against the pathogen rule** (§2.3, last paragraph): the two rules give different action
   counts for the same outbreak.
8. **Units** (1_foundations): series that are neither one arc nor an anthology.
9. **The henchman rule** (§2.2) is silent on agents who are deceived rather than ordered.
10. **`by_omission`**: there is no purpose, motive or success rule for an omission.
11. **Sex as accept** (§2.3): a mutual act is forced into one agent and one patient. I put both
    parties as agents and patients in Splice, and agent/patient in Home; coders will differ.

## 3. Vocabularies

- **Missing:** foresight `not_stated` (Home, 28 Days Later); act `compete` or `contest` (GATTACA's
  swims); relation `maker_of` (Jumba–Stitch, Clive/Elsa–Dren, Keffler–Anna: the maker-product
  bond that §2.3's maker rules presuppose); purpose `liberate` (The Island, Lilo & Stitch: `protect`
  hides it); motive `liberty` or release (Jumba hunts Stitch for his own release); `life_stage`
  `not_stated`; coding_basis `episodic` (Stargate).
- **Hard to tell apart:** `confine` and `use` for a product held to hide it (Splice's farm); `rule`
  and `reject` for a social worker's custody threat; `discover` and `use` for the contests;
  `damage` and `halt` for the Asgard destroying their homeworld and technology.
- **`decided_by`** has no value when an idea is refuted by design rather than by upbringing, will or
  chance (The Island: the clones are conscious because they were made so).
- **Never used:** `proxy_deceived`, `carrier`, `recombination`, `evolution`, `swap`, `upbringing`
  (technique), `gender`, `intersex`, `method` values other than `not_stated`.
- **The portrayal traits** were almost all `not_stated`; the dossiers give labels ("mentally
  unstable", "cold and transactional") that are critics' readings and are excluded. I coded only one
  (Vincent `obsessive`, with a doubt).

## 4. What the coding misses, and what seems useless

- **It misses** the work's view of genetics when the genetics is a premise rather than an act
  (Lilo & Stitch, 28 Days Later): the derived portrayal then depends on hunts and releases. Genre
  and register (horror, monster-of-the-week, children's comedy) carry much of the judgement and do
  not enter the rule.
- **It misses** the difference between a work that condemns a scientist's cruelty and one that
  condemns the science; the direction rule merges them.
- **Useful:** maker-against-product and product-against-maker acts, `defies`, `expression`, the
  ideas with `borne_out` and `decided_by`. These carried GATTACA, Splice and The Island well.
- **Seems costly for little:** `beneficiary` on every non-genetic act, and `defies` on every
  action. `rival_of` and `close_to` rarely matter. Consent on the many `confine` acts of action
  films (hunts) adds slots with little analytic value.

## 5. central_conflict

It was easy to write first and took a minute per work. The coding never made me want to change
any of them. For Stargate SG-1, the sentence I wrote first (a military team against alien powers,
with the Asgard dying of their cloning) proved to be about the right weight. The coding then
narrowed the series to the Asgard arc, and the sentence keeps the wider frame the coding lost.
For 28 Days Later the sentence does not mention genetics at all, which I think is right and is a
useful signal against the genetic framing that the rules imposed.

## 6. Changes I would make, ranked

1. Redefine the **direction** rule: direction of `argue` = stance × the idea's polarity, and only
   for ideas about intervention. Acts against a product count −1 only when the work frames them
   as stopping the technology, not when they are cruelty or the programme's self-preservation.
   Report sympathy for products only in `identity_stance`.
2. Replace "both signs → mixed" with a threshold (for example, mixed only when the minority sign
   is at least a third of the contributions), or weight by minimum-set membership.
3. Add foresight `not_stated` and `life_stage` `not_stated`.
4. Add relation `maker_of`.
5. Make S10 follow deliberate reproduction (intentional when the breeding is chosen), with foresight
   from knowledge of the risk.
6. Units: a rule for episodic series (code each continuing genetic arc, plus episodes with an
   ending; or split the series into episodes).
7. S1(b): admit every act of or on a central genetic product in product-centred works.
8. A rule for how a pathogen's spread is segmented: either on the release or on the pathogen, not
   both.
9. Act `compete` (or a purpose-only rule for contests).

## 7. Time and effort

Most of the effort went into segmentation and S8 trade-offs (what to drop, what S1 admits) in
GATTACA, Splice and 28 Days Later, and into computing directions for the portrayal, where I
repeatedly had to decide whether to follow the rule or record a doubt. Participant traits were quick
because most portrayal traits are `not_stated`. Stargate SG-1 took long for little: one-sentence
episode summaries yield thin actions.
