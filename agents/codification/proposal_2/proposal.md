# Codification proposal 2: an ethics-first codebook for genetics stories

Angle: research ethics and moral psychology. The codebook records **what is done, to whom, with what
authority, for what and with what result**, in words that do not carry the story's verdict. The
story's verdict gets its own separate layer (section 2.4), so the analysis can measure the gap between
what happens and how the work judges it. That gap matters most for eugenic propaganda, where an
unconsented killing is presented as mercy (*The Black Stork*).

Grounding (counts are approximate regex hits over the 696 open-code records, `scratch/ground.py`):
identity or authenticity 295, enhancement or superhuman 206, weapon or soldier 215, profit or corporate 228,
curiosity, ambition or hubris 189, nature vs nurture 178, cure or therapy 146, grief, replacement or resurrection 81,
consent or coercion 78, eugenics or purity 74, discrimination 66, revenge 63, creation turns on creator 60,
fertility or conception 51, forensic identification 43, accident 42, captives, prisoners or orphans 41, organ supply 39.
In the 740 dossiers, explicit consent words are rare ("consent" 27, "volunteer" 35, "unknowing/unwitting" 26,
"test subject" 50), so **consent must usually be inferred from what the patient knew and could do**.
The vocabulary below is built for that kind of inference.

---

## 0. The action record

```
action:
  n:            order in the story (beat number)
  agent:        participant id   (one or more; "nature" for agentless events)
  act:          §1.1
  trait:        §1.2   (genetic acts only: what genetic feature the act concerns)
  instrument:   participant id or none   (virus, serum, test, device: what is used)   [extension]
  purpose:      §1.3
  motive:       §1.4   (one per agent; multiple allowed)
  beneficiary:  §1.5   [extension]
  openness:     open | covert | not_shown
  aim:          §1.6
  patients:     list of
     - id, role (§1.7), consent (§1.8),
       outcomes: list of {valence, domain, foresight}   (§1.9)
  story_stance: §2.4   (judgement layer, kept apart)
```

Two **extensions** to the curator's structure, both from case grammar and both needed for the ethics:
- **instrument** (the means used). It is needed for **dual use**: the same instrument (ALZ-113, a virus,
  a serum) put to a different purpose in a later action. Without it, dual use can't be computed.
- **beneficiary** (for whom the act is meant). It is needed for Belmont **justice** (who bears the
  burden and who gets the benefit) and for the Kantian **means-only** test (patient ≠ beneficiary and
  no valid consent). The patient's outcomes don't give it: in *The Island* the beneficiaries (the
  sponsors) are not patients of the harvesting.

Granularity: code the beats that involve the genetics or its consequences, usually 5 to 12 per work.
For a series, code the main arc. Uncoded slots are `pending`, never empty.

---

## 1. Action vocabularies

### 1.1 act: what the agent does to the patient

Name the act by its effect on the patient as the story shows it, even when that effect was unintended
(the intention goes in purpose, aim and foresight). Names are neutral: `use`, not "exploit"; `harm`,
not "murder"; `create_being`, not "play God".

```
act
├── natural_event            no intending agent: inheritance, spontaneous mutation, disease, natural death
└── agent act
    ├── genetic act            operates on genomes, heredity or DNA information
    │   ├── create_being        brings a new organism or pathogen into existence (clone, engineer, hybridise, revive)
    │   ├── alter_genome        changes the heredity or genetic constitution of an existing organism (therapy, serum, mutagen, splicing accident)
    │   ├── control_reproduction  decides who reproduces or which conceptus is born (embryo selection, breeding, sterilisation, mate bans, genetic termination)
    │   └── read_genome         tests, sequences, compares or traces DNA or pedigree (screening, forensics, paternity, ancestry)
    └── social act             acts on a being without operating on its genome
        ├── harm                injures or kills, including letting die
        ├── use                 takes body parts, gestation, labour or services, or deploys the being as an instrument
        ├── confine             holds captive or restricts movement
        ├── exclude             denies rights, access, work or partners on the basis of genetic status
        ├── conceal             hides or falsifies information (about origin, risk, the act itself)
        ├── disclose            reveals information to someone
        ├── release             frees or lets loose a being or a pathogen
        ├── resist              evades, flees, refuses or opposes control, without injuring anyone
        └── care                raises, heals, protects, rescues
```

Decision key. 1) Is there an intending agent? No → `natural_event`. 2) Does the act operate on genomes,
heredity or DNA information? Yes → a new organism results → `create_being`; an existing organism's genome
changes → `alter_genome`; who is born or who reproduces is decided → `control_reproduction`; DNA is
read → `read_genome`. 3) Otherwise take the first that applies: injures → `harm`; uses the being as a
means → `use`; restricts movement → `confine`; denies rights by genetic status → `exclude`; hides
information → `conceal`; reveals → `disclose`; frees → `release`; opposes a controller without
injury → `resist`; looks after → `care`. A beat with two acts (escape and kill) is two actions.

### 1.2 trait: what genetic feature the act concerns (genetic acts and natural_event only)

