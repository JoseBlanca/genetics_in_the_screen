# Adversarial review of `codification.md` (draft 2, 2026-11-24)

Reviewer: Claude (adversarial pass). No repository file was edited. Test works coded from their
dossiers: Still Alice (tt3316960), *Law & Order: SVU* "Identity" (tt0629670), Delivery Man
(tt2387559), World War Z (tt0816711).

## A. Problems, most serious first

### 1. Objective 1 is not a continuation of `overall_portrayal` (§4, §7.1)
- **Problem.** The rubric's field (`agents/evaluate_titles.md` l.146) is "the impression a viewer
  takes away about genetic *science and its practitioners*", and explicitly counts hereditarian
  prejudice with no genetics done as `negative`. `verdict_on_genetics` judges "the genetic
  *interventions* it shows" and becomes `not_applicable` for inheritance-only works. Different
  construct, so the decade chart cannot be "continued without a break". `not_applicable` is used in
  §4 prose and the Bad Seed example but is not in the value list of the §4 table. 121
  `not_evaluated` + 14 `pending` titles (18%) have no "starting value", and the AI-written values
  that exist will anchor the coder ("revised when the stances contradict it"), so the verdict is
  neither blind nor independent.
- **Example.** World War Z: old value `positive` (the WHO science saves people). The only
  "interventions" under §1 are the zombie contagion (`modify{contagion}`) and the vaccine, so the
  new verdict depends on whether the plague counts as an intervention. The Bad Seed would be
  `negative` under the rubric (hereditarian thesis) and `not_applicable` here.
- **Fix.** Decide which is wanted. Either (a) keep `overall_portrayal` with its rubric definition
  unchanged and add `verdict_on_genetics` as a new, separate field; or (b) redefine and recode all
  works blind (without showing the old value), and present the chart as a new series. Add
  `not_applicable` to the §4 value list, or drop it and code inheritance-only works as the rubric
  does.

### 2. Shape and "why things go wrong" are contaminated by non-volitional harm (§6.2, §7.1)
- **Problem.** Shape sums outcomes of "genetic acts", which include non-volitional `transmit` and
  `modify{contagion}`. Every hereditary-disease drama and every plague film then gets a negative
  "moral" shape for misfortune nobody chose, and the shape-verdict "gap" flags them as works that
  "condemn beneficial / endorse harmful interventions". "Why things go wrong" has no value for
  agentless or non-volitional harm: `accident` needs foresight `unforeseen`, but non-volitional
  outcomes are `not_applicable`; `nothing` needs no harm. Such works fall through every category.
- **Example.** Still Alice: harms from `transmit` (Alice, Anna) → shape negative, verdict neutral →
  spurious gap; why-wrong = undefined. World War Z: mass deaths from the virus → shape strongly
  negative, verdict positive → spurious "endorses harmful intervention".
- **Fix.** Compute shape only over actions with agency `intentional` (and their products' later
  acts); report non-volitional harm as a separate "misfortune" measure. Add `nature` (harm whose
  first cause is non-volitional or agent `none`) to why-things-go-wrong.

### 3. "Genetic act" has four different definitions (§1.3, §4, §6.1, §7.1, §7.4)
- **Problem.** §1.3: create, prevent, modify, transmit, discover. §4 stance: those, but discover
  only "with a molecular test", plus "rule or reject by genotype" (no slot records "by genotype").
  §6.1 `maker`: create, modify, prevent, discover-with-test (not transmit). §7.1: "the genetic
  actions", undefined. Consequences: (a) anyone who orders or takes a DNA test is a `maker`, so
  §7.4's "detective = `discover` with a molecular test, *not a maker*" is an empty set; (b) Anna
  and Tom, who take a predictive test, are makers alongside Frankenstein; (c) stance on
  "rule/reject by genotype" cannot be required because it cannot be detected.
- **Example.** SVU "Identity": the detectives/lab who find the biter is chromosomally male are
  `maker`s. GATTACA's job refusal by genotype: no slot says it is by genotype.
