# Codification proposal 1: an event-semantic coding of genetics stories

Angle: computational linguistics and knowledge engineering. The curator's frame (agent, act, patient,
consent, purpose, aim, outcomes) is a predicate–argument structure. This proposal makes it rigorous by
borrowing what event annotation has already settled: which participants count as which role, how
to separate intentional agents from non-agentive causes, how to tell a product from a patient, how
to cut a story into units, and how to measure whether two coders agree. The vocabularies themselves
are designed from the corpus (open codes of 696 titles, the 608-title keyness list, the existing
practitioner data, and 16 test codings).

Contents
0. The model in one page (and its grounding in event semantics)
1. Action vocabularies (trees, definitions, decision keys)
2. Segmentation rules: what counts as one action
3. Participant traits and relations
4. Work-level facets
5. Derived descriptors (computed, not coded)
6. Test codings of 16 works, and what they taught
7. Design choices and rejected alternatives
8. Inter-coder reliability protocol
9. Left out, and why
10. Open questions for the curator

---

## 0. The model in one page

```
WORK
 ├─ facets (5): time · regime · register · realism · determinism
 ├─ participants: ID + 11 traits (what it is, how it came to be, what is genetically distinctive,
 │                moral standing, age class, gender, affiliation, expertise, position, framing, collectivity)
 ├─ relations between participants: genetic_parent_of, rearing_parent_of, genetic_source_of,
 │                shares_genome_with, member_of
 └─ actions, in story-world (fabula) order:
      agent(s) + agency  ── act (+ means) ──>  patient(s), each with
                                                 role (affected / created / source / addressee)
                                                 consent
                                                 outcome(s) + welfare for that patient
      instrument(s) · beneficiary(ies) (+ their outcomes) · purpose · motive · aim
      mode (shown / reported / imagined) · salience (core / secondary) · repeated
```

The curator's sentence, slot by slot, with the role-theory and ontology equivalents that fix its meaning:

| Slot | Meaning here | Case grammar / PropBank / FrameNet | Dowty proto-roles | CIDOC-CRM | Narrative ontologies |
|---|---|---|---|---|---|
| agent | participant the story holds responsible for the act | Agentive / ARG0 / Agent, Cause | proto-agent: volition, causation | P14 carried out by (E7 Activity) | SIG agent; Drammar agent |
| **agency** (new) | whether the agent acted with will, and whether this effect was meant | FrameNet Agent vs Cause | volition entailment | E7 Activity (actor) vs E5 Event (no actor) | — |
| act | what changes in the patient | the predicate (frame) | — | E7 subtype | Propp function (derived) |
| means (new) | the genetic technique | FN Means / Manner | — | P32/P33 used technique | — |
| patient: affected | pre-existing participant changed by the act | Objective / ARG1 / Patient | proto-patient: change of state | P31 has modified | SIG patient of affect |
| patient: **created** | participant that begins to exist through the act ("effected object") | Factitive / VerbNet Product, Result / FN Created_entity | "does not exist independently of the event" | P108 has produced; E63 Beginning of Existence | — |
| patient: **source** | participant whose body or genome is the material used | VerbNet Source/Material / FN Ingredients | — | P126 employed | — |
| patient: **addressee** | participant whose knowledge the act changes | Dative / ARG2 Recipient / FN Addressee | — | E13 Attribute Assignment | SIG belief |
| instrument | thing or subordinate executor used | Instrumental / FN Instrument, Intermediary | — | P16 used specific object | — |
| beneficiary | who the act is meant to serve | Benefactive / VerbNet Beneficiary | — | — | SIG "provides for" |
| purpose | the intended function in the world | FN Purpose | — | P21 had general purpose | goal (SIG, Drammar) |
| motive | what the agent seeks for themselves or cares about | FN Reason / Explanation | — | P17 was motivated by | motivation (Drammar) |
| aim achieved | whether the purpose came true | — | — | — | SIG goal actualised / ceased |
| outcome + welfare | the change for each patient, and whether it is good or bad for that patient | — | change of state | E81 Transformation, E69 Death | SIG affect impact (+/−) |
| consent | the patient's agreement, coded on the three elements of valid consent (capacity, information, voluntariness) | — | — | — | moral dyad (Gray & Wegner) |
| mode | whether the event happens in the story world | ACE/ERE realis; TimeML modality | — | — | fabula vs syuzhet |

Three consequences of taking role theory seriously, each of which the test codings needed:

1. **Agent and cause are different roles.** A pathogen spreading, a gene passing from mother to son,
   a spontaneous sex change in a lab hybrid, lightning killing Rhoda: these have a cause but no will.
   The `agency` slot keeps the actions comparable (same shape) while purpose, motive and aim become
   `not_applicable`. Moral descriptors are computed only over intentional agents.
2. **Products are not patients.** A clone does not exist before the cloning; it cannot be "affected" or
   asked for consent. FrameNet, VerbNet and Dowty all separate the created entity from the affected one,
   and this corpus is mostly about created entities. So `created` is a patient role, with consent
   fixed to `not_applicable`. The person whose DNA was used gets its own role (`source`): Hitler,
   the Leda original, Elsa's own DNA in *Splice*, Jerome's samples in *Gattaca*.
3. **Information acts have two patients.** A revelation is about someone (the subject, whose secret is
   `identified`) and to someone (the `addressee`, who becomes `informed`). Paternity tests, forensics, "you are a
   clone", warnings that go unheeded and lies to a mother all need both roles.

---

## 1. Action vocabularies

Every vocabulary has explicit sentinels. Convention: `none` = coded, nothing there; `not_stated` =
the story does not say; `not_shown` = the story does not show whether it happened; `not_applicable` =
the slot cannot apply (e.g. purpose of a virus). A slot is never left empty.

### 1.1 agency (one value per action)

Criterion: did a participant act with will, and was this effect what it meant to do?