This is what a geneticist compares across works: which features films treat as genetic.

```
trait
├── whole_genome     the act concerns the complete genome as such (cloning, a new organism)
├── disease          disorders, risks, carrier status
├── ability          strength, intelligence, senses, powers, regeneration
├── behaviour        temperament, aggression, morality, criminality
├── appearance       looks, race markers, malformation, species features
├── lifespan         ageing, expiry dates, immortality
├── fertility        ability to reproduce, sterility
├── kinship          relatedness and identity of a person (who someone is, who their parents are)
└── not_applicable   social acts
```
Key: start from the feature the story names and take the first that matches, in the order shown;
`whole_genome` only if no particular feature is the point.

### 1.3 purpose: what the act is meant to do in the world

The function of the act or of its product, as intended by the agent. It is not why the agent wants it
(that is motive). Code the **immediate** use the agent intends for the result: harvesting clones is
`supply_body`, even though the organs are meant to treat someone.

```
purpose
├── body and health
│   ├── treat            restore or protect normal health; prevent disease
│   └── enhance          raise capacities beyond the species' normal range, life extension included
├── lineage
│   ├── have_child       give someone offspring (IVF, donor, surrogate, cloning to have a baby)
│   ├── copy_person      recreate or duplicate a particular individual (lost child, Hitler, oneself)
│   └── shape_lineage    change the heredity of a family line or population (eugenics, purity, breeding programmes)
├── resource
│   ├── supply_body      provide organs, tissue, blood, gametes or gestation
│   ├── weapon           harm or defeat others (bioweapon, super-soldier, assassin)
│   └── labour_or_product  work, service, food, attraction, pet, commodity
├── knowledge
│   ├── research         generate knowledge, test a hypothesis
│   ├── identify         establish who someone is or who they are related to
│   └── sort             classify people by genetic quality to allocate rights or access
├── social order
│   ├── control          make people or beings obey, keep order, surveil
│   ├── protect          keep someone safe; defend against a threat
│   ├── liberate         free someone from captivity, control or restriction
│   └── punish           retaliate, sanction, bring to justice
├── none                 no purpose (natural events; accidents with no intended act)
└── not_shown
```
Key: 1) No intending agent → `none`. 2) If the product is meant to fight or kill → `weapon` (this comes before
`enhance`: a super-soldier is a weapon; an enhancement for the recipient's own sake is `enhance`).
3) Then branch by what the result is for: a body → health; a person or lineage coming into being →
lineage; something to be used → resource; information → knowledge; otherwise → social order.
Within health: restoring normal function is `treat`, going beyond it is `enhance`.
**Enhancement vs therapy is thus decided by the target state (normal vs above normal), not by who pays or how it ends.**

### 1.4 motive: what the agent seeks (one or more per agent)

Ordered by the object of the motive. Valence words ("benevolent", "malevolent", "evil", "greedy") are
excluded; they belong to the judgement layer.

```
motive
├── for oneself
│   ├── gain              money, property, possessions
│   ├── power             domination, control over others, status in a hierarchy
│   ├── ambition          achievement, fame, being first, fulfilling a dream
│   ├── curiosity         knowing or making for its own sake
│   ├── pleasure          amusement, sport, sexual desire
│   └── self_preservation  one's own life, health, freedom, or relief from suffering
├── for particular others
│   ├── love              for a specific person or being: a child, a partner, the dead (grief)
│   └── revenge           retaliation against those who harmed oneself or one's own
├── for everyone or an ideal
│   ├── compassion        relieving the suffering of others in general
│   ├── ideology          a belief about how people or the world should be (race, eugenics, religion, transhumanism)
│   └── duty              orders, law, job, professional or moral obligation
├── instinct              drives without deliberation (predation, programmed aggression)
├── not_applicable        no mind (pathogens, natural processes)
└── not_shown
```
Key: 1) Does the agent have a mind? No → `not_applicable`; acts only on drives → `instinct`. 2) Whom is
the motive for: the agent itself, a particular other, or everyone or an ideal? 3) Choose the leaf in that branch.
Group hatred is `ideology`. Collective agents (a company, "society") take the motive the story gives
for the institution.

### 1.5 beneficiary: whom the act is meant to benefit (multiple allowed)

`agent` · `patient` · `third_party` (a specific other: client, sibling, sponsor) · `public` (humanity,
a nation, future generations) · `none` · `not_shown`.
Key: take everyone the purpose serves, as the agent intends it.

### 1.6 aim: whether the purpose is achieved

`achieved` · `partly` · `failed` · `unresolved` (open ending, cliffhanger) · `not_applicable` (no purpose).
Achievement is judged against the purpose, never against the outcome: Hammond achieves dinosaurs
(`achieved`); the catastrophe is in the outcomes and in later actions. This separates the Frankenstein
shape (success, then catastrophe) from plain failure.

### 1.7 patient role: how the patient takes part in the act