- **Fix.** One predicate, defined once in §1: `genetic: yes/no` per action, with the list of acts
  and a boolean `by_genotype` on rule/reject/confine/use. Remove `discover` from `maker`; make it
  its own role `tester`.

### 4. `transmit` vs `create`, and disease onset vs outcome (§1.1, §1.2 key, S5, S11, Bad Seed)
- **Problem.** Key step 1 ("does a being begin to exist?") fires before step 2, so every
  conception that transmits a variant is `create{natural_reproduction}`, and `transmit` is
  reachable only by ignoring the key. The Bad Seed example codes the child as `affected` (existed
  before) at the act that conceives it, contradicting the role table (`product` = "begins to exist
  through the act"). §1.1 lists "disease onset" as an agent-`none` act, while S5 says consequences
  are outcomes; a coder can code Alice's dementia either as `damage` (agent none) or as an outcome
  of `transmit`. Two recessive carriers: one action with two agents (S6 says "same purpose", which
  non-volitional agents lack) or two? Not said.
- **Example.** Still Alice coded both ways by me (see B.1). Jurassic Park action 7 is the same
  fault: the all-female dinosaurs breeding is an unforeseen outcome of action 1's frog DNA (exactly
  the "accident = intentional act with unforeseen outcome" rule of §1.1, illustrated with *The
  Fly*), but is coded as a new act with agent `none` and technique `spontaneous`.
- **Fix.** Key step 1: "…unless the only change is which variant the new being carries by
  ordinary descent → `transmit`". Patient of `transmit` takes role `product` (or a new role
  `heir`). State: disease onset of an inherited variant is an outcome of `transmit`, never a
  separate act; agent-`none` acts only for causes with no prior coded act. Both parents = one
  action, two agents.

### 5. The dossiers cannot support the telling layer, stance-by-staging, or the scientist traits (§1.11, §4, §3.2)
- **Problem.** Dossiers are condensed Wikipedia/fandom synopses, written in story order and
  spoiling twists. They do not say whether a backstory is shown or told (`mode`), when the audience
  learns it (`revealed_late`), how a scene is staged or who the camera aligns with (`stance`,
  `framing`), or a scientist's private life (`life_outside_work`). The "Message"/"How the work
  presents them" sections mix critics' readings with the work's own judgement; a coder will code
  the critics.
- **Example.** Delivery Man: "heartfelt celebration of the act of parenthood" is a critic's
  phrase, which a coder will take as the verdict and as `stated_intent`. SVU "Identity": doctor
  "ulterior motive" is the only stance evidence. None of my four dossiers allowed `revealed_late`
  or `mode` to be coded with confidence, except the Identity twist ("revealed").
- **Fix.** Cut `mode` and `life_outside_work`; keep `revealed_late` only if the dossier says
  "revealed"/"twist". Require stance evidence to be a quoted plot fact (who is rewarded/punished,
  title card, narration), never a review sentence. Instruct the dossier reader to skip "Critical
  Reception".

### 6. Salience decides too much and is not reliable (§1.11, S1, S8, §4, §9.4)
- **Problem.** `core` ("needed in a one-paragraph retelling") gates segmentation F1, the stance
  requirement and S8 pruning. Two coders' paragraphs will differ. S1(b) admits every act on a
  genetically marked participant "because of that", so disease dramas fill up with care and
  decline beats (Still Alice: dean, husband leaving, conference speech, suicide plan, caregiving
  all qualify), forcing S8 cuts that coders will make differently. The F1 ≥ 0.8 target is
  unrealistic for a 27B model segmenting freely.
- **Fix.** Make segmentation a separate Claude pass producing a shared action list (like the
  shared participant list); the local model codes slots on that list. Tighten S1(b) to acts where
  the genetic mark is *named* as the reason in the dossier. Measure segmentation agreement
  separately, on a subset.