| Leaf | Definition |
|---|---|
| `intentional` | A participant acted with will and this effect is what it meant to do. Includes animals and creatures that pursue goals (raptors hunting). |
| `accidental` | A participant acted with will, but this effect was not intended (the fly in the telepod, the mutagen spilt in the raid, Nedry's shutdown freeing the dinosaurs). |
| `nonvolitional` | A participant caused the effect without will: a pathogen, a parent passing on a variant, rage-infected hosts, a substance. |
| `none` | No participant causes it: spontaneous mutation, natural disease onset, lightning, starvation. Agent slot = `none`. |

Decision key: (1) Is there a causing participant? no → `none`. (2) Does it have will in this act? no →
`nonvolitional`. (3) Did it intend this effect? yes → `intentional`, no → `accidental`.

Rule: when agency is not `intentional`, purpose, motive and aim are `not_applicable`.

### 1.2 act (one leaf per action; 16 leaves in 5 branches)

Level-1 criterion: **which property of the patient does the act change?** Level 2: how it changes.

```
act
├─ EXISTENCE  (whether a being exists or will exist)
│   ├─ create     brings a new being or genetic product into existence (product in role `created`)
│   └─ prevent    stops a being from being conceived or born, or a being from reproducing
│                 (sterilisation, contraception, abortion, ban on breeding)
├─ MAKEUP     (what an existing body is made of or carries)
│   ├─ modify     changes the genome of an existing being (engineering, mutagen, fusion, gene therapy,
│   │             spontaneous change, reversal)
│   └─ transmit   a heritable variant or a pathogen passes from one body into another
│                 (inheritance, infection, deliberate release of a pathogen on people)
├─ CONDITION  (health and integrity of the body, makeup unchanged)
│   ├─ treat      improves health without changing the genome (drug, vaccine, antidote, oil, transplant)
│   ├─ extract    takes biological material from a body (organs, blood, marrow, eggs, DNA samples, mutagen)
│   └─ damage     injures, kills or destroys (by force or by any process, agentive or not)
├─ INFORMATION (who knows a genetic fact: identity, kinship, guilt, carrier status, origin, risk)
│   ├─ discover   obtains a genetic fact (test, screening, forensic match, investigation, research)
│   ├─ reveal     makes a genetic fact or risk known to someone (disclosure, warning, exposure)
│   └─ conceal    hides or falsifies a genetic fact (lie, cover story, impersonation, destroying records)
└─ STANDING   (a being's liberty, rights, status or bonds)
    ├─ classify   assigns rights, status or opportunities by genotype or genetic origin
    ├─ control    confines, owns, monitors or uses a being (captivity, servitude, surrogacy, test subject)
    ├─ free       ends a being's confinement or ownership (escape, rescue from captivity, purchase)
    ├─ obstruct   blocks or forbids another participant's action (ban, lawsuit, prosecution's resistance)
    ├─ care       raises, protects, accepts or rescues from danger
    └─ reject     abandons, disowns, expels or refuses to accept a being or a kind of being
```

Decision key (ask in order; the first yes wins, which also settles events that fit two branches):
1. Does a being or genetic product begin to exist, or is its coming into existence or reproduction blocked? → `create` / `prevent`.
2. Does an existing body's genome change, or does something heritable or infectious pass into it? → `modify` / `transmit`.
3. Does the body's health or integrity change, with no change in makeup? → `treat` (better) / `extract` (material removed) / `damage` (worse).
4. Does someone's knowledge of a genetic fact change? → `discover` (agent learns) / `reveal` (others are told) / `conceal` (others are kept from it or misled).
5. Otherwise, standing: by genotype? → `classify`; liberty taken or used? → `control`; liberty restored? → `free`; another's act blocked? → `obstruct`; supported? → `care`; withdrawn? → `reject`.

Precedence examples: an abortion is `prevent` (Q1), not `damage`; infecting is `transmit` (Q2), not
`damage`; harvesting organs is `extract` even when the donor dies (death is the outcome); a gene therapy
that cures is `modify` (Q2), with purpose `heal`; Lieberman burning the list is `conceal` (Q4).

### 1.3 means (genetic technique; only for create, prevent, modify, transmit, discover; else `none`)

Level-1 criterion: mechanism. Level 2: how it is directed.

```
means
├─ REPRODUCTION (new genome from existing ones)
│   ├─ natural_reproduction   sexual reproduction, natural inheritance
│   ├─ assisted_reproduction  IVF, donor gametes, insemination, surrogacy, with no choice of genome
│   ├─ selection              choosing which embryos, gametes or parents (embryo screening, breeding)
│   └─ cloning                copying the genome of one individual (incl. from ancient or dead tissue)
├─ ALTERATION (existing genome changed)
│   ├─ engineering            directed change: editing, transgenes, splicing species, designed genome
│   ├─ mutagenesis            undirected change with an external cause: serum, ooze, machine fusion,
│   │                         radiation framed genetically, virus that rewrites hosts
│   └─ spontaneous            undirected change with no cause: natural mutation, sex change, zygote split
├─ TRANSFER
│   └─ contagion              infection by a pathogen
└─ READING (for discover)
    ├─ molecular_test         DNA, blood-group, biomarker or genome test of any kind
    └─ circumstantial         records, resemblance, confession, observation, inference
+ none (non-genetic act) · not_shown
```

Several values may apply (`cloning+engineering` for *Jurassic Park*).

### 1.4 patient role (per patient)

| Leaf | Definition | Test |
|---|---|---|
| `affected` | existed before the act and is changed by it (default) | would it exist without the act? yes |
| `created` | begins to exist through the act | no |
| `source` | provides the body or genome used (donor, original of a clone, DNA sample owner) | its material is an ingredient |
| `addressee` | its knowledge is what changes | the act is said or shown *to* it |

The agent may also be a patient (reflexive): self-experiment, suicide, discovering one's own status.

### 1.5 consent (per patient)

Built on the three conditions of valid consent in bioethics: **capacity, information, voluntariness**.

```
consent
├─ not_applicable   no will in the act (agency not intentional), patient is a thing,
│                   or patient role is `created` (cannot be asked before existing)
├─ NO CAPACITY      patient cannot consent (animal, embryo, young child, dead, infected and mindless)
│   ├─ proxy        a guardian decided for it (parents for a child, owner for an animal)
│   └─ incapable    no one with standing decided for it
└─ CAPACITY
    ├─ UNINFORMED
    │   ├─ unaware      did not know the act was happening
    │   └─ deceived     agreed on false or missing information
    └─ INFORMED
        ├─ coerced      agreed under threat, payment in desperation or pressure
        ├─ against_will knew and refused or resisted
        └─ agreed       free, informed agreement (incl. self-experimentation, requested mercy)
```

Decision key: (1) Is it `not_applicable`? (2) Could the patient consent? no → was there a guardian
decision? `proxy` / `incapable`. (3) Did the patient know? no → `unaware`; misled → `deceived`.
(4) Did they agree freely? refused → `against_will`; pressured → `coerced`; yes → `agreed`.

Proxy flag (computed): a `proxy` where the guardian is also the agent or the beneficiary (*My Sister's
Keeper*) is a conflicted proxy.

### 1.6 purpose (list; the intended function of the act in the world)

Level-1 criterion: domain of the intended effect. Coded for the acting agent (the sponsor's purpose
and the creator's may differ: then they are separate actions or the shared one is coded).

```
purpose
├─ HEALTH (bodies of individuals)
│   ├─ heal           cure, prevent or relieve disease or suffering (incl. mercy killing)
│   ├─ enhance        give abilities or traits beyond the norm
│   └─ extend_life    longevity, youth, replacement organs or body for oneself or a client
├─ HEREDITY (who is born, and with what)
│   ├─ reproduce      obtain offspring, kin or companions
│   ├─ revive         bring back a lost individual or species as a copy
│   └─ shape_heredity decide which traits or beings are born, in a person or a population (eugenics,
│                     avoiding an affected child, sterility by design)
├─ CONFLICT (relations with others)
│   ├─ fight          harm, defeat or eliminate an adversary or rival (weapons, soldiers, assassination)
│   ├─ govern         rule, sort, police, own or subjugate others
│   └─ protect        keep someone safe
├─ ECONOMY
│   └─ produce        make goods, food, labour, organs or spectacle for use or sale
└─ KNOWLEDGE
    ├─ know           find out how nature works (research, experiment)
    ├─ identify       establish identity, kinship, guilt, innocence or genetic status
    └─ cover_up       keep a fact hidden
+ none (the act is its own end) · not_stated · not_applicable (agency not intentional, or the agent
  is a non-sapient creature)
```

Decision key: ask "what is this act meant to do in the world?" and pick the branch by domain; when
two apply, list both (`produce,heal` for drug proteins). Never code here what the agent personally
gets (that is motive).

### 1.7 motive (list; what the agent seeks or cares about)

Level-1 criterion: **whose good or harm the agent is after**.

```
motive
├─ SELF
│   ├─ gain               money or possessions
│   ├─ status             power, fame, career, legacy, achievement
│   ├─ curiosity          knowledge, the challenge of the feat
│   ├─ personal_wellbeing own health, youth, beauty, comfort, lifestyle
│   ├─ self_preservation  survival, escape, own freedom
│   └─ drive              an innate urge the story presents as biological (hunger, mating, rage)
├─ PARTICULAR OTHERS
│   ├─ attachment         love of, or longing for, particular persons (incl. wanting a child)
│   ├─ redress            righting or avenging a wrong (justice and revenge alike)
│   └─ cruelty            wish for, or pleasure in, others' harm
└─ OTHERS IN GENERAL OR A CAUSE
    ├─ compassion         concern for others' welfare in general
    ├─ ideology           racial, political, religious or progress creed
    └─ duty               felt obligation: office, orders, moral duty
+ not_stated · not_applicable (agency not intentional)
```

Redress joins justice and revenge on purpose: the difference is the story's judgement, which lives in
`framing` and the existing evaluation, not here. Purpose vs motive: Merrick clones *to produce*
organs (purpose) *for money* (motive); Lieberman burns the list *to protect* the boys (purpose) *out of
compassion* (motive).

### 1.8 aim (one value)

| Leaf | Definition |
|---|---|
| `achieved` | the purpose came true |
| `partly` | came true in part, for some patients, or with a large deviation |
| `failed` | the act was carried out but the purpose did not come true (incl. warnings ignored) |
| `prevented` | the act was stopped before it was carried out |
| `not_shown` | the story does not show the result |
| `not_applicable` | agency not intentional, or purpose `not_applicable` |

Key: Was the act carried out? no → `prevented`. Yes → result shown? no → `not_shown`; yes → full /
part / not.

### 1.9 outcome (per patient and per beneficiary; list) and welfare (one per patient)

Outcome level-1 criterion mirrors the act tree: which property of the patient ended up different.

```
outcome
├─ EXISTENCE   dies          dies or is destroyed
├─ MAKEUP      altered       genome changed or carries something new (mutated, hybridised, infected)
├─ CONDITION   harmed        injured, ill, deformed, depleted
│              healed        cured, restored, relieved
│              spared        a harm that threatened it did not happen
├─ KNOWLEDGE   informed      learns a genetic fact
│              deceived      holds a false belief about a genetic fact
│              identified    a genetic fact about it becomes known to others
├─ STANDING    captive       loses liberty, is owned or used
│              freed         regains liberty
│              excluded      loses rights, status or bonds
│              included      gains rights, status, care or bonds
├─ LINEAGE     reproduces    has or carries offspring
│              childless     loses offspring or fertility
└─ none        no change
```

`created` patients need no "begins to exist" outcome: the role says it. Their outcome records only what
the creation itself imposed on them (built-in sterility, built-in disease).

**welfare** (per patient): `gains` (+), `loses` (−), `mixed` (±), `none` (0). Judged by the patient's
interests as the story shows them, not by the agent's view and not by the story's moral verdict (that
is `framing` and the evaluation). Welfare is a separate slot so that outcome leaves stay neutral
(`altered` can be a gift or a curse).

### 1.10 mode, salience, repeated

| Slot | Leaves |
|---|---|
| mode | `shown` (happens on screen in the story world) · `reported` (backstory or told) · `imagined` (dream, fear, fantasy, false belief) |
| salience | `core` (needed in a one-paragraph retelling of the genetic story) · `secondary` |
| repeated | `yes` (one action stands for a series of identical acts: 94 murders, serial donations) · `no` |

Analyses use `shown` + `reported` by default; `imagined` actions are kept for a separate analysis of
fears (Ronnie's maggot dream in *The Fly*).

---

## 2. Segmentation rules: what counts as one action

Unitizing is where coding schemes lose most agreement (Krippendorff's α_u problem). These rules
make the cuts nearly deterministic.

| # | Rule | Grounding |
|---|---|---|
| U1 | **Genetic thread filter.** Code an event only if (a) its act is genetic in itself (create, prevent, modify, transmit, extract; information acts about genetic facts; classify), or (b) an agent or patient is a genetic product or a genetically marked being *and* the act happens because of that status, or (c) it directly resolves an (a) or (b) action (killing the creature, freeing the clones, exoneration). Heists, romances and side plots are out. | relevance filter, as in ACE event types |
| U2 | **Fabula order.** List actions in story-world chronology. Backstory revealed late goes where it happened, with mode `reported`. | fabula / syuzhet; TimeML |
| U3 | **One predicate–argument tuple.** A new action starts when the agent, the act leaf or the purpose changes. Same agent, act and purpose on several patients at once is one action with several patients. | PropBank one-predicate-one-frame |
| U4 | **Preparation merges.** Steps that only prepare or implement one act (collecting amber, filling gaps with frog DNA, library research, law school) are part of that act: they go into means or instrument. | FrameNet subframes collapse into the main frame |
| U5 | **Iteration merges.** Repeated identical acts are one action with `repeated: yes`. | ERE event hoppers |
| U6 | **Consequence or new action?** An intended effect is an *outcome* of the act. A continuous later effect on the same patient (Brundle's slow decay, clone disease) is an outcome too. A new action starts only if (i) a participant acts anew, (ii) a non-agentive process changes a new patient (contagion spreads), or (iii) the effect was not intended: every unintended effect on the thread is its own `accidental` action of the same agent, with the act leaf that describes the effect. | causal chain segmentation (Zacks event segmentation; CRM P15 was influenced by) |
| U7 | **Causers and executors.** The agent is the participant the story holds responsible. A subordinate executor (henchman, hired killer, the clinic doing a family's IVF, a set-on dog) goes in `instrument`. If the executor pursues its own purpose, it is a separate action (Nedry). | FrameNet Intermediary; causative constructions |
| U8 | **Collectives.** A group is one participant when the story treats its members as one will (a corporation's scientists, a sect). A member who acts for their own purpose becomes a participant of their own, linked by `member_of`. | rubric practice already used for practitioners |
| U9 | **Joint agents.** Several agents in one action only when they act together with the same purpose (Clive and Elsa). | FN Co-participant |
| U10 | **Speech acts.** Telling, warning, lying and exposing are actions when they move a genetic fact or risk (`reveal`, `conceal`). Opinions, debates and moral speeches are not actions; their content goes to work-level facets. | speech-act theory; ERE Contact events excluded |
| U11 | **Length.** 3–12 actions per work. If more qualify, keep the `core` ones. For series and franchises, code the main arc of the whole run, not episodes. | — |
| U12 | **Non-sapient agents.** Animals and creatures that pursue goals are `intentional`, but their purpose and aim are `not_applicable` and their motive is `drive`. A created being that plans (Dren, Superfly) gets purposes like a person. | proto-agent sentience |

---

## 3. Participant traits and relations

A participant is any character, group, being or thing that fills a role in at least one action.
Traits describe it **at its first appearance** and never change; changes are actions. Each trait
says one thing.

| Trait | Criterion | Leaves (definition) |
|---|---|---|
| **kind** | what it is, biologically or materially | `human` · `animal` · `plant` · `microbe` (incl. viruses) · `hybrid` (genome from more than one species, human or not) · `alien` · `supernatural` (vampire, demon, curse-born) · `machine` (robot, AI, device) · `material` (DNA, tissue, sample, embryo held as stock) · `substance` (serum, mutagen, drug, oil) · `record` (list, ledger, database) |
| **collectivity** | how many and how organised | `single` · `group` (a few, named together) · `organisation` (structured body with roles: firm, army, lab, sect, family business) · `population` (an unstructured class: the clones, mutants, in-valids, humanity, a species) |
| **origin** | how it came to exist, genetically | `natural` · `assisted` (IVF, donor, surrogate, no choice of genome) · `selected` · `cloned` · `engineered` · `not_shown` · `not_applicable` |
| **mark** | what the story makes genetically distinctive about it at first appearance | `none` · `disease_variant` (hereditary disease, carrier or predicted risk) · `trait_variant` (inherited non-disease trait: power, talent, "bad seed", lineage) · `copy` (shares its genome with another: clone, identical twin) · `mixed_genome` · `altered` (genome changed after birth, before the story) · `not_applicable` |
| **standing** | how the story asks us to regard it morally | `person` · `sentient` (feels, not a person) · `non_sentient` · `contested` (the story leaves it open) · `not_applicable` |
| **age** | life stage at first appearance | `unborn` · `child` · `adult` · `mixed` · `not_applicable` |
| **gender** | | `female` · `male` · `mixed` · `other` · `not_applicable` |
| **affiliation** | who it works for (reuses the rubric) | `academia` · `corporation` · `government` · `military` · `medical` · `religious` · `criminal` · `independent` · `other` · `unknown` · `not_applicable` |
| **expertise** | relevant knowledge | `life_science` (geneticists, physicians, biologists, lab staff) · `other_profession` (detective, lawyer, journalist, other scientist) · `lay` · `not_applicable` |
| **position** | narrative function | `protagonist` · `antagonist` · `supporting` · `background` |
| **framing** | how the story judges it (reuses the rubric) | `hero` · `villain` · `ambivalent` · `neutral` · `not_applicable` |

Keys: kind before collectivity (a corporation is `human` + `organisation`; a herd of dinosaurs is
`animal` + `population`). Origin is how it was made; mark is what is notable; standing is the story's
regard; position is plot function; framing is moral judgement. A clone is `cloned` + `copy`; a natural
twin is `natural` + `copy`; Brundle is `natural` + `none` (his change is an action); an X-Men mutant is
`natural` + `trait_variant`.

**Relations** (binary, between participant IDs; several allowed):
`genetic_parent_of` · `rearing_parent_of` · `genetic_source_of` (original of a clone, DNA donor of a
creation) · `shares_genome_with` · `member_of`. The first two separate genetic and social parenthood,
the core of nature-versus-nurture, adoption, switched-at-birth and donor-conception stories.
`creator_of` is not a relation: it is derived from `create` actions.

---

## 4. Work-level facets (not actions)

| Facet | Criterion | Leaves |
|---|---|---|
| **time** | story time relative to production | `past` · `contemporary` · `near_future` · `far_future` · `other_world` (fantasy, alien world, alternate history) |
| **regime** | status of genetic intervention in the story world | `natural_only` (no human intervention exists) · `clandestine` (hidden from society) · `exceptional` (known but rare) · `normalised` (part of ordinary life) |
| **register** (list) | mode of address | `dramatic` · `comic` · `satirical` · `didactic` (teaches a lesson explicitly: propaganda, public-health films) |
| **realism** | the central genetic premise, as a geneticist judges it | `real` (exists as shown) · `extrapolated` (plausible extension) · `impossible` (contradicts known biology) · `supernatural` (mixed with magic) |
| **determinism** | the story's thesis on how far genes decide a person (extends the existing nature-vs-nurture stance to all works) | `genes_decide` · `both` · `environment_decides` · `not_addressed` |

Reused, not recoded: themes, genre, audience tags, `overall_portrayal`, `intervention_outcome`,
practitioner `framing` and `affiliation`.

---

## 5. Derived descriptors (computed from the codings)

| Descriptor | Computation |
|---|---|
| victims | patients with welfare `loses` in actions with an `intentional` agent and consent in {unaware, deceived, coerced, against_will, incapable, proxy}, excluding patients framed `villain` |
| punished villains | the same, for patients framed `villain` (Merrick, Mengele, Mirando). Without this split, heroes who kill villains count as victimisers |
| victimisers | intentional agents of the actions that make victims |
| created victim-victimiser | a participant `created` by a `create` or `affected` by a `modify`, that is a victim *and* a victimiser |
| creator's fate | outcomes of the agents of successful `create`/`modify` when they are later patients; "backfire" if the agent is harmed by its own product |
| missing consent rate | share of patients (person or sentient, role affected or source) in intentional genetic acts whose consent is not `agreed` |
| who pays / benefits | patients with `loses` vs beneficiaries and patients with `gains`, tallied by kind, origin, collectivity, age, affiliation |
| why things go wrong (curator's slot) | **accident**: an `accidental` action causes losses; **malice**: motive `cruelty` or purpose `fight` against non-consenting patients; **power and abuse**: agent is an organisation (corporation, military, government) with purpose `produce`/`govern`/`fight` and victims; **hubris**: motive `curiosity` or `status`, aim `achieved`, followed by accidental or created-being actions with losses; **nothing**: no losses on the thread |
| story signature | per action, the string `agent kind/origin · act · patient kind/role · welfare`; sequences of signatures are aligned (Needleman–Wunsch) for beat-level clustering; recurrent subsequences are the emergent "Propp functions" |

The test codings below are written in a line format that a parser reads, so each descriptor can
be computed from them (see `derive.py` in this folder).

---

## 6. Test codings (16 works)

Format (one line per item; the parser reads these blocks):
```
F time | regime | register | realism | determinism
P ID | kind | collectivity | origin | mark | standing | age | gender | affiliation | expertise | position | framing | name
R ID relation ID
A# | mode salience [*=repeated] | AGENTS agency | act:means | instrument | PATIENT:role/consent>outcomes(w); ... | BENEFICIARY>outcomes(w) | purpose | motive | aim
```
w: `+` gains, `-` loses, `±` mixed, `0` none. Mode S/R/I = shown/reported/imagined; salience c/s.

### 6.1 The Island (2005), tt0399201: cloning
```coding tt0399201
F near_future | clandestine | dramatic | impossible | not_addressed
P MER | human | single | natural | none | person | adult | male | corporation | life_science | antagonist | villain | Dr. Merrick
P SPO | human | population | natural | none | person | adult | mixed | independent | lay | background | neutral | sponsors
P CLO | human | population | cloned | copy | person | adult | mixed | not_applicable | lay | supporting | hero | the clones
P LIN | human | single | cloned | copy | person | adult | male | not_applicable | lay | protagonist | hero | Lincoln Six Echo
P JOR | human | single | cloned | copy | person | adult | female | not_applicable | lay | protagonist | hero | Jordan Two Delta
P TOM | human | single | natural | none | person | adult | male | independent | lay | antagonist | villain | Tom Lincoln
P MRC | human | organisation | natural | none | person | adult | male | corporation | lay | antagonist | villain | mercenaries
R SPO genetic_source_of CLO
R TOM shares_genome_with LIN
R LIN member_of CLO
R JOR member_of CLO
A1 | R c | MER intentional | create:cloning | - | CLO:created/not_applicable>none(0); SPO:source/agreed>none(0) | SPO>none(0) | produce | gain | achieved
A2 | R c | MER intentional | conceal | - | CLO:addressee/unaware>deceived(-); SPO:addressee/unaware>deceived(0) | - | cover_up | gain | achieved
A3 | S c | MER intentional | control | - | CLO:affected/unaware>captive(-) | SPO>none(0) | produce | gain | achieved
A4 | S c* | MER intentional | extract | - | CLO:affected/deceived>dies(-) | SPO>healed(+) | produce | gain | achieved
A5 | S c | LIN intentional | discover:circumstantial | - | LIN:affected/agreed>informed(±) | - | know | curiosity | achieved
A6 | S c | LIN,JOR intentional | free | - | LIN:affected/agreed>freed(+); JOR:affected/agreed>freed(+) | - | protect | self_preservation | achieved
A7 | S s | TOM intentional | control | MRC | LIN:affected/against_will>none(0) | TOM>none(0) | extend_life | personal_wellbeing | failed
A8 | S s | LIN intentional | damage | MRC | TOM:affected/unaware>dies(-) | LIN>spared(+) | protect | self_preservation | achieved
A9 | S s | LIN intentional | conceal | - | MRC:addressee/unaware>deceived(0) | LIN>spared(+) | protect | self_preservation | achieved
A10 | S c | MER intentional | damage | MRC | CLO:affected/unaware>spared(+) | - | cover_up | gain | prevented
A11 | S c | LIN,JOR intentional | damage | - | MER:affected/against_will>dies(-) | CLO>spared(+) | protect | compassion,redress | achieved
A12 | S c | LIN,JOR intentional | free | - | CLO:affected/agreed>freed,informed(+) | - | protect | compassion | achieved
```
Notes: surrogate use of female clones is folded into A4 (same agent, purpose, patients). A9 (Lincoln
passing as his sponsor) is coded because the impersonation exploits the shared genome.

### 6.2 The Boys from Brazil (1978), tt0077269: cloning + eugenics + nature/nurture
```coding tt0077269
F contemporary | clandestine | dramatic | extrapolated | both
P MEN | human | single | natural | none | person | adult | male | criminal | life_science | antagonist | villain | Josef Mengele
P KAM | human | organisation | natural | none | person | adult | male | criminal | lay | antagonist | villain | Kameradenwerk
P HIT | human | single | natural | none | person | adult | male | not_applicable | lay | background | not_applicable | Adolf Hitler (dead)
P BOY | human | population | cloned | copy | person | child | male | not_applicable | lay | supporting | neutral | the 94 boys
P FAT | human | population | natural | none | person | adult | male | government | lay | background | neutral | adoptive fathers
P LIE | human | single | natural | none | person | adult | male | independent | other_profession | protagonist | hero | Ezra Lieberman
P BOB | human | single | cloned | copy | person | child | male | not_applicable | lay | supporting | ambivalent | Bobby Wheelock
P KOH | human | single | natural | none | person | adult | male | independent | lay | supporting | hero | Barry Kohler
P DOG | animal | group | natural | none | sentient | adult | not_applicable | not_applicable | not_applicable | background | not_applicable | Dobermans
R HIT genetic_source_of BOY
R FAT rearing_parent_of BOY
R BOB member_of BOY
R MEN member_of KAM
A1 | R c | MEN intentional | create:cloning | - | BOY:created/not_applicable>none(0); HIT:source/incapable>none(0) | KAM>none(0) | revive | ideology | achieved
A2 | R c | MEN,KAM intentional | control | - | BOY:affected/incapable>none(0); FAT:addressee/deceived>deceived(0) | - | revive | ideology | achieved
A3 | S c* | KAM intentional | damage | - | FAT:affected/unaware>dies(-) | - | revive | ideology | partly
A4 | S s | KAM intentional | damage | - | KOH:affected/against_will>dies(-) | - | cover_up | ideology | achieved
A5 | S c | LIE intentional | discover:circumstantial | - | BOY:affected/unaware>identified(±) | - | identify | redress | achieved
A6 | S s | KAM intentional | obstruct | - | MEN:affected/against_will>excluded(-) | - | cover_up | self_preservation | achieved
A7 | S c | MEN intentional | damage | - | FAT:affected/against_will>dies(-); LIE:affected/against_will>harmed(-) | - | revive | ideology | achieved
A8 | S c | BOB intentional | damage | DOG | MEN:affected/against_will>dies(-) | - | fight | redress,cruelty | achieved
A9 | S c | LIE intentional | conceal | - | BOY:affected/unaware>spared(+) | BOY>spared(+) | protect | compassion | achieved
```
Notes: A2 (placing clones in Hitler-like families) and A3 (killing the fathers at 65) are
*environmental* interventions that serve a genetic purpose (`revive`). The model handles this without a
special category: the act is ordinary (`control`, `damage`), the purpose is genetic.

### 6.3 GATTACA (1997), tt0119177: eugenics, genetic discrimination
```coding tt0119177
F near_future | normalised | dramatic | extrapolated | environment_decides
P VIN | human | single | natural | disease_variant | person | adult | male | corporation | lay | protagonist | hero | Vincent Freeman
P PAR | human | group | natural | none | person | adult | mixed | not_applicable | lay | background | neutral | Vincent's parents
P ANT | human | single | selected | none | person | adult | male | government | other_profession | antagonist | ambivalent | Anton Freeman
P JER | human | single | selected | none | person | adult | male | independent | lay | supporting | hero | Jerome Eugene Morrow
P SOC | human | organisation | natural | none | person | adult | mixed | government | life_science | antagonist | villain | the genetic-screening system
P GAT | human | organisation | natural | none | person | adult | mixed | corporation | lay | background | neutral | Gattaca Aerospace
P LAM | human | single | natural | none | person | adult | male | corporation | life_science | supporting | hero | Dr. Lamar
R PAR genetic_parent_of VIN
R PAR genetic_parent_of ANT
R ANT member_of SOC
A1 | R c | PAR intentional | create:natural_reproduction | - | VIN:created/not_applicable>none(0) | - | reproduce | attachment | achieved
A2 | R c | SOC intentional | discover:molecular_test | - | VIN:affected/proxy>identified(-); PAR:addressee/not_applicable>informed(-) | - | identify | duty | achieved
A3 | R c | PAR intentional | create:selection | SOC | ANT:created/not_applicable>none(0) | ANT>none(0) | reproduce,enhance | attachment | achieved
A4 | R s | VIN intentional | care | - | ANT:affected/against_will>spared(+) | - | protect | attachment | achieved
A5 | S c | SOC,GAT intentional | classify | - | VIN:affected/against_will>excluded(-) | - | govern | not_stated | achieved
A6 | S c | VIN,JER intentional | conceal | - | GAT:addressee/unaware>deceived(0); JER:source/agreed>none(0) | VIN>included(+) | cover_up | status,gain | achieved
A7 | S c | ANT,SOC intentional | discover:molecular_test | - | VIN:affected/unaware>identified(-) | - | identify | duty | partly
A8 | S c | LAM intentional | discover:molecular_test | - | VIN:affected/unaware>identified(±) | - | identify | duty | achieved
A9 | S c | LAM intentional | conceal | - | GAT:addressee/unaware>deceived(0); VIN:affected/unaware>spared(+) | VIN>included(+) | protect | attachment,compassion | achieved
A10 | S c | JER intentional | damage | - | JER:affected/agreed>dies(-) | - | none | not_stated | achieved
```
Notes: A4 is the swimming contest. The model codes only the rescue (`care`); the **contest itself,
the film's demonstration that will beats genes, is not an action** (no patient changes). It is
captured by the `determinism` facet. A10, Jerome's suicide, has no motive leaf (despair): `not_stated`.

### 6.4 Lorenzo's Oil (1992), tt0104756: hereditary disease, no agent
```coding tt0104756
F contemporary | natural_only | dramatic | real | not_addressed
P MIC | human | single | natural | disease_variant | person | adult | female | independent | lay | protagonist | hero | Michaela Odone
P AUG | human | single | natural | none | person | adult | male | independent | lay | protagonist | hero | Augusto Odone
P LOR | human | single | natural | disease_variant | person | child | male | not_applicable | lay | protagonist | neutral | Lorenzo
P NIK | human | single | natural | none | person | adult | male | academia | life_science | supporting | ambivalent | Prof. Nikolais and doctors
P FOU | human | organisation | natural | none | person | adult | mixed | other | lay | supporting | ambivalent | ALD support group
P CHE | human | single | natural | none | person | adult | male | corporation | other_profession | supporting | hero | the British chemist
P BOYS | human | population | natural | disease_variant | person | child | male | not_applicable | lay | background | neutral | boys treated early
R MIC genetic_parent_of LOR
R AUG genetic_parent_of LOR
A1 | R c | MIC nonvolitional | transmit:natural_reproduction | - | LOR:affected/not_applicable>altered(-) | - | not_applicable | not_applicable | not_applicable
A2 | S c | none none | damage | - | LOR:affected/not_applicable>harmed(-) | - | not_applicable | not_applicable | not_applicable
A3 | S c | NIK intentional | discover:molecular_test | - | LOR:affected/proxy>identified(0); MIC:addressee/not_applicable>informed(-); AUG:addressee/not_applicable>informed(-) | - | identify | duty | achieved
A4 | S c | NIK intentional | reveal | - | MIC:addressee/not_applicable>informed(-) | - | identify | duty | achieved
A5 | S s | NIK,FOU intentional | obstruct | - | MIC:affected/against_will>none(0); AUG:affected/against_will>none(0) | LOR>none(0) | protect | duty | failed
A6 | S c | MIC,AUG intentional | treat | CHE | LOR:affected/proxy>healed,harmed(±) | - | heal | attachment | partly
A7 | S s | MIC,AUG intentional | treat | - | BOYS:affected/proxy>spared(+) | - | heal | compassion | achieved
```
Notes: the inheritance (A1, mother as non-volitional cause) and disease onset (A2, no agent) code
cleanly. A4 carries the mother's guilt (her outcome is `informed`, welfare −). A5 is the weakest
code: the film's medical caution is not obstruction by intent. See open question 4.

### 6.5 The Bad Seed (1956), tt0048977: nature vs nurture
```coding tt0048977
F contemporary | natural_only | dramatic | impossible | genes_decide
P RHO | human | single | natural | trait_variant | person | child | female | not_applicable | lay | antagonist | villain | Rhoda Penmark
P CHR | human | single | natural | trait_variant | person | adult | female | not_applicable | lay | protagonist | hero | Christine Penmark
P DEN | human | single | natural | trait_variant | person | adult | female | criminal | lay | background | villain | Bessie Denker (absent)
P BRA | human | single | natural | none | person | adult | male | independent | other_profession | supporting | neutral | Richard Bravo
P CLA | human | single | natural | none | person | child | male | not_applicable | lay | background | neutral | Claude Daigle
P LER | human | single | natural | none | person | adult | male | other | lay | supporting | ambivalent | Leroy
P NEI | human | single | natural | none | person | adult | female | not_applicable | lay | background | neutral | old neighbour
R DEN genetic_parent_of CHR
R BRA rearing_parent_of CHR
R CHR genetic_parent_of RHO
A1 | R c | DEN nonvolitional | transmit:natural_reproduction | - | CHR:affected/not_applicable>altered(-) | - | not_applicable | not_applicable | not_applicable
A2 | R c | BRA intentional | conceal | - | CHR:addressee/unaware>deceived(0) | CHR>spared(+) | protect | attachment | achieved
A3 | R c | CHR nonvolitional | transmit:natural_reproduction | - | RHO:affected/not_applicable>altered(-) | - | not_applicable | not_applicable | not_applicable
A4 | R s | RHO intentional | damage | - | NEI:affected/unaware>dies(-) | - | fight | gain | achieved
A5 | S c | RHO intentional | damage | - | CLA:affected/against_will>dies(-) | - | fight | gain | achieved
A6 | S c | BRA intentional | reveal | - | CHR:addressee/not_applicable>informed(-) | - | identify | attachment | achieved
A7 | S c | RHO intentional | damage | - | LER:affected/against_will>dies(-) | - | cover_up | self_preservation | achieved
A8 | S c | CHR intentional | damage | - | RHO:affected/unaware>harmed(-) | - | protect,shape_heredity | duty | failed
A9 | S s | CHR intentional | damage | - | CHR:affected/agreed>harmed(-) | - | none | not_stated | failed
A10 | S c | none none | damage | - | RHO:affected/not_applicable>dies(-) | - | not_applicable | not_applicable | not_applicable
```
Notes: Rhoda's killings pass the thread filter by U1(b): the story presents them as the effect of her
inheritance. A8's purpose includes `shape_heredity` (ending the line), an interpretive call. A10,
death by lightning, is an agentless process; the "Production Code ending" is invisible to the model.

### 6.6 28 Days Later (2002), tt0289043: pathogen, zombies
```coding tt0289043
F contemporary | clandestine | dramatic | impossible | not_addressed
P SCI | human | organisation | natural | none | person | adult | mixed | unknown | life_science | background | neutral | lab scientists
P CHI | animal | population | natural | none | sentient | adult | mixed | not_applicable | not_applicable | background | not_applicable | chimpanzees
P VIR | microbe | population | not_shown | none | non_sentient | not_applicable | not_applicable | not_applicable | not_applicable | antagonist | not_applicable | Rage virus
P ACT | human | group | natural | none | person | adult | mixed | other | lay | background | ambivalent | animal-rights activists
P BRI | human | population | natural | none | person | mixed | mixed | not_applicable | lay | background | neutral | people of Britain
P INF | human | population | natural | none | contested | mixed | mixed | not_applicable | lay | antagonist | not_applicable | the infected
P JIM | human | single | natural | none | person | adult | male | not_applicable | lay | protagonist | hero | Jim
P SEL | human | group | natural | none | person | mixed | female | not_applicable | lay | protagonist | hero | Selena and Hannah
P SOL | human | organisation | natural | none | person | adult | male | military | lay | antagonist | villain | Major West's soldiers
A1 | R c | SCI intentional | transmit:contagion | - | CHI:affected/incapable>altered,captive(-) | - | not_stated | not_stated | not_shown
A2 | S c | SCI intentional | reveal | - | ACT:addressee/not_applicable>informed(0) | - | protect | duty | failed
A3 | S c | ACT intentional | free | - | CHI:affected/incapable>freed(+) | - | protect | compassion | achieved
A4 | S c | ACT accidental | transmit:contagion | CHI | ACT:affected/not_applicable>altered(-) | - | not_applicable | not_applicable | not_applicable
A5 | S c* | VIR nonvolitional | transmit:contagion | INF | BRI:affected/not_applicable>altered,dies(-) | - | not_applicable | not_applicable | not_applicable
A6 | S s | SOL intentional | control | - | SEL:affected/against_will>captive(-) | - | reproduce | self_preservation,drive | failed
A7 | S s | JIM intentional | damage | INF | SOL:affected/against_will>dies(-) | SEL>freed(+) | protect | attachment | achieved
A8 | S c | none none | damage | - | INF:affected/not_applicable>dies(-) | - | not_applicable | not_applicable | not_applicable
```
Notes: A2 + aim `failed` is the "warning ignored" beat, with no special category. A6–A7 (the soldiers)
fail U1 strictly: they are consequences of social collapse, not of the virus as genetic. They are kept
here, `secondary`, to show what the filter removes. With U1 applied, the film has 6 actions, which
matches its "genetics plays a minor role" summary. The virus's origin is `not_shown`: the model
records the gap and does not invent a creation act.

### 6.7 Splice (2009), tt1017460: hybrid, created creature
```coding tt1017460
F contemporary | clandestine | dramatic | impossible | not_addressed
P CLI | human | single | natural | none | person | adult | male | corporation | life_science | protagonist | ambivalent | Clive Nicoli
P ELS | human | single | natural | none | person | adult | female | corporation | life_science | protagonist | ambivalent | Elsa Kast
P NER | human | organisation | natural | none | person | adult | mixed | corporation | lay | antagonist | villain | N.E.R.D. / Newstead
P FG | hybrid | group | engineered | mixed_genome | sentient | adult | mixed | not_applicable | not_applicable | background | not_applicable | Fred and Ginger
P DRE | hybrid | single | engineered | mixed_genome | contested | child | female | not_applicable | not_applicable | antagonist | ambivalent | Dren
P VIC | human | group | natural | none | person | adult | male | corporation | lay | background | neutral | Barlow and Gavin
P FET | hybrid | single | natural | mixed_genome | contested | unborn | not_applicable | not_applicable | not_applicable | background | not_applicable | Elsa's unborn child
R ELS genetic_source_of DRE
R ELS rearing_parent_of DRE
R DRE genetic_parent_of FET
A1 | S c | CLI,ELS intentional | create:engineering | - | FG:created/not_applicable>none(0) | NER>none(0) | produce,heal | curiosity,status | achieved
A2 | S c | CLI,ELS intentional | create:engineering | - | DRE:created/not_applicable>none(0); ELS:source/agreed>none(0) | - | know,reproduce | curiosity,status,attachment | achieved
A3 | S c | ELS intentional | conceal | - | CLI:addressee/unaware>deceived(0) | - | cover_up | attachment | achieved
A4 | S c | CLI,ELS intentional | control | - | DRE:affected/incapable>captive(-) | - | cover_up | status | achieved
A5 | S c | ELS intentional | care | - | DRE:affected/incapable>included(+) | - | protect | attachment | partly
A6 | S c | none none | modify:spontaneous | - | FG:affected/not_applicable>altered(0) | - | not_applicable | not_applicable | not_applicable
A7 | S c | FG intentional | damage | - | FG:affected/not_applicable>dies(-) | - | not_applicable | drive | not_applicable
A8 | S c | ELS intentional | damage | - | DRE:affected/against_will>harmed(-) | - | govern | not_stated | achieved
A9 | S c | none none | modify:spontaneous | - | DRE:affected/not_applicable>altered(±) | - | not_applicable | not_applicable | not_applicable
A10 | S c | DRE intentional | damage | - | CLI:affected/against_will>dies(-); VIC:affected/against_will>dies(-) | - | fight | drive,redress | achieved
A11 | S c | DRE intentional | create:natural_reproduction | - | FET:created/not_applicable>none(0); ELS:affected/against_will>harmed,reproduces(-) | - | reproduce | drive | achieved
A12 | S c | NER intentional | control | - | ELS:affected/coerced>reproduces,captive(-); FET:affected/incapable>captive(-) | NER>none(0) | produce | gain | achieved
```
Notes: the company's ban, Elsa's killing of Dren and Clive's sex with Dren were dropped to stay at 12
(U11). The sex scene has no act leaf: consensual sex is not an act on the genetic thread unless it
conceives (A11). Dren comes out as a created victim-victimiser (patient in A4, A8; agent in A10, A11).

### 6.8 Conviction (2010), tt1244754: forensics
```coding tt1244754
F past | normalised | dramatic | real | not_addressed
P KEN | human | single | natural | none | person | adult | male | not_applicable | lay | protagonist | hero | Kenny Waters
P BET | human | single | natural | none | person | adult | female | independent | other_profession | protagonist | hero | Betty Anne Waters
P POL | human | organisation | natural | none | person | adult | female | government | other_profession | antagonist | villain | police (Nancy Taylor)
P PRO | human | organisation | natural | none | person | adult | female | government | other_profession | antagonist | villain | prosecutor
P INN | human | organisation | natural | none | person | adult | male | other | other_profession | supporting | hero | Innocence Project (Barry Scheck)
P CRT | human | organisation | natural | none | person | adult | mixed | government | other_profession | background | neutral | the courts and jury
A1 | R c | POL intentional | discover:molecular_test | - | KEN:affected/against_will>identified(-) | - | identify | duty | partly
A2 | R c | POL intentional | conceal | - | CRT:addressee/unaware>deceived(0) | - | identify | not_stated | achieved
A3 | R c | POL,CRT intentional | control | - | KEN:affected/against_will>captive(-) | - | govern | duty | achieved
A4 | S c | BET intentional | discover:molecular_test | INN | KEN:affected/agreed>identified(+) | KEN>none(0) | identify | attachment,redress | achieved
A5 | S s | PRO intentional | obstruct | - | BET:affected/against_will>none(0); KEN:affected/against_will>captive(-) | - | govern | status | failed
A6 | S c | BET intentional | free | INN | KEN:affected/agreed>freed,included(+) | - | protect | attachment | achieved
```
Notes: the blood-group test (A1) and the DNA test (A4) are the same act and means with opposite
welfare. The two tests turn the story into a mirror pair, which a sequence alignment will detect.
A2 (coerced witnesses) is a falsification of evidence. It is coded `conceal`, but the fact it hides
is not genetic; it passes U1(c) only as part of what the DNA test undoes.

### 6.9 Twins (1988), tt0096320: comedy
```coding tt0096320
F contemporary | clandestine | comic | impossible | both
P SCI | human | organisation | natural | none | person | adult | male | unknown | life_science | supporting | ambivalent | the experiment's scientists
P WER | human | single | natural | none | person | adult | male | unknown | life_science | supporting | hero | Prof. Werner
P TRA | human | single | natural | none | person | adult | male | unknown | life_science | supporting | villain | Dr. Mitchell Traven
P MAB | human | single | natural | none | person | adult | female | independent | lay | supporting | hero | Mary Ann Benedict
P DON | human | group | natural | trait_variant | person | adult | male | not_applicable | lay | background | neutral | the selected donors
P JUL | human | single | selected | copy | person | adult | male | not_applicable | lay | protagonist | hero | Julius Benedict
P VIN | human | single | selected | copy | person | adult | male | criminal | lay | protagonist | hero | Vincent Benedict
P KID | human | group | natural | copy | person | unborn | mixed | not_applicable | lay | background | not_applicable | the twins' own twins
R WER member_of SCI
R TRA member_of SCI
R MAB genetic_parent_of JUL
R MAB genetic_parent_of VIN
R DON genetic_source_of JUL
R JUL shares_genome_with VIN
R WER rearing_parent_of JUL
A1 | R c | SCI intentional | create:selection+assisted_reproduction | - | JUL:created/not_applicable>none(0); VIN:created/not_applicable>none(0); MAB:affected/agreed>reproduces(0); DON:source/agreed>none(0) | - | enhance,know | curiosity | partly
A2 | R c | none none | modify:spontaneous | - | VIN:affected/not_applicable>altered(-); JUL:affected/not_applicable>altered(+) | - | not_applicable | not_applicable | not_applicable
A3 | R c | SCI intentional | conceal | - | MAB:addressee/unaware>deceived,childless(-) | - | cover_up | not_stated | achieved
A4 | R c | SCI intentional | reject | - | VIN:affected/incapable>excluded(-) | - | none | not_stated | achieved
A5 | R c | WER intentional | care | - | JUL:affected/incapable>included(+) | - | enhance | curiosity,attachment | achieved
A6 | S c | WER intentional | reveal | - | JUL:addressee/not_applicable>informed(+) | - | identify | attachment | achieved
A7 | S c | JUL intentional | care | - | VIN:affected/agreed>included(+) | - | protect | attachment | achieved
A8 | S s | TRA intentional | classify | - | VIN:affected/against_will>excluded(-) | - | none | not_stated | achieved
A9 | S s | MAB intentional | reject | - | JUL:affected/against_will>excluded(-); VIN:affected/against_will>excluded(-) | - | protect | self_preservation | achieved
A10 | S c | MAB intentional | care | - | JUL:affected/agreed>included(+); VIN:affected/agreed>included(+) | MAB>included(+) | none | attachment | achieved
A11 | S s | JUL,VIN intentional | create:natural_reproduction | - | KID:created/not_applicable>none(0) | - | reproduce | attachment | achieved
```
Notes: the fuel-injector caper is entirely off the thread (U1), which is right: the coding is the
genetics of a comedy, not its plot. A2 (the zygote split "depositing all defects in Vincent") is
biologically impossible, but the model codes it as the story frames it, as a spontaneous genome
change with opposite welfare. A11 codes the final joke (each twin has twins) as natural reproduction;
the hint that twinning is inherited is not coded.

### 6.10 Teenage Mutant Ninja Turtles: Mutant Mayhem (2023), tt8589698: children's animation
```coding tt8589698
F contemporary | clandestine | comic | impossible | not_addressed
P STO | human | single | natural | none | person | adult | male | independent | life_science | background | ambivalent | Baxter Stockman
P TCR | human | organisation | natural | none | person | adult | female | corporation | life_science | antagonist | villain | TCRI (Cynthia Utrom)
P SFY | animal | single | natural | none | person | adult | male | not_applicable | not_applicable | antagonist | villain | Superfly
P GAN | animal | group | natural | none | person | adult | male | not_applicable | not_applicable | supporting | ambivalent | Superfly's mutant gang
P TUR | animal | group | natural | none | person | child | male | not_applicable | not_applicable | protagonist | hero | the four turtles
P SPL | animal | single | natural | none | person | adult | male | not_applicable | not_applicable | supporting | hero | Splinter
P APR | human | single | natural | none | person | child | female | not_applicable | lay | supporting | hero | April O'Neil
P NYC | human | population | natural | none | person | mixed | mixed | not_applicable | lay | background | neutral | New Yorkers
P ANI | animal | population | natural | none | sentient | mixed | mixed | not_applicable | not_applicable | background | not_applicable | all animals on Earth
R STO rearing_parent_of SFY
R SPL rearing_parent_of TUR
A1 | R c | STO intentional | modify:mutagenesis | - | SFY:affected/incapable>altered(+); GAN:affected/incapable>altered(+) | STO>none(0) | reproduce | attachment | achieved
A2 | R c | TCR intentional | damage | - | STO:affected/against_will>dies(-) | - | govern | not_stated | achieved
A3 | R c | TCR accidental | modify:mutagenesis | - | TUR:affected/not_applicable>altered(+); SPL:affected/not_applicable>altered(+) | - | not_applicable | not_applicable | not_applicable
A4 | R c | SPL intentional | care | - | TUR:affected/incapable>included(+) | - | protect | attachment | achieved
A5 | S c | SFY intentional | modify:mutagenesis | GAN | ANI:affected/unaware>spared(+) | GAN>none(0) | govern | redress | prevented
A6 | S c | TCR intentional | control | - | TUR:affected/against_will>captive(-) | - | fight | not_stated | partly
A7 | S c | TCR intentional | extract | - | TUR:affected/against_will>harmed(-) | - | fight | not_stated | partly
A8 | S c | APR,SPL intentional | free | - | TUR:affected/agreed>freed(+) | - | protect | attachment | achieved
A9 | S s | SFY accidental | modify:mutagenesis | - | SFY:affected/not_applicable>altered(±) | - | not_applicable | not_applicable | not_applicable
A10 | S c | APR intentional | reveal | - | NYC:addressee/not_applicable>informed(+); TUR:affected/agreed>identified(+) | TUR>included(+) | protect | compassion | achieved
A11 | S c | TUR,NYC intentional | modify:mutagenesis | - | SFY:affected/against_will>altered(-) | NYC>spared(+) | protect | compassion | achieved
A12 | S c | NYC intentional | care | - | TUR:affected/agreed>included(+); GAN:affected/agreed>included(+) | - | none | compassion | achieved
```
Notes: Stockman's "family" makes `reproduce` the purpose and `attachment` the motive. That fits, and
the coding sets him apart from the corporate villain, which is what the film does. The turtles'
origin is an `accidental` action by TCRI (U6-iii), not a natural event. A10 reveals the turtles' mutant
identity and benign nature. It is borderline under U10 (the fact revealed is partly moral), so it is
kept because the identity revealed is genetic. Superfly is a created victim-victimiser (altered, later
reverted and held captive in the post-credits scene, not coded).

### 6.11 Jurassic Park (1993), tt0107290: de-extinction, creature
```coding tt0107290
F contemporary | clandestine | dramatic | impossible | not_addressed
P HAM | human | single | natural | none | person | adult | male | corporation | lay | supporting | ambivalent | John Hammond
P ING | human | organisation | natural | none | person | adult | mixed | corporation | life_science | background | ambivalent | InGen geneticists (Henry Wu)
P DIN | animal | population | cloned | mixed_genome | sentient | mixed | female | not_applicable | not_applicable | antagonist | not_applicable | the dinosaurs
P SRC | animal | population | natural | none | non_sentient | not_applicable | not_applicable | not_applicable | not_applicable | background | not_applicable | amber mosquitoes and frogs
P EMB | material | group | cloned | mixed_genome | non_sentient | unborn | not_applicable | not_applicable | not_applicable | background | not_applicable | frozen embryos
P NED | human | single | natural | none | person | adult | male | corporation | other_profession | antagonist | villain | Dennis Nedry
P BIO | human | organisation | natural | none | person | adult | male | corporation | lay | antagonist | villain | Biosyn (Dodgson)
P MAL | human | single | natural | none | person | adult | male | academia | other_profession | supporting | hero | Ian Malcolm
P GRA | human | single | natural | none | person | adult | male | academia | life_science | protagonist | hero | Alan Grant
P KID | human | group | natural | none | person | child | mixed | not_applicable | lay | supporting | hero | Lex and Tim
P VIS | human | group | natural | none | person | adult | mixed | corporation | lay | background | neutral | staff and visitors killed
R SRC genetic_source_of DIN
R NED member_of ING
A1 | R c | HAM,ING intentional | create:cloning+engineering | - | DIN:created/not_applicable>none(0); SRC:source/incapable>none(0) | - | produce,revive | gain,status | achieved
A2 | R c | ING intentional | prevent | - | DIN:affected/incapable>childless(0) | - | protect | duty | failed
A3 | R c | HAM intentional | control | - | DIN:affected/incapable>captive(-) | - | produce | gain,status | partly
A4 | S c | MAL intentional | reveal | - | HAM:addressee/not_applicable>informed(0) | - | protect | duty | failed
A5 | S c | NED intentional | control | BIO | EMB:affected/not_applicable>none(0) | BIO>none(0) | produce | gain | failed
A6 | S c | NED accidental | free | - | DIN:affected/not_applicable>freed(+) | - | not_applicable | not_applicable | not_applicable
A7 | S c* | DIN intentional | damage | - | VIS:affected/against_will>dies(-); NED:affected/against_will>dies(-); KID:affected/against_will>harmed(-) | - | not_applicable | drive | not_applicable
A8 | S c | none none | modify:spontaneous | - | DIN:affected/not_applicable>altered,reproduces(+) | - | not_applicable | not_applicable | not_applicable
A9 | S c | GRA intentional | care | - | KID:affected/agreed>spared(+) | - | protect | compassion | achieved
A10 | S c | HAM,GRA intentional | reject | - | DIN:affected/incapable>excluded(0) | - | protect | duty | achieved
```
Notes: A2 (all-female dinosaurs) fails because of A8 (frog DNA, sex change): the "life finds a
way" beat is a failed `prevent` followed by a spontaneous `modify`. A4 + `failed` is Malcolm's
ignored warning. A10, renouncing the project, is coded `reject` of the creatures; see open question 3.

### 6.12 Okja (2017), tt3967856: GMO, corporation, satire
```coding tt3967856
F contemporary | clandestine | satirical | extrapolated | not_addressed
P MIR | human | organisation | natural | none | person | adult | female | corporation | lay | antagonist | villain | Mirando Corporation (Lucy and Nancy)
P WIL | human | single | natural | none | person | adult | male | corporation | life_science | antagonist | villain | Johnny Wilcox
P OKJ | animal | single | engineered | none | person | adult | female | not_applicable | not_applicable | protagonist | hero | Okja
P PIG | animal | population | engineered | none | sentient | adult | mixed | not_applicable | not_applicable | background | not_applicable | the super pigs
P MIJ | human | single | natural | none | person | child | female | not_applicable | lay | protagonist | hero | Mija (and grandfather)
P ALF | human | group | natural | none | person | adult | mixed | other | lay | supporting | ambivalent | Animal Liberation Front
P PUB | human | population | natural | none | person | mixed | mixed | not_applicable | lay | background | neutral | the public
R MIJ rearing_parent_of OKJ
R OKJ member_of PIG
R WIL member_of MIR
A1 | R c | MIR intentional | create:engineering | - | PIG:created/not_applicable>none(0) | - | produce | gain | achieved
A2 | R c | MIR intentional | conceal | - | PUB:addressee/unaware>deceived(0) | - | cover_up | gain,status | achieved
A3 | R c | MIJ intentional | care | - | OKJ:affected/incapable>included(+) | - | none | attachment | achieved
A4 | S c | MIR,WIL intentional | control | - | OKJ:affected/incapable>captive(-); MIJ:affected/against_will>excluded(-) | - | produce | gain,status | achieved
A5 | S c | ALF intentional | conceal | - | MIJ:addressee/unaware>deceived(-) | - | protect | compassion,ideology | achieved
A6 | S c | ALF intentional | control | - | OKJ:affected/incapable>captive(-) | PIG>none(0) | protect | compassion,ideology | achieved
A7 | S c | WIL intentional | create:natural_reproduction | MIR | OKJ:affected/incapable>harmed(-) | - | produce | status | achieved
A8 | S c | WIL intentional | extract | MIR | OKJ:affected/incapable>harmed(-) | - | produce | status | achieved
A9 | S c | ALF intentional | reveal | - | MIR:affected/against_will>identified(-); PUB:addressee/not_applicable>informed(0) | - | protect | compassion | partly
A10 | S c* | MIR intentional | damage | - | PIG:affected/incapable>dies(-) | - | produce | gain | achieved
A11 | S c | MIJ intentional | free | - | OKJ:affected/incapable>freed,spared(+) | - | protect | attachment,compassion | achieved
```
Notes: A7 is a forced mating. Coded `create` with no `created` patient, because the offspring is never
shown. The rule "a create action must have a created patient" needs a sentinel product (`unseen`)
or should allow none: open question 6. The ALF's double role (protects animals in general, harms
Okja and deceives Mija) shows clearly as purpose `protect` with patients who lose.

### 6.13 My Sister's Keeper (2009), tt1078588: saviour sibling, designed child
```coding tt1078588
F contemporary | normalised | dramatic | real | not_addressed
P SAR | human | group | natural | none | person | adult | mixed | not_applicable | lay | protagonist | ambivalent | Sara and Brian Fitzgerald
P KAT | human | single | natural | none | person | child | female | not_applicable | lay | protagonist | hero | Kate
P ANN | human | single | selected | none | person | child | female | not_applicable | lay | protagonist | hero | Anna
P CLN | human | organisation | natural | none | person | adult | mixed | medical | life_science | background | neutral | fertility clinic and doctors
P CAM | human | single | natural | none | person | adult | male | independent | other_profession | supporting | hero | Campbell Alexander
P CRT | human | organisation | natural | none | person | adult | mixed | government | other_profession | background | neutral | the court
R SAR genetic_parent_of ANN
R SAR genetic_parent_of KAT
A1 | R s | none none | damage | - | KAT:affected/not_applicable>harmed(-) | - | not_applicable | not_applicable | not_applicable
A2 | R c | SAR intentional | create:assisted_reproduction+selection | CLN | ANN:created/not_applicable>none(0) | KAT>none(0) | heal | attachment | achieved
A3 | R c* | SAR intentional | extract | CLN | ANN:affected/proxy>harmed(-) | KAT>healed(±) | heal | attachment | partly
A4 | S c | SAR intentional | extract | CLN | ANN:affected/against_will>spared(+) | KAT>none(0) | heal | attachment | prevented
A5 | S c | ANN,KAT intentional | obstruct | CAM | SAR:affected/against_will>excluded(-) | KAT>none(±) | protect | attachment,compassion | achieved
A6 | S c | CRT intentional | free | - | ANN:affected/agreed>freed(+) | - | protect | duty | achieved
A7 | S c | none none | damage | - | KAT:affected/not_applicable>dies(±) | - | not_applicable | not_applicable | not_applicable
```
Notes: the computed proxy flag catches the film's ethical core: in A3 the proxy (the parents) is also
the agent, acting for a beneficiary (Kate). Jesse's revelation in court (Kate's wish) fails U10 because
the fact is not genetic, and is left out; the resolution still codes as A5–A6. Kate's death is welfare
`±` because the story presents it as chosen and peaceful: welfare by the patient's interests as shown.

### 6.14 The Fly (1986), tt0091064: accident, self-experiment, hybrid
```coding tt0091064
F contemporary | clandestine | dramatic | impossible | not_addressed
P SET | human | single | natural | none | person | adult | male | independent | life_science | protagonist | ambivalent | Seth Brundle
P RON | human | single | natural | none | person | adult | female | corporation | other_profession | protagonist | hero | Veronica Quaife
P FLY | animal | single | natural | none | non_sentient | adult | not_applicable | not_applicable | not_applicable | background | not_applicable | the housefly
P BAB | animal | single | natural | none | sentient | adult | not_applicable | not_applicable | not_applicable | background | not_applicable | baboon
P FET | human | single | natural | none | contested | unborn | not_applicable | not_applicable | not_applicable | background | not_applicable | Ronnie's unborn child
R SET genetic_parent_of FET
R RON genetic_parent_of FET
A1 | S s | SET intentional | damage | - | BAB:affected/incapable>dies(-) | - | know | curiosity | failed
A2 | S c | SET accidental | modify:mutagenesis | - | SET:affected/unaware>altered,harmed(±); FLY:affected/not_applicable>dies(0) | - | not_applicable | not_applicable | not_applicable
A3 | S c | SET intentional | discover:molecular_test | - | SET:affected/agreed>informed(-) | - | know | self_preservation | achieved
A4 | S c | RON intentional | discover:circumstantial | - | FET:affected/not_applicable>identified(0); RON:addressee/not_applicable>informed(-) | - | identify | self_preservation | partly
A5 | I c | SET nonvolitional | transmit:natural_reproduction | - | FET:affected/not_applicable>altered(-) | - | not_applicable | not_applicable | not_applicable
A6 | S c | RON intentional | prevent | - | FET:affected/incapable>spared(0) | - | shape_heredity | self_preservation | prevented
A7 | S c | SET intentional | control | - | RON:affected/against_will>captive(-) | FET>spared(0) | reproduce | attachment | partly
A8 | S c | SET intentional | modify:mutagenesis | - | SET:affected/agreed>altered,harmed(-); RON:affected/against_will>spared(+); FET:affected/incapable>spared(+) | - | heal | self_preservation | failed
A9 | S c | RON intentional | damage | - | SET:affected/agreed>dies(±) | - | heal | compassion | achieved
```
Notes: the fly gets into the telepod (A2) is the test case for `accidental`. Seth teleporting himself is
not coded, because it is not genetic; its unintended genetic effect is. The gradual transformation is
the outcome of A2, not new actions (U6). A5 is Ronnie's maggot nightmare, `imagined`. A9, the mercy
killing, gets consent `agreed` (Seth guides the gun) and purpose `heal` (relieve suffering).

### 6.15 Where Are My Children? (1916), tt0007558: eugenics, didactic
```coding tt0007558
F contemporary | exceptional | didactic | real | genes_decide
P WAL | human | single | natural | none | person | adult | male | government | other_profession | protagonist | hero | Richard Walton
P HOM | human | single | natural | none | person | adult | male | medical | life_science | supporting | hero | Dr. Homer
P EDI | human | single | natural | none | person | adult | female | not_applicable | lay | protagonist | ambivalent | Edith Walton
P FRI | human | group | natural | none | person | adult | female | not_applicable | lay | background | villain | Edith's society friends
P MAL | human | single | natural | none | person | adult | male | criminal | life_science | antagonist | villain | Dr. Malfit
P POO | human | population | natural | none | person | mixed | mixed | not_applicable | lay | background | neutral | poor families
P UNB | human | population | natural | none | contested | unborn | mixed | not_applicable | not_applicable | background | not_applicable | the unborn children
P LIL | human | single | natural | none | person | child | female | not_applicable | lay | supporting | hero | Lillian, the maid's daughter
P ROG | human | single | natural | none | person | adult | male | not_applicable | lay | antagonist | villain | Roger, Edith's brother
A1 | S c | WAL intentional | control | - | HOM:affected/against_will>none(0) | - | govern | duty | not_shown
A2 | R c | HOM intentional | prevent | - | POO:affected/agreed>childless(+) | - | shape_heredity,heal | compassion,ideology | not_shown
A3 | R c* | EDI,FRI intentional | prevent | MAL | UNB:affected/incapable>dies(-); EDI:affected/agreed>childless(-) | - | none | personal_wellbeing | achieved
A4 | S s | ROG intentional | create:natural_reproduction | - | LIL:affected/deceived>reproduces(-) | - | none | drive | achieved
A5 | S c | MAL intentional | prevent | - | LIL:affected/coerced>dies(-) | - | none | gain | achieved
A6 | S c | WAL intentional | control | - | MAL:affected/against_will>captive(-) | - | govern | duty | achieved
A7 | S c | WAL intentional | discover:circumstantial | - | EDI:affected/unaware>identified(-) | - | identify | duty | achieved
A8 | S c | WAL intentional | reject | - | FRI:affected/against_will>excluded(-); EDI:affected/against_will>excluded(-) | - | none | redress | achieved
```
Notes: this is the hardest test. The film's eugenics is mostly argued, in Homer's testimony and in
cast labels ("the eugenic husband"), and arguments are not actions (U10). The coding captures the
reproduction-control plot (`prevent`, 3 times), but the eugenic *thesis* only through the
`determinism` facet and the existing evaluation. A7 is a `discover` of a non-genetic fact (the
ledger). It passes U1(a) only because the abortions are reproduction acts. A4's welfare and consent
reflect the film's framing of seduction.

### 6.16 Orphan Black (2013–2017, series), tt2234222: cloning arc at series level
```coding tt2234222
F contemporary | clandestine | dramatic | extrapolated | both
P NEO | human | organisation | natural | none | person | adult | mixed | corporation | life_science | antagonist | villain | Neolution / Dyad Institute
P DUN | human | group | natural | none | person | adult | mixed | academia | life_science | supporting | ambivalent | Ethan and Susan Duncan
P LED | human | population | cloned | copy | person | adult | female | not_applicable | lay | protagonist | hero | the Leda clones
P SAR | human | single | cloned | copy | person | adult | female | criminal | lay | protagonist | hero | Sarah Manning
P COS | human | single | cloned | copy | person | adult | female | academia | life_science | protagonist | hero | Cosima Niehaus
P ORI | human | single | natural | trait_variant | person | adult | female | not_applicable | lay | background | neutral | Kendall Malone (original)
P PRO | human | organisation | natural | none | person | adult | mixed | religious | lay | antagonist | villain | Proletheans
P KIR | human | single | natural | trait_variant | person | child | female | not_applicable | lay | supporting | hero | Kira
R ORI genetic_source_of LED
R SAR member_of LED
R COS member_of LED
R SAR genetic_parent_of KIR
R DUN member_of NEO
A1 | R c | DUN intentional | create:cloning+engineering | NEO | LED:created/not_applicable>harmed(-); ORI:source/unaware>none(0) | NEO>none(0) | know,shape_heredity | curiosity,ideology | achieved
A2 | R c | DUN intentional | prevent | NEO | LED:affected/incapable>childless(-) | - | govern | ideology | partly
A3 | R c | NEO intentional | control | - | LED:affected/unaware>captive(-) | - | know,produce | gain,ideology | achieved
A4 | R c | NEO intentional | conceal | - | LED:addressee/unaware>deceived(-) | - | cover_up | gain | achieved
A5 | R c | SAR intentional | create:natural_reproduction | - | KIR:created/not_applicable>none(0) | - | none | not_stated | achieved
A6 | S c | SAR intentional | discover:circumstantial | - | SAR:affected/agreed>informed(±) | - | identify | self_preservation | achieved
A7 | S c* | PRO intentional | damage | - | LED:affected/against_will>dies(-) | - | fight | ideology | partly
A8 | S c | COS intentional | discover:molecular_test | - | LED:affected/agreed>identified(-); COS:addressee/not_applicable>informed(-) | - | know | curiosity,attachment | achieved
A9 | S c | NEO intentional | extract | - | SAR:affected/against_will>spared(+); KIR:affected/against_will>spared(+) | - | know | ideology | failed
A10 | S c | COS intentional | modify:engineering | KIR | LED:affected/agreed>healed(+); KIR:source/proxy>none(0) | - | heal | attachment | achieved
A11 | S c | LED intentional | damage | - | NEO:affected/against_will>dies,excluded(-) | - | protect | self_preservation,redress | achieved
A12 | S c | LED intentional | free | - | LED:affected/agreed>freed(+) | - | protect | self_preservation | achieved
```
Notes: five seasons fit into 12 core actions at arc level (U11). This works for this corpus's series,
but it loses the Castor and Helena arcs. Built-in disease is an outcome of creation (A1, `harmed`) by
U6, not a separate action. Sarah's natural fertility despite engineered sterility appears as `partly`
on A2 plus A5.

### 6.17 What the tests taught (changes made between draft 0 and this version)

| Problem met | Work | Fix |
|---|---|---|
| "deploy a creature / pathogen" leaf duplicated the act it caused | Boys from Brazil, Jim releasing an infected soldier | dropped; causers are agents, executors go in `instrument` (U7) |
| killing, destroying and dying of disease or lightning had no common leaf | Bad Seed, 28 Days Later, My Sister's Keeper | `kill` → `damage`, defined for any agency, including `none` |
| inheritance and infection were two near-identical leaves | Lorenzo, 28 Days Later | merged as `transmit`; `means` separates them (natural_reproduction vs contagion) |
| a revelation has two patients | Lorenzo, Gattaca, TMNT | patient roles `addressee` and outcome `identified` vs `informed` |
| "discovering you are a clone" is not a test | The Island, Orphan Black | `test` → `discover`, reflexive allowed; means `circumstantial` |
| unintended genetic effects had nowhere to go | The Fly, TMNT, Jurassic Park | agency leaf `accidental` + rule U6-iii |
| non-genetic acts that settle the story (exoneration, freeing) | Conviction, Island | thread rule U1(c); leaf `free` split from `care` |
| institutions blocking others (bans, prosecutors, cautious doctors) | Splice, Conviction, Lorenzo | leaf `obstruct` |
| motives missing: general benevolence; animal urges | The Island, 28DL, Jurassic Park | added `compassion` and `drive`; `family` merged into `attachment`; `wealth` → `gain` |
| purpose of a sorting system (in-valids) and of domination plots were different leaves | Gattaca, TMNT | merged as `govern` |
| outcomes missing: a threat averted; pregnancy; loss of fertility | Boys from Brazil, Splice, Where Are My Children | `spared`, `reproduces`, `childless` |
| purpose of acts that are their own end (an abortion for convenience) | Where Are My Children | purpose sentinel `none` |
| comfort and lifestyle as motive | Where Are My Children | `personal_wellbeing` broadened |
| creature purposes were guesswork | Jurassic Park, Splice | U12: non-sapient agents get purpose `not_applicable`, motive `drive` |
| organisations had no kind | all | `kind` × `collectivity`, two traits instead of one mixed list |

Residual misfits (not fixed; listed for the curator):
- **Demonstration beats** (the Gattaca swim, contests that show genes do or do not decide) change no
  patient, so they are not actions. Only the `determinism` facet records them.
- **Argued content** (propaganda testimony, ethics debates, Malcolm's speeches beyond the warning) is
  outside the action model by design. Didactic eugenics films code thinly.
- **Despair**: suicides and despairing acts get motive `not_stated` (Jerome, Christine).
- **Created product never shown** (Okja's forced mating): see open question 6.
- **Interpretive purposes**: Christine's `shape_heredity`, Bobby's `cruelty` are reading calls that
  two coders may not share. The reliability test should watch them.

Rough load: the 16 works have 6–12 actions each (154 in all, 122 participants) after U1/U11. An
action needs about 12 slot decisions plus 4 per patient. A local model should be prompted slot by
slot with the decision keys, not given the whole codebook at once.

### 6.18 Derived descriptors from the 16 codings (`uv run derive.py`)

The parser validates every value against the vocabularies (all 154 actions pass), then computes §5:

| Work | Victims | Created victim-victimiser | Creator backfire | Consent missing (genetic acts) | Why things go wrong |
|---|---|---|---|---|---|
| The Island | the clones | — | — | 1/2 | power and abuse |
| Boys from Brazil | fathers, Kohler, Lieberman | — | — | 1/1 | malice |
| GATTACA | Vincent | — | — | 1/1 | power and abuse |
| Lorenzo's Oil | — | — | — | 0/0 | nothing |
| The Bad Seed | Claude, neighbour | — | — | 0/0 | malice |
| 28 Days Later | chimpanzees, Selena & Hannah | — | — | 1/1 | accident |
| Splice | Clive, Dren, Elsa, fetus, Barlow & Gavin | Dren | Clive, Elsa | 1/2 | hubris, malice, power and abuse |
| Conviction | Kenny | — | — | 0/0 | power and abuse |
| Twins | the twins, Mary Ann | — | — | 1/3 | nothing |
| TMNT: Mutant Mayhem | Stockman, the turtles | — | — | 5/5 | accident, malice, power and abuse |
| Jurassic Park | dinosaurs, kids, staff | the dinosaurs | — | 1/1 | accident, hubris, power and abuse |
| Okja | Mija, Okja, super pigs | — | — | 2/2 | power and abuse |
| My Sister's Keeper | Anna, the parents | Anna | the parents | 2/2 | nothing |
| The Fly | baboon, Ronnie | — | — | 3/4 | accident |
| Where Are My Children? | Edith, Lillian, the unborn | — | — | 3/5 | nothing |
| Orphan Black | the Leda clones | — | — | 5/6 | hubris, malice, power and abuse |

Totals: consent missing for 27 of 35 person or sentient patients of intentional genetic acts. Act
leaves used: all 16 (damage 29, create 16, control 16, discover 13, conceal 12, modify 12, care 9,
free 9, transmit 7, reveal 7, extract 6, prevent 6, obstruct 4, reject 4, classify 2, treat 2).
Agency: intentional 135, none 9, accidental 5, nonvolitional 5.

What the computation exposed (and was fixed):
- The first run counted Merrick, Mengele and the soldiers of *28 Days Later* as victims of the heroes.
  Victims now exclude patients framed `villain`; these are reported as "punished". The moral shape
  needs both the action structure and `framing`.
- *28 Days Later* first came out as "nothing goes wrong", because I had coded the outbreak only as the
  virus's non-volitional spread. Under U6-iii the activists' release also has an unintended effect,
  and that needs its own `accidental` action. With it added, the film reads "accident". Coders will
  under-apply U6-iii. Prompts should ask explicitly, for every intentional act, "did it have an
  effect on the thread that the agent did not intend?"
- A diagnosis was first coded welfare − for the patient (Lorenzo). Welfare must be the change *this
  act* causes (the disease is A2's outcome, not the test's).
- Structural results that the films do not frame morally still appear: Anna (*My Sister's Keeper*)
  is a "created victim-victimiser" because her lawsuit harms her parents. This is correct in structure
  and is the film's dilemma; reading it needs `framing`.

---

## 7. Key design choices and rejected alternatives

| Choice | Why | Rejected alternative |
|---|---|---|
| Act tree keyed on **what changes in the patient** (existence, makeup, condition, knowledge, standing) | One criterion at the top. It mirrors the outcome tree, so act and outcome can be checked against each other. It is close to FrameNet's high-level frames (Creating, Cause_change, Damaging, Becoming_aware, Control) | a tree keyed on genetic technique (cloning, engineering…): mixes act with means, and cannot hold the non-genetic acts that finish stories |
| **means** as its own slot | the geneticist's comparison (cloning vs selection vs engineering) without multiplying acts | technique inside act leaves ("clone", "engineer") |
| **agency** slot, with `accidental` | separates hubris and accident stories from malice ones; makes no-agent processes first-class | a pseudo-participant "nature" as agent: it would get purposes and motives that mean nothing |
| **created** as a patient role | role theory's effected object; creation is the corpus's central act | product as a separate top-level slot: needs its own outcomes and duplicates the patient machinery |
| consent built on **capacity → information → voluntariness** | the bioethics definition, so leaves are mutually exclusive by construction; proxy and incapable cover children, animals and embryos | yes / no / partly: loses deception vs coercion, the distinction these films turn on |
| **welfare** separate from outcome | outcome leaves stay neutral (being `altered` is a gift for the turtles, a curse for Brundle) | signed outcome leaves ("deformed", "empowered"): they mix what happened with whether it was good |
| purpose by **domain of effect**, motive by **whose good** | each tree uses one criterion; purpose vs motive follows CIDOC-CRM P21 vs P17 | the rubric's `research_purpose` list, which mixes the two (`curiosity` and `personal` are motives; `military` is a purpose) |
| **redress** for both justice and revenge | the difference is moral judgement, which lives in `framing` | two leaves: coders would be judging legitimacy |
| traits fixed at first appearance | no traits change mid-story; changes are actions, so trajectories are computable | "final state" traits: they would hide the story |
| **kind × collectivity** | "what it is" and "how many" are different questions (grammatical noun class vs number) | "organisation", "population" as kinds: a corporation and a clone population are not kinds of being |
| fabula order + `reported` mode | twist revelations do not reorder the story; the twist itself is a `reveal` action | discourse order: the same story told with a flashback would code differently |
| thread filter U1 | keeps actions to the genetics, so clustering is not driven by heists and romances | coding whole plots: 3× the work, mostly noise for this question |
| outcomes for beneficiaries too | "who benefits" needs them (the sponsors in *The Island*, Kate) | beneficiary as a name only |

Rejected vocabularies or values:
- `monster`, `mad scientist`, `super-soldier`, `enhanced human`, `victim`: each mixes kind, act,
  purpose or judgement. They are derivable as patterns (e.g. "super-soldier" = human · engineered or
  altered, created or modified with purpose `fight`).
- A `hubris` motive: hubris is a story judgement about curiosity or status that ends badly. It is
  computed (§5), not coded.
- A "scientist type" trait: should emerge from clustering participants on their actions (acts as
  agent, purposes, motives, outcomes as patient), not be coded up front.
- Propp-style beat labels (warning ignored, creation escapes, creator punished): derived as
  signature patterns (§5). *Warning ignored* = `reveal` + aim `failed`. *Creation escapes* = `free`
  with patient that is a created being. *Creator punished* = a later action damaging an agent of
  `create`.

---

## 8. Inter-coder reliability protocol

1. **Two passes per work.** Pass 1: participants and relations (IDs fixed for both coders by a shared
   participant list drawn from the dossier, so coders don't create different IDs for the same character).
   Pass 2: actions.
2. **Slot-by-slot prompting** for the local model, using the decision keys as question sequences. The
   model returns the leaf and the quoted dossier sentence that justifies it.
3. **Unit alignment.** Two codings of a work are aligned by maximum-weight bipartite matching of
   actions. The similarity of two actions is: same agent (0.3) + same act leaf (0.3; 0.15 if same branch) +
   patient overlap, Jaccard (0.3) + same mode (0.1). Pairs below 0.5 are unmatched.
4. **Agreement measures.**
   - Unitizing: precision, recall and F1 of matched actions, separately for `core` actions (the target is
     F1 ≥ 0.8 on core).
   - Slots on matched actions: Krippendorff's α, nominal for single-valued slots and MASI distance for
     list slots (purpose, motive, outcome). Hierarchical slots are also scored at branch level: a
     disagreement within a branch costs half.
   - Participants: α per trait.
5. **Calibration set:** 20 works (the 16 above plus 4 the curator picks) coded by Claude and by Qwen, then
   adjudicated. Slots with α < 0.67 get sharper keys or are merged up to branch level before the full run.
6. **Monitoring in the full run:** share of `not_stated` and of the `secondary` salience per slot, and
   leaf frequencies. A leaf under 1% across 700 works is merged. If a slot has more than 10% `not_stated`,
   the vocabulary is missing a leaf.

---

## 9. Left out, and why

| Left out | Reason |
|---|---|
| Character adjectives (ruthless, obsessed, grieving, eccentric) | 79 "obsessed", 81 "ruthless" in the open codes, but these are judgements and personality. Scientist types should emerge from actions + motive + framing |
| Creature appearance and size (giant, predatory, monstrous) | descriptive, not about heredity; size is in `tags.content` if needed |
| Places (island, lab, facility, sewer) | "facility", "laboratory" are key words, but a place is a setting, not a role. "Island" as a motif can be a content tag |
| Emotions and beliefs beyond welfare (SIG interpretive layer) | the cost is high and reliability low; purpose + aim + welfare approximate the goal and affect graph |
| Scientific accuracy per detail | handled by `genetics_summary`; only the premise gets `realism` |
| Production facts, adaptation source, real-person basis | metadata, not story; `realism: real` covers "based on real events" |
| Non-genetic subplots | U1 |
| A separate "why things go wrong" slot | computed from agency, motive, affiliation and outcomes (§5), so it cannot disagree with the actions |
| Dialogue-only ideas (debates, ethics speeches) | U10. The determinism facet and the existing evaluation hold the thesis |

---

## 10. Open questions for the curator

1. **16 act leaves**, one over the guideline. The cheapest merge is `free` into `care`. Merging loses
   escape and liberation (*The Island*, *Okja*, *Orphan Black*), a recurrent ending. Keep 16?
2. **Thread filter strictness (U1):** in *28 Days Later*, should the soldiers' plot be coded? Strict U1
   gives 5 actions, which is more comparable across works but loses the "humans are the real monsters" turn
   that many pathogen films share.
3. **Renouncing the science** (Grant and Hammond abandon the park; "good people tempted by genetics" in
   the rubric) is coded as `reject` of the created beings. Should renunciation of a *practice* get its
   own leaf, since the rubric already treats it as a key ruling?
4. **Medical caution** (Lorenzo's doctors) coded as `obstruct` with purpose `protect`. Acceptable, or
   is `obstruct` to be reserved for acts the story frames as blocking?
5. **Purpose of acts by mindless or animal agents** set to `not_applicable` (U12). Do you want animal
   predation coded as purpose `fight`?
6. **`create` without a shown product** (forced breeding in *Okja*, off-screen embryos): allow a
   `created` patient `unseen`, or code as `control`?
7. **Despair** as a motive (suicide is frequent in clone and determinism stories: *Gattaca*, *Never Let
   Me Go*-type stories). Add it, or keep `not_stated`?
8. **Speech-only eugenics** (*Where Are My Children?*): add a work facet "stance on selective reproduction"
   (endorses / rejects / ambivalent / not_addressed), or rely on `overall_portrayal`?
9. **Episodes and series:** code each series' main arc only (as for *Orphan Black*), or code episodes
   that are titles in the database (*Star Trek*, *X-Files*) individually, as the data already does?
10. **Reuse of the rubric's `research_purpose`:** this proposal splits it into purpose and motive. Should
    the existing practitioner data be migrated (e.g. `curiosity` → motive), or kept as it is?