```
role
├── target       the act is done to this being
├── product      the being that comes into existence through the act
├── provider     supplies genetic material, tissue, or a womb (the cloned original, the egg donor, the surrogate)
├── bystander    affected without being targeted (public infected, family, the agent itself when its own act rebounds)
└── none         the act has no patient
```
`provider` is distinctive of genetics: the original of a clone (Jango Fett, Hitler, Tom Lincoln),
whose genome is used, is a patient whose consent can be asked or not.

### 1.8 consent: the patient's authorisation of the act (coded per patient)

Coded from **what the patient knew and could do**, not from whether the story approves.
Capacity is judged at the time of the act.

```
consent
├── capable            the patient could decide for itself
│   ├── asked
│   │   ├── informed_voluntary  knew what would be done and agreed freely
│   │   ├── deceived            agreed on false or withheld information
│   │   └── pressured           agreed under threat, or for payment or release they could not afford to refuse, or out of dependency
│   └── not_asked
│       ├── unaware             did not know the act was being done
│       └── overridden          knew, and was not asked, or refused and was forced
├── incapable          could not decide: not yet existing, unborn, child, animal, impaired, dead
│   ├── proxy_decided     a parent or guardian, or the patient's own earlier wishes, authorised it
│   └── no_one_decided    nobody with standing to protect the patient's interests authorised it
├── not_applicable     natural_event, or the patient has no interests (object, pathogen, plant)
└── not_shown
```
Key: 1) Natural event or no interests → `not_applicable`. 2) Could the patient decide (adult-like
reasoning, alive, existing)? 3) If capable: were they asked? Asked → was it informed and free? Not asked →
did they know? 4) If incapable: did a parent or guardian authorise it? The kind of incapacity is not a
separate value; it is computed from the participant's `life_stage` and `kind`.

Notes:
- **Future persons** (the created being, descendants) are `incapable`. Creating them is almost always
  `no_one_decided` (a laboratory) or `proxy_decided` (the parents). This captures the "future
  generations who cannot consent" problem without a special value.
- **Self-experimentation** (agent = patient) is usually `informed_voluntary`; it is identified by
  computation (agent id = patient id), not by a consent value.
- **Payment counts as pressure** only when refusing means serious hardship (death, destitution,
  prison, losing a child). Belmont's "undue inducement".
- **Deception acts** (`conceal`) make the patient `unaware` by definition.

### 1.9 outcomes: what the act does to each patient

Each outcome is a triple: **valence × domain × foresight**.

- **valence**: `harm` · `benefit` · `none`.
- **domain** (what is affected):

```
domain
├── life             death, or survival
├── body             injury, disease, deformity, transformation, health restored or enhanced
├── mind_identity    memory, sanity, trauma, sense of self, knowledge of one's origin
├── liberty          captivity, autonomy, control over one's body
├── standing         rights, legal status, recognition as a person, discrimination, reputation
├── kin              family and attachments formed or lost
├── reproduction     ability to have or keep children; pregnancy imposed
└── wealth           money, job, property
```

- **foresight** (the double-effect distinction, coded factually):
  `intended` (the outcome is the aim or the chosen means) · `warned` (the risk was known to the agent,
  or stated to the agent, before the act) · `unforeseen` · `not_applicable` (natural event).

Rules:
- **Coming into existence is never coded as a benefit or a harm** (the non-identity problem).
  A creation's outcomes are the conditions built into the product: a short lifespan, sterility, a kill
  switch, captivity from birth, an engineered disease.
- **Severity** follows the domain (`life` is the worst). Within a domain, severity is not coded; see the
  open questions.
- `warned` replaces "hubris": it can be coded from the text (Malcolm warns Hammond, the scientist warns
  the activists, Will warns Jacobs), while hubris is a judgement.

### 1.10 openness