### 7. Agency, purpose and foresight contradict each other for animals (§1.1, §1.6, S9, JP example)
- **Problem.** §1.1: animals that pursue goals are `intentional`; non-intentional → purpose,
  motive, aim `not_applicable`. S9: animals have purpose `not_applicable` and motive `drive`, so they
  must be `intentional` yet have no purpose. §1.6: foresight `not_applicable` only for non-intentional
  agency, but JP action 6 (dinosaurs, intentional) uses `n/a`. Zombies: "mindless infected host" is
  `nonvolitional`, so motive `drive` (S9) is disallowed for them though they hunt.
- **Fix.** Add agency `instinctive` (goal-directed, no deliberation): purpose and foresight
  `not_applicable`, motive `drive`. Use it for animals, zombies, programmed creatures.

### 8. The worked examples break the codebook's own rules (§8)
Jurassic Park:
- Hammond's `expertise` is "lay/authority" (single-valued trait, two values).
- Action 1 instigator is HA (a person), but Wu is then typed "company scientist (instigator an
  organisation)". S6 says the organisation is the instigator.
- "Creator not punished (HA survives)": the agent of `create` is WU, not HA; the descriptor is
  computed on the wrong participant.
- Action 5: VI `life:harm:warned` — foresight is "from the agent's side"; Malcolm warned Hammond,
  not Nedry. "Warning ignored (4 → 5)" links a warning to one agent with a harm by another.
- Action 5 purpose `evade`; Nedry's purpose is stealing the embryos (a genetic act, uncoded).
- DN consent `incapable/no_one` in 2-3, `n/a` in 5.
- Action 1 product outcome `liberty:harm` and action 3 `confine` code the same captivity twice.
- Action 2 technique `selection` for making all animals female: that is `engineering` in the film.
- `park(thing)` is not in the participant list.
The Bad Seed:
- Action 4: Claude Daigle (a child) has consent `unaware`; the key gives `incapable`. Purpose
  `none` for an intentional killing for a medal (no purpose leaf fits: see 9).
- Action 6: purpose `protect`; the key says "meant to kill → `weapon`" first. Outcome
  `life:harm` though Rhoda survives (aim `failed`): violates "an outcome records what this act
  changes".
- Action 1: patient `affected` (see 4). Verdict `not_applicable` not in the §4 value list.
- **Fix.** Correct the examples; they will be in every prompt and the local model will copy them.

### 9. Coverage gaps found in coding (§1.2, §1.4, §1.7)
| Missing | Where it broke | Fix |
|---|---|---|
| a **rearing / nurture** act (raise, educate, assign gender, arrange an upbringing) | SVU "Identity" (raising a boy as a girl), *Boys from Brazil*, *Twins*, *Like Father, Like Son*: the nurture side of nature-vs-nurture has no act; coders will pick `use`, `conceal` or `substitute` | add `raise` under `standing` (or a `nurture` branch) |
| **sex / chromosomes** as trait; gender vs sex in the participant trait | Identity: biter "chromosomally male" raised female; `gender` has no criterion | add trait `sex`; define `gender` as presented gender, add `sex` trait |
| **ancestry / race** as a trait | *Heredity* (1912) "war cry of his ancestors stirs the son's blood": behaviour, appearance or kinship? | add `ancestry` |
| `discover` of non-heredity facts | WWZ's central beat (zombies ignore the sick) is not "a fact about heredity, origin or identity" | widen to "a fact about the genetic thread (heredity, pathogen, creature, origin)" |
| abstention / refusal to know or act | Still Alice: Lydia declines the test | add `decline` (or code as act with aim `stopped`, and say so) |
| purposes: **gain** (acquire, steal, inherit), **relief** (end suffering, mercy, dignity), **advocacy** | Rhoda's medal, Nedry's embryos; Alice's suicide plan, *The Black Stork*; Alice's speech | add `acquire`, `relieve` |
| proxy consent obtained by deception | Identity (Reimer case): parents deceived by the doctor; child's consent is `proxy`, the deception is lost | allow a second value on proxy: `proxy_deceived` |
| an act for clinic malpractice / overuse | Delivery Man: 693 donations used for 533 children; the punished misconduct has no act | code as `use` with `repeated`; say so in the key |
| agent unknown | Identity's circumcision; WWZ's "base doctor" introduction | add agent `not_stated` (distinct from `none` = no cause) |