`open` (done publicly or acknowledged in its world) · `covert` (hidden from the public, the law or
the agent's own institution) · `not_shown`. Secrecy is the factual correlate of "lack of oversight".

---

## 2. Participants, judgement layer and work facets

### 2.1 Participant traits (stable over the story; coded at first appearance)

| trait | values (key: one criterion each) |
|---|---|
| **kind**: what it is biologically | `human` · `part_human` (human plus non-human ancestry) · `animal` · `microbe` · `plant` · `alien` · `machine` · `supernatural` · `collective` (group or institution) · `natural_process` (heredity, chance) · `unknown` (agent not identified) |
| **genome_origin**: how its genome came to be | `natural_typical` · `natural_variant` (inherited or spontaneous variant) · `selected` (embryo or breeding choice) · `copied` (clone) · `designed` (engineered before birth) · `altered` (modified after birth) · `revived` (extinct or dead brought back) · `not_applicable` (collectives, machines, processes) · `not_shown`. Multiple allowed: Jurassic dinosaurs are revived and designed. |
| **life_stage** at first action | `not_yet_existing` · `unborn` · `child` · `adult` · `dead` · `not_applicable` |
| **mind** (Gray and Wegner's mind perception, as shown) | `person_like` (speaks or reasons) · `sentient` (feels but doesn't reason) · `non_sentient` · `not_applicable` |
| **standing**: social position in its world | `privileged` · `ordinary` · `marginalised` (poor, minority, disabled, stigmatised) · `captive` (prisoner, lab-held, owned) · `not_shown` |
| **affiliation** (agents) | the current list (`academia`, `corporation`, `government`, `military`, `medical`, `religious`, `criminal`, `independent`, `other`) **plus `family`**: parents are the agents of most reproductive choices · `not_applicable` |
| **expertise** | `scientist` · `clinician` · `lay` · `not_applicable` |
| **gender** | `female` · `male` · `mixed` · `other` · `not_applicable` |

Left out of traits: villain/hero, mad, obsessed, monster, victim (judgements or roles that the actions
generate); "enhanced" (a purpose); "clone" as a kind (an origin). *Vulnerability* is not a trait: it is
computed from `life_stage`, `kind`, `standing` and the agent-patient relation.

### 2.2 Pseudo-participants

`nature` (kind `natural_process`) is the agent of every `natural_event`. `public`, `descendants` and
`clients` are collective participants, so that bystanders and beneficiaries can be named.

### 2.3 Computed work-level indicators (not coded)

| indicator | computed as | ethical concept |
|---|---|---|
| invalid-consent rate | share of patient entries on capable or incapable beings with consent ∉ {informed_voluntary, proxy_decided} | Belmont respect for persons |
| vulnerable patients | patients that are child, unborn, not_yet_existing, captive or marginalised, in genetic acts | research-ethics vulnerability |
| means-only use | use or create_being, patient ≠ beneficiary, consent invalid | Kant's formula of humanity, commodification |
| burden/benefit by standing | standing of harmed patients vs standing of beneficiaries | Belmont justice |
| dyadic reversal | a `product` or `target` of an earlier genetic act is later the agent of `harm` | victim and victimiser |
| creator rebound | the agent of a genetic act is later a harmed patient | "creator punished"; with stance gives poetic justice |
| typecasting index | per participant: harm done as agent vs harm received as patient | Gray and Wegner's moral typecasting |
| dual use | the same instrument or product with two different purposes | dual-use research |
| warned-harm count | harms with foresight `warned` | the factual core of hubris |
| agentless suffering | harm from natural_event, followed by a blame or disclose act by a human | dyadic completion (the search for someone to blame) |
| self-experiment | agent = patient in a genetic act | |
| practice spread | openness of the genetic acts plus `practice_at_end` | |

### 2.4 The judgement layer (kept apart on purpose)

The **moral shape** of a story is the pattern of agent, patient, consent and outcome across the beats.
The **moral verdict** is how the work asks us to see it. They come apart: in *The Black Stork* the shape
is an unconsented killing of a disabled newborn on eugenic grounds, and the verdict is approval. So:

- **story_stance** (per action, optional, only for key beats): `endorsed` · `condemned` · `contested`
  (characters the story respects disagree, and it doesn't settle it) · `unmarked`. Code it from the
  narration, the explicit judgements of characters the story aligns with, and title cards. **Not from
  the outcomes:** outcomes are already coded, and using them twice would turn the stance into a copy
  of the outcome.
- **arguments_voiced** (work level, multiple): the ethical objections or justifications a character or
  the narration states. They are coded as said, not as endorsed:
  `risk` · `consent` · `commodification` (people as property or means) · `unnatural` (playing God,
  natural order, sanctity) · `inequality` (discrimination, class) · `identity` (uniqueness,
  authenticity, open future of clones) · `determinism` (genes as or not as destiny) ·
  `eugenics_history` (Nazis, past eugenics) · `animal_welfare` · `none`.
- The existing `overall_portrayal`, `framing` and `purpose_valence` stay as they are, in this layer.

Rule for clustering: **cluster on the shape (sections 1 and 2.1); describe clusters with the verdict
layer.** That way a finding like "stories with the shape 'unconsented creation, means-only use, dyadic
reversal' are condemned 90% of the time, except in 1910s propaganda" is a result, not an artefact.

### 2.5 Work facets (not actions)

| facet | values |
|---|---|
| **period** | `past` · `present` · `near_future` · `far_future` · `other_world` (alternate history, other planet, fantasy) |
| **science_status** of the central genetic element | `real_practice` · `extrapolation` (a plausible extension) · `fantasy` |
| **practice_at_end** | `abolished` · `contained` · `continues_covert` · `continues_open` · `not_applicable` |
| **arguments_voiced** | see 2.4 |
| kept from existing data | `nature_nurture` stance, `themes`, genre and audience tags (to describe clusters, not to cluster) |

---

## 3. Test codings (15 works)

Notation: `n. AGENT act[trait] → PATIENT(role, consent) | purpose | motive | beneficiary | aim | outcomes`.
Outcomes are `valence:domain:foresight`, with patient initials when there are several. Stance is marked `S=` on key beats.

**Never Let Me Go** (2010, cloning). SOC = society and the medical system (collective), CL = clones (human, copied, child→adult, person_like, captive), HA = Hailsham (Emily, Madame), LU = Miss Lucy, RE = recipients (public).
1. SOC create_being[whole_genome] → CL(product, no_one_decided), originals(provider, not_shown) | supply_body | self_preservation | third_party | achieved | CL harm:life:intended (built-in early death), harm:liberty:intended
2. HA conceal → CL(target, unaware) | protect | compassion | patient | achieved | benefit:mind_identity:intended
3. LU disclose → CL(target, —) | liberate | duty | patient | achieved | harm:mind_identity:warned
4. HA exclude → LU(target, overridden) | control | duty | — | achieved | harm:wealth:intended
5. HA read (Gallery) → CL(target, unaware) | research → protect | compassion, ideology | patient | failed (Hailsham closed)
6. SOC use → CL(target, overridden) | supply_body | self_preservation | third_party | achieved | CL harm:life:intended, RE benefit:body:intended. S=condemned
7. KATHY+TOMMY resist (deferral) → SOC | liberate | love | agent | failed | harm:mind_identity
Shape: the patients stay patients (no reversal), the agent is diffuse, the creators don't rebound, means-only use is pure.

**The Island** (2005, cloning). ME = Merrick (corporation, scientist), CL = clones, SP = sponsors (privileged).
1. ME create_being[whole_genome] → CL(product, no_one_decided), SP(provider, **deceived**: told clones are vegetative) | supply_body, have_child | gain, power | third_party | achieved | CL harm:liberty:intended
2. ME conceal → CL(target, unaware) | control | gain | agent | achieved, then failed
3. ME use → CL(target, unaware) | supply_body | gain | third_party | achieved | harm:life:intended
4. LINCOLN+JORDAN resist (escape) → ME | liberate | self_preservation | agent | achieved
5. TOM harm/conceal → LINCOLN(target, unaware) | supply_body | self_preservation | agent | failed
6. LINCOLN harm → TOM(target, overridden) via mercenaries | protect | self_preservation | agent | achieved | harm:life:intended
7. LINCOLN harm → ME | liberate | revenge, love | patient(CL) | achieved | harm:life
8. LINCOLN release → CL(target, —) | liberate | compassion | patient | achieved | benefit:liberty:intended. practice_at_end abolished
Shape: dyadic reversal plus creator rebound, a just-world ending. It differs from *Never Let Me Go* only from beat 4 on; the alignment of beat sequences will separate them.

**GATTACA** (1997, eugenics, discrimination). PA = parents (family), AN = Anton, VI = Vincent, GC = Gattaca corporation, EU = Eugene.
1. nature natural_event[disease] → VI(target, n/a) | none | n/a | none | n/a | harm:body
2. PA control_reproduction[ability, disease] → AN(product, proxy_decided) | enhance | love | patient | achieved
3. GC read_genome[disease] → VI(target, overridden), all employees | sort | gain | agent | achieved | harm:standing:intended
4. GC exclude → VI(target, overridden) | sort | gain | agent | achieved | harm:standing, harm:wealth:intended
5. EU use(sells his samples) → EU(provider, **informed_voluntary**: payment is not under hardship) | liberate | gain | VI, EU | achieved
6. VI conceal (identity) → GC(target, unaware) | liberate | ambition | agent | achieved
7. police read_genome[kinship] → VI(target, unaware) | identify | duty | public | failed
8. LAMAR conceal → GC; care → VI | protect | compassion, love (his son) | patient | achieved. S=endorsed
9. EU harm → EU(self) | none | self_preservation | agent | achieved | harm:life:intended
Shape: the discrimination is `open` (sanctioned in its world); the deception is the liberating act.

**The Black Stork** (1917, eugenic propaganda). DOC = Haiselden (clinician, medical), BA = baby (natural_variant, child, dependent), MO = mother.
1. nature natural_event[appearance, disease] → BA | — | harm:body
2. DOC disclose → MO | shape_lineage | ideology | public | achieved | harm:mind_identity:intended
3. DOC harm (withholds surgery) → BA(target, **proxy_decided**: the mother agrees after the vision) | shape_lineage | ideology | public(descendants) | achieved | harm:life:intended. **S=endorsed**
Shape = the killing of an incapable patient for the sake of future generations; verdict = endorsed. Factual
coding alone would group it with condemned eugenics stories; the stance layer records the propaganda.
Gap found: letting die is coded `harm`; see the open questions.

**My Sister's Keeper** (2009, reproductive choice). PA = parents (family), AN = Anna, KA = Kate.
1. nature natural_event[disease] → KA | harm:body
2. PA+clinic control_reproduction[disease (HLA match)] → AN(product, proxy_decided) | supply_body, have_child | love | third_party(KA) | achieved
3. PA use → AN(target, proxy_decided while a child) | supply_body | love | third_party | achieved | AN harm:body:warned, KA benefit:body:intended
4. AN resist (lawsuit) → PA | liberate | love (Kate's request) | patient | achieved | PA harm:kin
5. nature natural_event → KA | harm:life. S=contested throughout
Fit: proxy consent by those who benefit from the act is the real ethical point. **Computed** flag:
proxy decider is also beneficiary (conflict of interest).

**Lorenzo's Oil** (1992, hereditary disease). MI = Michaela (carrier), LO = Lorenzo, PA = parents (lay), DR = doctors.
1. nature natural_event[disease] → LO(target), MI(provider, n/a) | LO harm:body, MI harm:mind_identity (guilt)
2. PA research | treat | love | patient | achieved
3. PA care (oil) → LO(target, proxy_decided) | treat | love | patient, public | partly | benefit:body:intended
Shape: agentless suffering, then lay agents; the guilt of the carrier mother is the "dyadic completion" (blame looks for an agent).

**Trading Places** (1983, nature vs nurture comedy). DU = Duke brothers (privileged), WI = Winthorpe, VA = Valentine (marginalised).
1. DU research (swap lives) → WI, VA(target, unaware) | research | **pleasure**, power | agent | achieved | WI harm:wealth, standing, kin:intended; VA benefit:wealth, standing:intended
2. DU conceal → both | research | — | achieved
3. VA disclose → WI | liberate | revenge | — | achieved
4. WI+VA harm (ruin) → DU(target, unaware) | punish | revenge, gain | agent | achieved | harm:wealth:intended
Fix: `pleasure` was added (the bet is sport); without it the motive was forced into curiosity.

**28 Days Later** (2002, pathogen). SC = scientists (academia), CH = chimps, AC = activists, RV = rage virus (microbe), PU = public, SO = soldiers (military), WO = Selena and Hannah.
1. SC alter_genome[behaviour] → CH(target, no_one_decided) | not_shown | not_shown | not_shown | not_shown | harm:mind_identity
2. AC release → CH | liberate | compassion | patient | achieved | AC harm:life:**warned**, PU harm:life, body:**warned**
3. RV harm → PU(bystander, n/a for a virus agent; patients unaware) | none | not_applicable | none | n/a
4. SO confine, use → WO(target, overridden) | have_child | power, pleasure | agent | failed
5. JIM release (an infected soldier) → SO | liberate | love | third_party | achieved | harm:life:intended
practice_at_end contained. Fit: the genetic part is two beats; the rest is generic survival, as it should be.

**Splice** (2009, hybrid). CE = Clive and Elsa (corporation, scientists), NE = N.E.R.D. (corporation), DR = Dren (part_human, designed, person_like?), FG = Fred and Ginger.
1. CE create_being → FG(product, no_one_decided) | labour_or_product | ambition | agent, NE | achieved
2. CE create_being → DR(product, no_one_decided), ELSA(provider, informed_voluntary) | research | curiosity, ambition, love(Elsa) | agent | achieved; openness covert (forbidden by NE)
3. nature natural_event[fertility] → GINGER: sex change, unforeseen
4. CE confine → DR(target, no_one_decided) | control | self_preservation | agent | achieved | harm:liberty
5. ELSA harm → DR | control, punish | power | agent | achieved | harm:body
6. CLIVE use (sex) → DR(target, **incapable**: days old despite her body) | none | pleasure | agent | achieved
7. DR harm → CLIVE (kill), ELSA (rape) | none | instinct | — | achieved | harm:life, harm:reproduction
8. ELSA harm → DR | protect | self_preservation | agent | achieved | harm:life
9. NE use → ELSA(provider, **pressured**: payment) | labour_or_product | gain | agent | unresolved. practice_at_end continues_covert
Shape: a full dyadic reversal (victim and victimiser), creator rebound, and the corporation gains (an unjust world).
Fix: capacity for created beings follows `mind` plus age in the story's time, not body size.

**Memories of Murder** (2003, forensics). PO = police, BK = Baek (marginalised), HG = suspect.
1. KILLER harm → victims | not_shown
2. PO harm, use → BK(target, overridden) | punish | duty, ambition | agent | failed | harm:body, standing
3. PO read_genome[kinship] → HG(target, not_shown) | identify | duty | public | **failed** (inconclusive) | none
4. SEO harm (gun) → HG | punish | revenge | — | failed
Fit: the genetic act is one beat, `aim failed`; DNA is neither hero nor villain. Forensic works will cluster on read_genome plus identify.

**Lilo & Stitch** (2002, children's). JU = Jumba (alien, scientist, criminal), ST = Stitch (alien, designed, person_like), FE = Federation, LI = Lilo (child), NA = Nani.
1. JU create_being[ability, behaviour] → ST(product, no_one_decided) | weapon | curiosity, ambition | agent | achieved; covert
2. FE confine → JU, ST(target, overridden) | punish, control | duty | public | achieved, then failed for ST
3. ST resist (escapes) → FE | liberate | self_preservation | agent | achieved
4. ST harm → property, NA(bystander) | none | instinct | — | — | NA harm:wealth, harm:kin(custody threat)
5. LI care (adopts) → ST(target, —) | protect | love | patient | achieved | benefit:kin
6. ST care (rescue) → LI | protect | love | third_party | achieved
7. FE release → ST | liberate | compassion | patient | achieved | benefit:liberty, kin. practice_at_end not_applicable
Shape: a weapon turned family member. The `instinct`→`love` change of motive in one participant is the nature-vs-nurture arc, readable from the data.

**Multiplicity** (1996, comedy). LE = Dr Leeds, DO = Doug, C1–C4 = clones.
1. LE create_being[whole_genome] → C1, C2(product, no_one_decided), DO(provider, informed_voluntary) | labour_or_product | compassion, curiosity | DO | achieved
2. C1+C2 create_being → C4(product, no_one_decided) | labour_or_product | self_preservation | agent | partly | C4 harm:mind_identity:unforeseen
3. DO conceal → LAURA(target, unaware) | protect | self_preservation | agent | failed | harm:kin
4. clones' acts harm → DO(bystander) | harm:wealth (job lost):unforeseen
5. DO release → C1–C4 (they move to Florida) | liberate | compassion | patient | achieved | benefit:liberty; DO benefit:kin
Gap: the codes can't tell comic harm from tragic harm within a domain (severity; open question).

**Rise of the Planet of the Apes** (2011, gene therapy, animals). WI = Will (corporation, scientist), BE = Bright Eyes, CA = Caesar, FA = father (impaired), JA = Jacobs, ALZ = ALZ-112/113 (instrument).
1. WI alter_genome[ability] → BE(target, no_one_decided) via ALZ-112 | treat | love, ambition | public | achieved | benefit:mind_identity:unforeseen
2. nature natural_event (inheritance) → CA | benefit:mind_identity
3. WI alter_genome → FA(target, **proxy_decided** by the son; covert) | treat | love | patient | partly | benefit:mind, then 4. nature natural_event (immune response) → FA harm:mind, life
5. authorities confine → CA(target, overridden) | control | duty | public | achieved | harm:liberty, body
6. JA alter_genome via ALZ-113 → apes, FRANKLIN(bystander, unaware) | treat | gain | agent, public | achieved | harm:life:**warned**
7. CA alter_genome via ALZ-113 → apes(target, no_one_decided) | enhance | compassion | patient | achieved
8. apes resist (escape) | liberate | self_preservation | achieved
9. ALZ-113 harm → PU(bystander, unaware) | none | not_applicable | — | harm:life:unforeseen. practice_at_end continues_open
Dual use is computed: ALZ-113 has purposes treat → enhance and an outcome of lethal pandemic.

**The Boys from Brazil** (1978, cloning, Nazi eugenics). ME = Mengele (criminal, scientist), BO = boys (copied, child), HI = Hitler (dead), FA = adoptive fathers, LI = Lieberman.
1. ME create_being[whole_genome] → BO(product, no_one_decided), HI(provider, **incapable, no_one_decided**: the dead) | copy_person | ideology | public(the Reich) | partly
2. ME conceal → adoptive families(unaware) | copy_person | ideology | — | achieved
3. ME harm → FA(target, unaware) | **copy_person** (recreate Hitler's upbringing) | ideology | agent | partly | harm:life:intended
4. LI read (investigation, biologist) | identify | duty, revenge | public | achieved
5. BOBBY harm (dogs) → ME | protect | not_shown | agent | achieved | harm:life
6. LI conceal (burns the list) → BO(beneficiary) | protect | compassion | patient | achieved | benefit:life:intended. S=endorsed
Fit: purpose `copy_person` on a killing shows why purpose is separate from act. Hitler as a provider who cannot consent is captured.

**Code 46** (2003, genetic control). ST = Sphinx and the state, MA = Maria (copied), WG = William; the cloning agent is unknown.
1. unknown create_being[whole_genome] → MA(product, not_shown) (the clone of WG's mother)
2. ST read_genome[kinship] → MA(target, overridden), everyone | sort | duty | public | achieved
3. ST control_reproduction (terminates the pregnancy) → MA(target, **unaware**), embryo(product, no_one_decided) | shape_lineage | duty | public | achieved | harm:reproduction:intended
4. ST alter (memory, aversion virus) → MA | control | duty | public | achieved | harm:mind_identity:intended
5. WG use (empathy virus) → WG(self, informed_voluntary) | identify | duty | agent | achieved
6. ST exclude → MA (exile) | punish | duty | public | achieved | harm:liberty, standing. practice_at_end continues_open
Fix: an `unknown` agent kind was needed (the cloning that produced Maria has no named agent).

**The Bad Seed** (1956, heredity). RH = Rhoda (natural_variant, child), CH = Christine.
1. nature natural_event[behaviour] → RH(target, n/a) | no outcome coded: the trait is in `trait`, the harms come later
2. RH harm → Claude, Leroy | gain (the medal) | achieved | harm:life:intended
3. CH disclose → RH (her origin learnt by CH) …; CH harm → RH (overdose) | protect | duty, love | public | failed
4. nature natural_event → RH (lightning) | harm:life. S=endorsed (the ending imposed by the Production Code)
Fix: `trait` on genetic acts (here `behaviour`) records which features the work treats as hereditary; without it, a valence-free inheritance couldn't be coded.

### What did not fit, and how it was fixed

| problem | example | fix |
|---|---|---|
| "existence" as a benefit or harm of creation | clones, Dren, Anna | the non-identity rule: code only built-in conditions |
| purpose `inform` was redundant with the act `disclose` | Lucy, Lieberman | dropped; disclosure purposes are protect, liberate or punish; `punish` added |
| amusement and sexual motives | Dukes' bet, Clive, the soldiers | `pleasure` added |
| suicide and relief | Eugene | `self_preservation` covers relief from suffering |
| an accident is not "what the agent did" | *The Fly*: teleporting fuses the genome | act named by its effect (`alter_genome`), with foresight `unforeseen` and aim `achieved` |
| "foreseen" required mind-reading | activists, Hammond | replaced by `warned` (stated in the story) |
| the agent harmed by its own act | Tom, police | role `bystander` covers the agent itself |
| an unnamed creator | Maria in *Code 46* | kind `unknown` |
| a non-genetic natural disease | Kate's leukaemia | `natural_event` covers disease and death |
| inherited dispositions without valence | Rhoda | the `trait` slot on genetic acts |
| the capacity of fast-grown beings | Dren | capacity follows mind and story age, not body |
| "exploit", "victim" and "monster" smuggled in the verdict | — | neutral act names; the verdict goes to `story_stance` |
| payment as coercion | Eugene vs Elsa | payment counts as pressure only under serious hardship |

---

## 4. Key design choices and rejected alternatives

1. **Consent per patient, built from capacity → asked → informed and free.** This follows the
   structure of informed consent (capacity, disclosure, voluntariness). Rejected: a single
   consented/not consented flag, which loses the clone's original (provider), the deceived sponsor and the
   proxy-decided child, and these are the cases that make genetics stories distinctive.
2. **Patient roles target / product / provider / bystander.** Genetics acts create their patients and take
   material from others; one action has several patients with different stakes.
3. **Purpose (function) separate from motive (desire) and from valence.** The current
   `research_purpose` mixes all three (`benevolent`, `malevolent`, `military`, `curiosity`). Mapping:
   military → purpose weapon; commercial → motive gain; curiosity → motive curiosity; personal → love
   or self_preservation; benevolent and malevolent → the judgement layer.
4. **Foresight as intended, warned or unforeseen.** It is double effect made codable; it replaces
   "hubris", "accident" and "negligence" as values, which can be computed from it.
5. **The judgement layer is separated, not deleted.** Clustering runs on shape; verdict, portrayal and
   framing describe the clusters. Rejected: a "transgression" value or a "nature's revenge" outcome,
   since both encode the moral before the analysis.
6. **Beneficiary and instrument added.** They're needed for justice, means-only use and dual use. They are cheap to code.
7. **Neutral names** throughout (use, harm, create_being, control_reproduction).
8. **Enhancement vs therapy** is decided by the target state (normal vs above normal). Weapon is
   checked before enhance. Rejected: "super-soldier" as a purpose (it mixes the kind of being and the purpose).

Left out, and why:
- **Scientist personality** (obsessed, eccentric, mad): a judgement, and Haynes's types should come *out*
  of the clustering of agents' actions, motives and affiliations, not go in.
- **"Playing God" or "unnatural"** as an act or outcome value: kept only as an argument voiced.
- **Deserved or undeserved fates**: computed (creator rebound plus stance), not coded.
- **Scientific accuracy** in detail: the project's evaluation already covers it; only `science_status` stays.
- **Place type** of the setting (lab, island, city): weak for the questions asked; available in the open codes if needed.
- **Number of victims and scale**: approximated by bystander `public` vs named patients.

---

## 5. Open questions for the curator

1. **Killing vs letting die.** Should the act distinguish omission (withholding treatment: *The Black Stork*,
   denied cures) from commission? It is central in bioethics, rare in the corpus. Proposal: a boolean
   `by_omission` on `harm`, not a new leaf.
2. **Severity within a domain** (a lost job in *Multiplicity* vs ruin in *Trading Places*): add `minor` or `serious`,
   or leave it to tone and genre?
3. **The two extensions** (beneficiary, instrument): do you accept them into the fixed structure?
4. **story_stance:** code it for every action, only for the key beats (proposed), or not at all (relying on the
   existing portrayal and framing)?
5. **Animals' consent:** `no_one_decided` treats laboratory animals like unconsented humans in the
   indicators. Should computed consent rates exclude animals by default (proposed) or include them?
6. **Proxies with a conflict of interest** (parents who benefit, like *My Sister's Keeper*, *Rise*): are they
   computed (proposed) or a separate consent leaf `proxy_interested`?
7. **The 15-leaf purpose list** is at the size limit. Would you merge `identify` and `sort` (losing the
   forensics vs discrimination distinction) or `protect` and `liberate`?
8. **Collective agents** ("society" in *Never Let Me Go*): accept the institution's stated rationale as its
   motive, or code `not_shown`?

Files: `scratch/count.py`, `scratch/ground.py` (corpus counts), `scratch/show.py` (title viewer).