### 10. Act and purpose keys that a coder can read two ways (§1.2, §1.7)
- `damage` vs `care`: the key asks "does health change?" not "in which direction, intended". WWZ:
  amputating Segen's hand; Gerry injecting himself with a pathogen. **Fix:** by the agent's aim
  for the patient's health (worse → damage; better or safer → care); harms go to outcomes.
- `confine` vs `care`: WWZ's Jerusalem wall keeps zombies *out*. **Fix:** say exclusion barriers
  are `care` for those inside.
- `argue` lists "testify", but key step 4 asks "told → `reveal`" first. Forensic testimony will
  split. **Fix:** testimony of a fact = `reveal`; urging a verdict = `argue`.
- `discover` vs `reveal`: is being told one's origin a `reveal` by the teller or a `discover` by
  the told? Both coders will code both, or each one differently. **Fix:** `discover` only by one's
  own inquiry or test.
- `rule` vs `reject`: a company refusing a job by genotype (GATTACA) is an authority deciding
  status. **Fix:** `rule` only for state/court/law.
- `halt` vs `prevent` vs `damage`: destroying embryos or killing the created animals. **Fix:** say
  which.
- Purpose `weapon` first: the hero killing the zombie, a self-defence bite (Identity) and the
  mother killing Rhoda all become `weapon`, so "malice" (purpose weapon on unconsenting patients)
  fires for heroes. **Fix:** `weapon` only for creating or deploying a means of harm against an
  enemy; killing to protect → `protect`.
- `heal` vs `protect` (vaccine: "prevent disease" vs "keep someone safe"). **Fix:** vaccines and
  antidotes → `heal`.
- Purpose/motive overlap: `know`/curiosity, `control`/power, `spectacle`/pleasure,
  `protect`/love/compassion; `evade` (the agent's own position) breaks the level-1 criterion
  "what the act changes in the world" and duplicates `self_preservation`.
- `modify` = "changes the genome", but the key sends any transforming pathogen there; the WWZ
  dossier says explicitly "not a genetic modification". Agent of contagion: virus or host? Both
  `nonvolitional`; unspecified. Every zombie becomes `maker` and `product` (§6.1).
  **Fix:** state that the story's frame decides (transformation = `modify{contagion}`
  regardless of stated mechanism), and that the pathogen, not the host, is the agent.

### 11. Computed descriptors that cannot be computed as specified (§6, §7)
- **Shape needs causal links**: "outcomes caused by genetic acts and by the later acts of their
  products" — no slot links an action to the action that caused it (the rescuer killing the
  creature, the cover-up of the test). Add `caused_by: <action n>`.
- **Shape weighting**: a population patient counts as one outcome, same as Alice's job loss;
  `repeated: yes` compresses 94 murders into one; counts therefore depend on segmentation.
  Weight by collectivity; specify weights before the pilot.
- **Signatures**: §6.1 roles are multi-valued and computed over the whole work, so
  `act[agent role → patient role]` has no single symbol and leaks later events into earlier
  steps. Define a role priority order and compute roles up to that action.
- **Feature count**: triples `branch × role × role` = 7 × 10 × 10 = 700 possible, plus ~100 other
  features; "about 150" is not credible, and LCA with 100+ binary indicators on ~600 works is
  unidentifiable. Pre-select ~30 indicators for LCA; use the full set only for Jaccard.
- **Means only**: `create` with consent missing and patient not beneficiary — products always have
  consent `not_applicable`, so every IVF baby (beneficiary: parents) is "means only".
  Restrict to `use`, `confine`, and `create` with purpose in `resources`/`weapon`.
- **Warning ignored**: `argue` covers warn, advocate, testify, debate; a warning is not
  distinguishable. Add `argue` sub-leaf or require purpose `protect`.
- **Defies design**: "later purposes contradict its creation purpose" needs a contradiction table.
- **Helpless scientist**: "work taken over by an instigator" has no act.
- **Scale**: needs an order of collectivities (is `organisation` larger than `group`, smaller than
  `population`?). State it.
- Alignment: episodes (3–6 actions) vs series arcs (≤15) — global Needleman–Wunsch penalises
  length; use length-normalised or local alignment.

### 12. Consent and outcomes are coded everywhere, used almost nowhere (§1.5, §1.6)
- **Problem.** Consent is required for every patient of every act, including addressees of
  `reveal`/`argue` and collateral victims of `damage`. The descriptors use it only on genetic acts,
  `use`, `create` and proxy. Coding "consent of a murder victim" is noise (Bad Seed coded
  `unaware`; Leroy knew and refused → `overridden`?). `deceived` vs `unaware` overlap: a clone told
  he is going to the Island did not agree and does not know → key says `unaware`, intuition says
  `deceived`.
- **Fix.** Consent only on genetic acts, `use`, `confine`, `care` (medical); `not_applicable`
  elsewhere by rule, not by coder. Define: `deceived` = was given a false account of the act,
  whether or not asked.

### 13. Foresight `warned` reads minds (§1.6)
"Known to the agent" is unobservable in a synopsis; only "stated to it before the act" is codable.
JP action 5 shows the slide. **Fix:** `warned` = a warning to this agent appears earlier in the
action list (then it is computable from `argue` and should not be coded at all), else
`unforeseen`/`intended`.

### 14. Units: series as one arc; thin dossiers (§S10, §5 `coding_basis`)
- 116 series titles. Procedurals and anthologies (CSI, X-Files as a series) have no arc; 15
  actions cannot represent them and the series will cluster as nonsense. **Fix:** for non-serial
  series, code the genetics-relevant episodes or mark `coding_basis: anthology` and exclude.
- `thin` has no criterion. SVU "Identity" (5.6 kB, one source, "the sources do not provide…
  resolution") — thin or not? Episodes (132) will be disproportionately thin and drop out of the
  clustering, biasing story types toward films. **Fix:** criterion (e.g. no resolution stated or
  fewer than 3 codable actions); report the excluded share per type and decade.

### 15. Makers' intent cannot be compared as stated (§4b)
- No mapping between `stated_intent` (warn/endorse/explore/entertain) and verdict/shape
  (positive/negative/mixed/neutral); `entertain` maps to nothing. `warn` has no object (warn
  against misuse while endorsing the science?).
- The rule "a statement about the work in general (a thriller) counts only if it concerns the
  genetics" excludes exactly the evidence that would justify `entertain`.
- Pass 3 reads "the production and themes sections of the sources, not the dossier"; the local
  model needs the raw cached articles, which the pipeline otherwise avoids. Expect
  `not_documented` for most episodes, old and non-English titles.
- (Curator ruling, flagged only:) pooling source authors with film-makers mixes a 1950s novelist's
  intent with a 2010s director's.
- **Fix.** Fix the mapping in advance (warn↔negative, endorse↔positive, explore↔mixed/contested,
  entertain↔compare with `neutral` and with shape only); add an optional `target`
  (practice/misuse/science/prejudice).

### 16. Judgements inside the "facts" used for clustering (principle 1, §3.1, §3.2, §5, §7.2)
- `determinism` is "the story's thesis", i.e. a verdict, but goes into the clustering vector.
  It also conflates scientific accuracy with ideology: Still Alice (a dominant, fully penetrant
  mutation) gets `genes_decide`, the same value as The Bad Seed.
- `position: antagonist` vs `framing: villain` vs `stance`: three overlapping judgements;
  `position` and `ethics` enter the agent-type vectors (§7.4).
- `realism` "as a geneticist judges it": at which date (dinosaur cloning in 1993 vs 2026)? Which
  premise when there are two (WWZ: zombies `impossible`, engineered vaccine `extrapolated`)?
- **Fix.** Move `determinism` to the judgement layer and split it: `heredity_accuracy` (geneticist)
  vs `determinism_thesis`. Drop `position` (computable from protagonist + framing) or keep it out of
  clustering. `realism`: judged by today's science, of the most central genetic act; curator-coded.

### 17. Participant traits: timing and duplication (§3.1)
- "At first appearance": story-world or telling? Identity's twin first appears (story-world) as
  an infant, (telling) as a teenager: `life_stage` child or adult?
- `origin: cloned` and `mark: altered` duplicate a reported `create`/`modify` action already in the
  list (JP DN: `cloned` + action 1). State which one the computations use.
- `kind: thing` includes "embryo stock" while consent, life_stage and `prevent` treat embryos as
  beings.
- `kind: hybrid` "genome from more than one species": is one transgene enough (a transgenic crop,
  Caesar)? Give a threshold.
- `expertise` single-valued; physician-researchers (John Howland) and professor-executives (Hammond)
  need two.
- `collectivity`: 533 donor children, "group" or "population"?
- `sibling_of`: genetic or rearing? It matters exactly where relations matter (switched babies,
  donor half-siblings). Split like parenthood.

### 18. Trait key contradicts itself (§1.4)
"First match in this order" with `whole_genome` listed first, but "`whole_genome` only if no
particular feature is the point". `kinship` is not a feature of an organism; it is a relation.
Mutation-driven powers vs inherited "bad blood": `ability` vs `behaviour` fine, but chromosomal sex,
ancestry, and pathogen traits (WWZ vaccine) have no leaf. **Fix:** order the list in key order;
replace `kinship` with technique-level `identity` purpose (it already exists); add `sex`,
`ancestry`, `not_applicable` for non-organism products.

### 19. Principle 4 broken by optional slots (§0.4, §1.10, §1.1)
`instrument` "optional"; `instigator` has no `not_stated`; `agent` has no `not_stated`; trait has
no `not_stated` (Identity: which trait?). **Fix:** every slot gets the three sentinels, or the
document says which ones and why.

### 20. Cost and pilot
- Slot-by-slot prompting (§9.2): ~700 works × ~9 actions × ~18 slots (+ per-patient role, consent,
  outcomes) ≈ 120–150 k calls, plus ~60 k trait calls. At local-27B speeds this is weeks of
  compute, and per-slot calls lose cross-slot consistency (the purpose-motive-aim triple should be
  answered together). **Fix:** batch slots by group (act+technique+trait; patients; purpose+motive+
  aim; telling) per action.
- Pilot (§11.6): 20 films, no episodes, no non-serial series, no forensic story, no comedy except
  Twins, one hereditary-disease drama; two pilot works are the §8 examples. Reliability and the
  shape thresholds will be set on the easy cases. **Fix:** add 3 episodes (one forensic), one
  procedural series, one silent/eugenics film, one hereditary-disease drama, one zombie film;
  replace the two example works.

## B. Four test codings (compact; notation of §8; problems in **bold**)

### B.1 Still Alice (2014), tt3316960 — hereditary disease
Participants: AL Alice (human, single, natural, disease_variant, person, adult, female, lay? —
**a linguistics professor: `scientist`?**), JO John (physician-researcher: **clinician and
scientist**), AN Anna (+ unborn twins), TO Tom, LY Lydia, BE Dr Benjamin (clinician), DE dean
(authority, academia), AP Alice's parent (**not in the dossier; agent of transmit has no
`not_stated`**).
1. [reported] AP transmit{natural_reproduction; disease} → AL (**affected or product?**; genome) nonvolitional
2. (agent none) damage → AL (body:harm, mind:harm) — **or outcome of 1 (S5)? coded both ways**
3. BE discover{**molecular_test or inference? dossier: cognitive testing + "familial"**; disease} → AL(source) | identify | duty | achieved | stance req.
4. BE reveal → AL(addressee; mind:harm:intended?) — **duplicates 3**
5. [reported] AL transmit → AN, TO, LY? (**LY's status unknown: no value; TO did not inherit:
   patient of an act that did not happen**)
6. AN, TO discover{molecular_test; disease} → self(source+addressee, agreed; AN mind:harm:warned, TO mind:benefit) | identify | **motive? not stated (self_preservation? love — AN is pregnant?)** | achieved | stance **unmarked or contested (LY declines)?** → **AN and TO become `maker`s**
7. LY declines test → **no act**
8. AL conceal → DE | evade | self_preservation | failed
9. DE rule → AL(wealth:harm, standing:harm) | **purpose? none fits** | duty | achieved
10. AL argue → conference | **purpose? (advocacy) none fits** | compassion | achieved
11. AL damage → AL (suicide plan) | **purpose? (relief) none fits** | self_preservation?? | stopped
12. JO reject → AL(bonds:harm) | **purpose not_stated** | ambition | achieved
13. LY care → AL | protect | love | achieved
S1(b) admits all of 8–13; S8 cap is reached. Facets: contemporary · domestic · dramatic · regime
**normalised? (is a test an "intervention"?)** · realism real · determinism **genes_decide (same as
The Bad Seed)**. Verdict: neutral (old value neutral). Shape: **negative from non-volitional harm →
spurious gap**; why-wrong: **no value**. Intent: "restrained, understated approach" → not about
genetics → `not_documented`.

### B.2 *Law & Order: SVU* "Identity" (2005), tt0629670 — forensic / nature-nurture episode
Participants: DR doctor (clinician or scientist, affiliation unknown), PA parents (group), TA twin
raised as girl (human, natural, `copy`, **life_stage at first appearance: infant (story-world) or
teen (telling)? gender: female or male? no `sex` trait**), TB twin sister, GM gang member, DT
detectives (group, investigator), LB lab.
1. [reported, revealed late] **agent not_stated** damage → TA (botched circumcision; body:harm:unforeseen)
2. [reported, revealed late] DR argue → PA | know | belief, ambition | achieved
3. [reported, revealed late] PA ?? → TA (raise as a girl) — **no act: `conceal`, `substitute`, `use`
   all possible**; consent `proxy` (**parents deceived by DR: not codable**)
4. [reported, revealed late] DR use → TA (test subject; incapable/proxy; mind:harm) | know | ambition — **stance optional: the condemned act is not genetic**
5. TA damage → GM (bite in self-defence) | **`weapon` by key; `protect` intuitively** | self_preservation
6. LB/DT discover{molecular_test; **trait: none fits (sex)**} → TA(source) | identify | duty → **DT are `maker`s; §7.4 "detective" type empty**
7. TB conceal (false confession) | protect | love
8. DT reveal → TA, TB(addressee; mind:harm:unforeseen) | identify | duty
Facets: contemporary · community · dramatic · realism real · social_axis sex_gender · determinism
genes_decide? · closure **not stated** · `coding_basis` **thin? no criterion**. Verdict on genetics:
**the moral weight is on a nurture experiment, which no genetic act carries; objective 1 misses
the point of the episode**. Old portrayal: not_evaluated (no starting value).

### B.3 Delivery Man (2013), tt2387559 — comedy, donor conception
Participants: DW David (human, natural, mark none, lay, family), SB sperm bank (organisation,
medical_institution), CH 533 children (**group or population?**), D1 daughter, A1 actor, BR Brett,
EM Emma, BB unborn baby, CT court, mothers (**absent from dossier; needed as agents of create**).
1. [reported] SB use → DW(source, agreed; wealth:benefit:intended) | spare_parts | wealth | achieved | repeated — **DW's own motive (money) is lost: he is a patient**
2. [reported] mothers create{assisted_reproduction; whole_genome} → CH(product), DW(source) | reproduce | not_stated | achieved | instrument SB | repeated — **the overuse SB is punished for is not an act**
3. [reported] SB conceal → CH (identity; mind:harm) | **purpose? protect (donor)** | duty
4. CH argue → CT (class action) | identify | **motive? not stated**
5. SB lawyer reveal → DW (533 children) | identify | duty
6. DW care → A1 (covers his shift) — **"care" stretched: no generic help act** | protect | love
7. DW care → D1 (saves from overdose; life:benefit) | protect | love
8. DW conceal → CH | evade | wealth, self_preservation | achieved
9. CT rule → SB(wealth:harm), DW(wealth:benefit) | **purpose? (`acquire` missing)** | duty
10. DW reveal → CH (Facebook; bonds:benefit; DW wealth:harm — **`intended` or `warned`?**) | identify | love
11. DW accept → CH | — | love | achieved
12. EM create{natural_reproduction} → BB — **on the thread or not? coders split**
Facets: contemporary · community · comic+dramatic · regime normalised · realism extrapolated? ·
determinism **not_addressed** · closure resolved · practice_at_end **continues_open (never in
question; needs `not_addressed`)**. Verdict: positive? Stance on 2 **cannot separate the practice
(endorsed) from its misuse (condemned)**. Intent: dossier's "heartfelt celebration of parenthood"
is a **critic's phrase; risk of being coded as makers' intent and as verdict**.

### B.4 World War Z (2013), tt0816711 — outbreak / zombie
Participants: VI virus (microbe, origin not_stated), ZO infected (human, population, **mark
altered?**, mind non_sentient/contested), GL Gerry (investigator, **civil_government (ex-UN) or
independent?**), FA Fassbach (scientist, academia), WH WHO staff (**group of named scientists:
S6 wants each named one**; affiliation **medical_institution or civil_government?**), UM Umutoni
(authority), SE Segen (military), IS Israel (organisation), HU humanity (population).
1. [reported] base doctor ?? → soldiers (introduced infection) — **agent intent unknown, act unknown**
2. VI/ZO **(which is agent?)** modify{contagion; **trait? behaviour?**} → HU(n/a; life/body/mind:harm) nonvolitional, repeated — **dossier: "not a genetic modification"**
3. FA argue → UM (find the origin) | heal | duty | achieved
4. UM use → GL (coerced by eviction threat) | know? | duty
5. IS confine/**care?** → (wall keeps zombies out) | protect | duty | failed
6. GL **damage or care?** → SE (amputation; body:harm:intended, life:benefit) | protect | compassion
7. GL damage → ZO (grenade) | **weapon (key) — later read as "malice"** | self_preservation
8. GL discover{inference; **trait?**} → (zombies ignore the sick) — **not a heredity fact: outside `discover`**
9. GL **care or damage?** → GL (self-injection with pathogen; agreed; body:harm:intended, life:benefit) | know, protect | self_preservation | achieved — **stance optional, yet this is the endorsed core act**
10. WH create{engineering; **trait n/a**} → vaccine(thing, product) | **heal or protect?** | compassion | achieved
11. WH care → HU | heal | duty | partly
Facets: contemporary · society · dramatic · realism **impossible (zombies) or extrapolated
(vaccine)?** · closure threat_persists. Verdict: positive (old value positive). Shape: **massively
negative from the non-volitional plague → spurious gap**; why-wrong: **no value**; every infected
person is **`maker` and `product`**.

## C. What I would cut

1. `mode` (shown/reported/imagined) and `life_outside_work`: not in the dossiers, low reliability.
   Keep `imagined` as a flag only if the fears analysis is actually planned.
2. `repeated`: affects counting only; replace with a collectivity on the patient.
3. `instrument` (optional, used only for "dual use", which can be read from products and purposes).
4. Consent and outcomes on addressees of `reveal`/`argue`/`conceal` and on collateral `damage`
   victims: set by rule.
5. Foresight `warned` as a coded value: compute it from prior `argue`.
6. `framing` per participant and `position`: overlap with stance; keep one (stance) plus
   protagonist.
7. The existing `intervention_outcome` and `purpose_valence` once shape and aim exist: they
   duplicate them and will disagree.
8. `closure` (merge into `practice_at_end` + a `threat_persists` flag) and `arena` (serves no
   objective that `time`, `regime` and collectivity do not).
9. One of the two clustering representations for the first pass: run the sequence alignment
   only after the feature-vector clusters have been reviewed; LCA with fewer than ~30 indicators.
10. `ethics` (scientist trait) unless the pilot shows α ≥ 0.67: it is a character verdict feeding
    the scientist types.
