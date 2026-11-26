# Codification of genetics stories (draft 3, 2026-11-24)

> Superseded on 2026-11-26 by `1_foundations.md`, `2_facts.md`, `3_judgements.md` and
> `4_analysis.md`. Kept for its history: §10 (where the earlier facets went), §11 (decisions) and
> §12 (what was taken from the adversarial review).

Supersedes `agents/facets/facets.md` (kept as the record of the curator's earlier rulings, carried
over here). Built from the curator's structure, three independent proposals (`proposal_1` event
semantics, `proposal_2` bioethics, `proposal_3` narrative studies) and an adversarial review
(`review/review.md`; what was taken from it is listed in §12). Nothing changes in the project data
until a pilot has been run.

## Agreed with the curator, not yet applied to the body (2026-11-25)

The document will be restructured once these are all settled:
1. **Top level:** participants, actions, relations, context, coding notes. Genre is part of the
   context. How the coding is used for clustering (which data, which clusterings) is a separate
   question, not part of the coding.
2. **Relations** become a coded fact on a par with actions, with their own template: participant
   A is the <relation> of participant B, known or secret at the start of the story (draft values:
   genetic parent, genetic sibling, genetic source, shares genome; rearing parent, rearing
   sibling, partner, close to; member of). A relation established by a coded action is not coded
   again.
3. **Judgement:** one slot with one scale (`endorsed` · `condemned` · `contested` · `unmarked`) on
   actions, relations and participants (replacing `stance` and `framing`). Coded only when the
   work's judgement of that element can be clearly inferred; otherwise `unmarked`. The judgement
   is the work's, not the characters'.
4. **Portrayal of genetics:** derived from the element judgements with a rule fixed in advance
   (genetic actions weigh most), and tested on the pilot against the existing `overall_portrayal`.
   If they agree, it stays computed; if not, the disagreements show what is missing.
5. **Context:** to be defined (which facets, and whether some carry a judgement). Coding notes
   (complete, thin, anthology) are separate from context.
6. **Makers' intent:** analysed later.
7. **Judgements are inferred in a second run.** Works rarely state their judgement; it is shown
   through intentions (selfish or not), consequences (who suffers) and reward or punishment. Run 1
   codes the facts (actions, relations, participants); run 2 reads them with the dossier and infers
   the judgement on each element, citing the evidence (the motive of action n, the harms of action
   m, the fate of the agent, whom the story follows). An inference, not a fixed formula, so that
   works whose judgement contradicts their facts (*The Black Stork*) can be found.
8. **The instance stands for the general** (curator). A story illustrates; it is not an essay. The
   judgement on a particular cloning is the work's perspective on cloning; the perspective on a
   technology is the aggregate of the judgements on its instances, within a work and across
   works, per technique and decade. Model: *The Celluloid Closet*, which read Hollywood's view of
   gay people from the roles and fates of gay characters. Ours: the roles and fates of geneticists,
   clones, created beings, carriers, designed children.
9. **Abstract participants:** participant kinds `knowledge` (a discovery, a secret, a formula),
   `idea` (a claim about heredity: genes decide character, racial purity) and `practice` (a
   technique as a whole, only when something is done to it as a whole: banned, abolished). They
   fill action slots like any participant (Frankenstein `discover` → the secret of life) and carry
   a judgement inferred in run 2. An idea may be coded with no action, when the work clearly
   judges it (the determinism thesis becomes one such idea).
10. **To check when revising purpose:** a purpose `mastery` (power over nature, life or death),
    distinct from `control` (power over other people).

## Objectives (what the coding must make possible)

1. **Judge the moral valence of genetics in each work**, continuing the site's `overall_portrayal`
   (the statistics page), but grounded in what happens and explainable. → §4, §7.1.
2. **Cluster the works.** → §7.2.
3. **Generate typical plots and agent types** (kinds of scientist, of created being, of
   institution). → §7.3, §7.4.
4. **Record what the makers said they intended**, and compare it with what the work shows and how
   it judges it. → §4b.

Every slot is here because one of these needs it, or because another slot depends on it.

## Glossary

### Map of the terms

The terms form a hierarchy of parts ("is part of", not "is a kind of"). Agent and patient are
**roles** a participant plays in one action, not kinds of participant: the same participant can be
the patient of one action and the agent of another (Frankenstein's creature), which is what lets
victim-and-victimiser be computed.

```
work
├── facets                     time, arena, regime, register, realism, social axis, ending...
├── participants
│   ├── traits                 kind, collectivity, sex, expertise, affiliation... ; fate
│   ├── relations              genetic/rearing parent, sibling, clone original, member
│   └── genetic roles          computed: maker, product, tester, carrier, kin...
├── actions (ordered)
│   ├── who (roles, each filled by a participant)
│   │   ├── agent              + agency
│   │   ├── patient            + role (affected, product, source, addressee) + consent
│   │   ├── instigator
│   │   └── beneficiary
│   ├── what                   act + technique, trait, by_genotype
│   ├── why                    purpose, motive
│   ├── result                 success; outcomes (each: domain, valence, foresight)
│   └── links                  n, caused_by, salience, revealed_late
├── judgement layer            portrayal, stance (per genetic action), framing (per participant),
│                              determinism thesis, arguments voiced
└── makers' intent             stated intent + evidence
```

### Definitions

| Term | Meaning |
|---|---|
| **act** | what the agent does in an action; it says what changes in the patient (create, modify, damage, reveal, confine...) (§1.3) |
| **action** | one event of the story, coded with the template agent → act → patient, consent, purpose, motive, success, outcomes (§0, §1) |
| **agency** | whether and how the agent wills the act: intentional, instinctive, nonvolitional, or none (§1.2) |
| **agent** | the participant the story holds responsible for an act; `none` when nothing causes it (a spontaneous mutation) |
| **beneficiary** | the participant the act is meant to benefit, whether or not it is a patient |
| **coder** | whoever applies this document to a work: Claude or the local model |
| **consent** | whether a patient agreed to the act, could not decide, or was deceived, forced or kept unaware (§1.8) |
| **dossier** | the source-cited summary of a work (`data/dossiers/<id>.md`); the coders' evidence |
| **facet** | a property of the whole work that is not an action (time, arena, register...) (§5) |
| **foresight** | for one outcome, whether the agent intended it, knew of the risk, or did not foresee it; it links what happened to the agent's purpose |
| **genetic action** | an action whose act is create, transmit, prevent or modify, a genetic test, or any act done because of the patient's genotype (§1.4) |
| **genetic role** | a participant's part in the genetic story (maker, product, tester, carrier, kin...), computed from the actions (§6.1) |
| **genetic thread** | the genetic actions and the events that cause or resolve them; only these are coded (§2) |
| **instigator** | the participant who orders or funds an act without doing it (the company behind the scientist) |
| **makers' intent** | what the writers, directors or source authors said they meant (§4b) |
| **misfortune** | harm nobody chose: inherited disease, a natural plague (§7.1) |
| **motive** | what the agent personally seeks (money, love, curiosity...); distinct from purpose |
| **outcome** | one change an action brings to one patient; an action can have several, each with its own domain (life, body, mind...), valence and foresight (§1.9) |
| **participant** | anything that participates in an action or in a relation with another participant: a character, a group acting as one, a population or a thing (§3) |
| **patient** | a participant the act is done to; its role says how: affected, product, source or addressee (§1.7) |
| **portrayal** | the work's overall judgement of genetics, as on the site's statistics page (§4) |
| **product** | a patient that begins to exist through the act (a clone, a child, a vaccine) |
| **purpose** | what the act is meant to do in the world (heal, weapon, spare parts...); distinct from motive |
| **relation** | a lasting link between two participants: genetic or rearing parent, sibling, clone original, partner, member (§3.3) |
| **sentinel** | a value saying why a slot has no ordinary value: `none`, `not_stated`, `not_applicable` |
| **shape** | the moral balance of what happens: harms and benefits of the deliberate genetic acts, consent, foresight (§7.1) |
| **slot** | one field of an action or a participant, with its own list of values |
| **stance** | how the work judges one genetic action: endorsed, condemned, contested, unmarked (§4) |
| **success** | whether, and how far, the purpose was achieved (achieved, partly, failed, stopped...); measured against the purpose, not the outcomes |
| **trait** | a stable property of a participant (kind, sex, expertise, affiliation...) (§3.1) |
| **valence** | for one outcome, whether it is a harm or a benefit, judged from the patient's side |
| **work** | a title in the database: a film, a series or an episode |

## 0. The model

A work is coded as **participants** with stable traits and an ordered list of **actions**. Every
action is coded following this template:

> an **agent** does an **act** to a **patient**, with or without **consent**, for a **purpose**
> (and out of a **motive**), with more or less **success**; and the action has **outcomes** for
> each patient.

```
WORK
├── work facets           things that are not actions (§5)
├── participants          traits fixed at first appearance in the story world, plus fate (§3)
├── relations             genetic and rearing kinship, copies, membership (§3.3)
└── actions, in story-world order (§1, §2)
      n · caused_by · agent(s) · agency
      act · genetic (computed) · by_genotype · technique · trait
      patient(s), each with: role · consent · outcomes (domain, valence, foresight)
      purpose · motive · success · instigator · beneficiary
      revealed_late · salience
      judgement (kept apart): stance
```

Principles:

1. **Facts and verdict are separate.** Slots record what happens in neutral words (`damage`, not
   "murder"; `use`, not "exploit"). How the work judges it is a separate layer (§4), and what the
   makers said is another (§4b). Clusters are built on facts only; the judgements describe them.
2. **Nothing is coded that can be computed.** Victims, victim and victimiser, the creator punished,
   the warning ignored, hubris, scientist types, story types, point of view and scale are computed
   (§6, §7).
3. **Acts never say who acts** (Propp). "The creature rebels" is `damage` with a created being as
   agent and its maker as patient.
4. **One criterion per level, disjoint siblings, a decision key.** Every slot has the sentinels
   `none` (coded, nothing there), `not_stated` (the dossier does not say) and `not_applicable`
   (cannot apply; set by rule where §1 says so). No slot is left empty.
5. **Code only what the dossier states.** The dossiers are synopses: no slot asks for staging,
   camera or tone of a scene. Sentences from critics or reviews ("a heartfelt celebration") are
   never evidence for any slot.

---

## 1. Action slots

### 1.1 n, caused_by

`n`: order in the story world. `caused_by`: the `n` of the earlier action this one is a
consequence of or a response to (the rescue of the clones responds to their confinement; the
cover-up responds to the test), or `none`. Needed to trace the consequences of each genetic act
(§7.1).

### 1.2 agent and agency

`agent`: the participant(s) the story holds responsible, or `not_stated` (an act whose doer the
story does not name), or `none` (no cause). Several agents only when they act together (both
parents in one `transmit`; Clive and Elsa). A subordinate who only executes (a henchman, a set-on
dog) is not coded; whoever ordered it is the agent. Whoever orders or funds the work of someone
who decides how to do it is the `instigator` (§1.11).

`agency`:

| Leaf | Definition |
|---|---|
| `intentional` | acts with deliberation (people, created beings that plan) |
| `instinctive` | goal-directed without deliberation: animals, zombies, programmed creatures |
| `nonvolitional` | causes the effect without any will: a pathogen, a parent passing on a variant, a substance |
| `none` | no participant causes it: spontaneous mutation, lightning. Agent = `none` |

Key: is there a cause? no → `none`; does it pursue a goal? no → `nonvolitional`; does it
deliberate? no → `instinctive`; else `intentional`.
Rules: for `instinctive`, purpose, success and foresight are `not_applicable` and motive is `drive`.
For `nonvolitional` and `none`, purpose, motive, success and foresight are `not_applicable`.
For a contagion, the pathogen is the agent, not the infected host; an infected person who then
hunts is an `instinctive` agent of `damage`.
An accident is not an agency value: it is an intentional act with an `unforeseen` outcome, coded
on that act (*The Fly*'s fusion is an outcome of Brundle's own act; *Jurassic Park*'s breeding
females are an outcome of the frog-DNA engineering).

### 1.3 act (19 leaves in 7 branches)

Level-1 criterion: **what the act changes in the patient.**

```
act
├── existence          whether a being exists
│   ├── create         a new being or genetic product begins to exist by design or technique
│   │                  (clone, engineer, hybridise, IVF, a vaccine or a virus made in a lab)
│   ├── transmit       a new being is conceived by ordinary descent and inherits a variant the
│   │                  story cares about
│   └── prevent        stops a being from being conceived, born or reproducing (sterilisation,
│                      abortion, destroying embryos, a ban on breeding)
├── genome             what an existing body carries
│   └── modify         changes the genome of an existing being (engineering, gene therapy, serum,
│                      mutagen, a transforming infection, spontaneous mutation)
├── body               health and safety, genome unchanged; by the agent's intention for the patient
│   ├── damage         aims to injure or kill, or injures or kills without intent
│   └── care           aims to heal, protect or keep safe (drug, vaccine, antidote, surgery that
│                      saves, guarding, a wall that keeps a threat out, rescue from danger)
├── knowledge          what someone knows or believes about the genetic thread
│   ├── discover       finds out by one's own inquiry or test (a DNA test, screening, a forensic
│   │                  match, an investigation, a scientist finding how a pathogen works)
│   ├── reveal         tells a fact (disclose, confess, expose, testify to a fact)
│   ├── conceal        hides or falsifies it (secret, lie, cover-up, forged result, destroyed record)
│   ├── substitute     puts one being in another's place (switched babies, passing, impersonation)
│   └── argue          urges a judgement or course of action (warn, advocate, plead)
├── liberty            who holds the patient
│   ├── confine        captures, holds, owns, quarantines
│   ├── use            makes the patient serve another's ends: takes organs, eggs, sperm, blood or
│   │                  DNA; labour, surrogacy, display, test subject, power source
│   └── free           ends confinement or ownership (escape, rescue from captivity, release)
├── standing           status, bonds and upbringing
│   ├── rule           a state, court or law decides status or rights (registration, verdict,
│   │                  custody, a legal ban or licence)
│   ├── raise          brings up or educates a being in a chosen way (adoption into a planned
│   │                  upbringing, raising a boy as a girl, recreating a childhood)
│   ├── accept         forms or restores a bond (adopt, love, recognise as kin or as a person)
│   └── reject         breaks or refuses a bond, or excludes without a legal decision (abandon,
│                      disown, shun, refuse a job, persecute)
└── the work           a genetic project, its samples or its records
    └── halt           ends or destroys it, or renounces it
```

Decision key (the first yes wins):
1. Does a new being begin to exist? by ordinary descent with an inherited variant the story cares
   about → `transmit`; otherwise → `create`. Is a being kept from existing or reproducing →
   `prevent` (destroying embryos is `prevent`).
2. Does an existing body's genome change? → `modify`. The story's framing decides: a pathogen
   that transforms its host (zombie, mutant) is `modify{contagion}` even if the story names no
   genetic mechanism. A pathogen that only sickens or kills is `damage`.
3. Does health or safety change, genome unchanged? by the agent's intention for the patient's body:
   worse → `damage`, better or safer → `care`. Killing an existing created animal is `damage`.
4. Does what someone knows change? found by own inquiry → `discover`; told → `reveal` (being told
   is not `discover`); hidden or falsified → `conceal`; identity occupied → `substitute`; a
   course of action urged → `argue` (testimony of a fact is `reveal`; urging a verdict is `argue`).
5. Does who holds the patient change? taken or held → `confine`; made to serve → `use`;
   released → `free`.
6. Status, bonds or upbringing? a state, court or law → `rule`; an upbringing arranged →
   `raise`; a bond formed → `accept`; broken, refused or excluded otherwise → `reject` (a company
   refusing a job by genotype is `reject` with `by_genotype: yes`).
7. Is the patient a project, samples or records? → `halt`.

**Declining** (refusing a test, refusing to create) is coded as the act declined, with the
decliner as agent and success `stopped`. **Overuse** (a clinic using one donor for 533 children) is
`use` on the donor with the children as patients.

### 1.4 genetic, by_genotype

`genetic` is **computed**, defined once here and used everywhere (stance, roles, shape): an
action is genetic if its act is `create`, `transmit`, `prevent` or `modify`, or `discover` with a
technique in the reading branch, or any act with `by_genotype: yes`.
`by_genotype` (`yes` · `no`), coded on `rule`, `reject`, `confine`, `use`, `damage`, `prevent`:
the act is done because of the patient's genotype, origin or genetic status (GATTACA's job
refusal, the registration of mutants, the persecution of clones).

### 1.5 technique (genetic acts; else `not_applicable`)

```
technique
├── reproduction       natural_reproduction · assisted_reproduction (IVF, donor gametes,
│                      surrogacy, artificial womb) · selection (choosing embryos, gametes, mates,
│                      breeders; sterilisation) · cloning
├── alteration         engineering (designed change) · mutagenesis (serum, chemical, machine;
│                      radiation only when framed genetically: curator) · contagion (a pathogen
│                      that changes its hosts) · spontaneous (natural mutation, evolution)
├── reading            molecular_test (DNA, blood group, genome) · inference (records, resemblance,
│                      symptoms, deduction)
├── unexplained        genetics is named, no mechanism given
└── not_stated
```
Several may apply (*Jurassic Park*: cloning + engineering).

### 1.6 trait (genetic acts; else `not_applicable`)

What feature the act concerns: what the work treats as genetic. Key: take the first particular
feature the story names, in this order; `whole_genome` only if none is the point.
`disease` · `ability` (strength, intelligence, senses, powers, regeneration) · `behaviour`
(temperament, aggression, criminality, morality) · `appearance` · `sex` (chromosomal sex, sex
determination) · `ancestry` (race, lineage, "blood") · `lifespan` · `fertility` · `identity` (who
someone is, who their kin are) · `whole_genome` · `not_stated`.

### 1.7 patients: role

| Role | Test |
|---|---|
| `affected` | existed before the act and is changed by it (includes collateral victims) |
| `product` | begins to exist through the act (`create` or `transmit`) |
| `source` | its body or genome is the material used (the original of a clone, the donor, the surrogate, a DNA sample's owner, the tested person) |
| `addressee` | its knowledge is what changes (whoever is told, warned or deceived) |

The agent may also be a patient (self-experimentation, suicide, escape, a self-test).

### 1.8 consent (per patient)

Coded only on genetic actions, `use`, `confine`, and medical `care`; `not_applicable` by rule
everywhere else (a murder victim's consent is not coded).

```
consent
├── not_applicable       by rule (above); the agent has no will; the patient is a product or thing
├── incapable            could not decide: embryo, unborn, young child, animal, mindless, dead
│   ├── proxy            a parent, guardian or owner decided for it, informed
│   ├── proxy_deceived   a guardian decided on false information (the parents misled by the doctor)
│   └── no_one           nobody with standing decided for it
└── capable
    ├── unaware          did not know the act was being done, and was told nothing about it
    ├── deceived         was given a false account of the act, whether or not asked to agree
    ├── overridden       knew, and refused or was not asked
    ├── coerced          agreed under threat, captivity or a need they could not refuse
    └── agreed           free and informed agreement (self-experimentation included)
```
Key: by rule not applicable? → could the patient decide (mind and age in the story, not body
size)? no → did a guardian decide? (informed `proxy`, misled `proxy_deceived`, nobody `no_one`).
Yes → was it given a false account? `deceived` → did it know? no → `unaware` → did it agree?
no → `overridden` → free? no → `coerced` → `agreed`. Payment is coercion only when refusing means
serious hardship.

### 1.9 outcomes (per patient, several allowed)

Each outcome is a triple **domain × valence × foresight**. Valence is judged from the patient's
side; foresight from the agent's (curator).

```
domain
├── life           death, or life saved
├── body           health, injury, disease, deformity, ability
├── genome         genome altered, a heritable variant received (valence may be none)
├── mind           memory, sanity, sense of self, knowledge of one's origin, false belief
├── liberty        captivity or freedom, control over one's own body
├── standing       rights, status, recognition as a person, exposure, reputation
├── bonds          family, partner, friends gained or lost
├── reproduction   fertility, offspring, pregnancy imposed or lost
└── wealth         money, job, property
```
`valence`: `harm` · `benefit` · `none`.
`foresight` (intentional agents only; else `not_applicable`): `intended` (the outcome is what the agent sought, or
the chosen means) · `foreseen` (the dossier says the agent knew of the risk or was warned of it
before acting) · `unforeseen`.

Rules:
- **Coming into existence is never a harm or a benefit** (the non-identity problem). A product's
  outcomes are only the conditions built into it (a short lifespan, sterility, a kill switch).
  Captivity that comes later is a `confine` action, not an outcome of the creation.
- An outcome records what **this act** actually changed: a failed killing has no `life` outcome;
  a diagnosis does not cause the disease. The onset of an inherited disease is an outcome of the
  `transmit` (foresight `not_applicable`), never a separate act.
- Unintended effects of an act are outcomes of that act, on whichever patients they reach.
- "Mixed" is computed, not coded (curator).

### 1.10 purpose, motive, success

**purpose** (intentional agents; what the act is meant to change in the world; several allowed):

```
purpose
├── bodies       heal (cure, prevent, vaccines, antidotes) · enhance (above the norm) ·
│                relieve (end suffering: mercy, a planned suicide)
├── lineage      reproduce (give someone offspring) · replicate (copy or bring back a particular
│                being or lost kind) · shape_heredity (decide which traits or beings are born,
│                in a family or a population)
├── resources    spare_parts · labour · food · spectacle (entertainment, pets, exhibition)
├── others       weapon (create or deploy a means of harm against an enemy) · control (govern,
│                sort, police, subjugate) · protect (keep someone safe, including killing to save
│                them) · punish (retaliate, sanction, bring to justice)
├── knowledge    know (research) · identify (who someone is, their kin, guilt, genetic status)
└── possession   acquire (obtain, steal, buy, win) · evade (escape control, detection or
                 classification: flee, pass, hide)
```
Key: pick the branch by what is changed (a body, who is born, something to be used, other
people's fate, knowledge, what the agent holds or where it stands). Code the immediate use
(cloning to harvest organs is `spare_parts`). Enhancement versus therapy: target state above
normal → `enhance`. `weapon` only for making or deploying a means of harm; a hero killing a zombie
or a mother killing her child to protect others is `protect`; killing for a prize is `acquire`;
for revenge `punish`. For `argue`, the purpose is what the agent urges for (a warning against a
practice → `protect`).

**motive** (intentional agents; whose good the agent is after; per action, several allowed):

```
motive
├── self               wealth · power · ambition (fame, career, being first) · curiosity ·
│                      pleasure · self_preservation (own survival, freedom, health, youth)
├── particular others  love · redress (righting or avenging a wrong) · cruelty
├── a cause            compassion (others in general) · belief (ideology, faith) · duty (orders,
│                      job, law, obligation)
└── drive              (instinctive agents only)
```

**success**: `achieved` · `partly` · `failed` (carried out, purpose not met) · `stopped` (prevented,
abandoned or declined) · `unresolved` · `not_applicable` · `not_stated`. Judged against the
purpose, never the outcomes: Hammond's dinosaurs are `achieved`.

### 1.11 instigator, beneficiary

| Slot | Value | Needed for |
|---|---|---|
| `instigator` | participant id, `none` or `not_stated` | who orders or funds without doing it (the company behind the scientist): the scientist working to order versus on their own account (§7.4); the helpless scientist |
| `beneficiary` | participant id(s), `none` or `not_stated` | who gains (the sponsors in *The Island* are not patients of the harvesting); justice and "means only" |

### 1.12 revealed_late, salience

`revealed_late`: `yes` only when the dossier says the fact is revealed late or is a twist (the
clone twist, the adoption, the switched babies); else `no`.
`salience`: `core` (the action is needed in a one-paragraph account of the genetic story) or
`secondary`. Set in the segmentation pass (§9).

---

## 2. Segmentation: what counts as one action

| # | Rule |
|---|---|
| S1 | **Genetic thread only.** Code an event if (a) it is genetic (§1.4) or concerns a fact about the genetic thread; or (b) an agent or patient is a genetic product or genetically marked *and* the dossier names that status as the reason for the act; or (c) it causes or resolves an (a) or (b) event (the release, the killing of the creature, the exoneration). Heists, romances, caregiving and side plots are out unless (b) holds. |
| S2 | **Story-world order.** Backstory goes where it happened. |
| S3 | **One tuple per action.** A new action starts when the agent, the act or the purpose changes. The same act on several patients at once is one action with several patients. Repeated identical acts are one action whose patient is the group or population. |
| S4 | **Preparation merges** into the act it prepares (technique). |
| S5 | **Consequences are outcomes** of the act that caused them, not new actions, unless a participant acts anew or a non-volitional process reaches new patients (the virus spreads). |
| S6 | **Groups.** A group is one participant when the story treats it as one will (a sect, the villagers, an army). Every named scientist or clinician who performs a genetic act is a participant of their own, linked to their organisation by `member_of`; the organisation (or the person who orders) is the `instigator`. |
| S7 | **Speech** is an action when it moves a fact about the genetic thread (`reveal`, `conceal`) or urges a course of action on it (`argue`). |
| S8 | **Length.** 3 to 12 actions per film, 3 to 6 per episode, up to 15 for a serial. If more qualify, keep the `core` ones. |
| S9 | **Units** follow the database. A serial (one continuing story) is coded as one arc. A procedural or anthology series (CSI, The X-Files as a series) gets `coding_basis: anthology` and only its work facets and verdict; its genetics episodes are coded when they are titles of their own. |
| S10 | **Natural inheritance:** both parents are agents of one `transmit`, agency `nonvolitional`; the child is the `product`. A parent the story does not name is `not_stated`. |

---

## 3. Participants

A participant is anything that participates in an action (agent, patient, instigator,
beneficiary), or in a relation with another participant (a biological parent, a rearing parent,
a clone's original). Other characters are not coded. A participant can be a single character, a
group or organisation acting as one, a population, or a thing (a sample, a vaccine, a project).
Agentless causes (a spontaneous mutation) are not participants: their agent is `none`.

Traits describe a participant at its **first appearance in the story world** (not in the
telling) and do not change; changes are actions. `fate` is recorded at the end.

### 3.1 Traits

| Trait | Values |
|---|---|
| `kind` | `human` · `animal` · `plant` · `microbe` · `hybrid` (the story presents it as a mix of species; one transgene is not enough) · `alien` · `machine` · `supernatural` · `environment` (an ecosystem, crops, a planet) · `thing` (sample, serum, vaccine, record, lab, project; embryos are beings, not things) |
| `collectivity` | `single` · `group` (a few, individually distinguishable) · `organisation` (a structured body: company, army, state, church) · `population` (not individually distinguishable: the clones, the infected, the 533 children, humanity). Order for scale: single < group < organisation < population |
| `origin` | `natural` · `assisted` · `selected` · `cloned` · `engineered` · `not_stated` · `not_applicable`. Used only when its making is not a coded action |
| `mark` | what is genetically distinctive at first appearance: `none` · `disease_variant` · `trait_variant` (a power, "bad blood", a lineage) · `copy` (clone, identical twin) · `altered` (changed before the story) · `not_applicable`. Used only when not a coded action |
| `mind` | `person` · `sentient` (feels, does not reason) · `non_sentient` · `contested` · `not_applicable` |
| `life_stage` | `unborn` · `child` · `adult` · `mixed` · `not_applicable` |
| `sex` | `female` · `male` · `intersex` · `mixed` · `not_stated` · `not_applicable` (biological) |
| `gender` | `woman` · `man` · `other` · `mixed` · `not_stated` · `not_applicable` (as presented and raised) |
| `expertise` (several) | `scientist` · `clinician` · `investigator` (police, forensic, journalist) · `authority` (official, executive, judge, officer) · `lay` · `not_applicable` |
| `affiliation` | `independent` · `family` · `corporation` · `military` · `civil_government` · `academia` · `medical_institution` · `criminal` · `religious` · `unknown` · `not_applicable` |
| `fate` | `survives` · `dies` · `transformed` · `confined` · `unresolved` · `not_applicable` |

The curator's created-being tree (facet 2) is recovered from kind, origin and mark, or from the
`create`/`modify` actions. "Monster", "mutant", "clone", "zombie" and "super-soldier" are not
values anywhere.

### 3.2 Scientists and clinicians (curator's facet 11)

| Trait | Values |
|---|---|
| `ethics` (how they weigh people against the work) | `scrupulous` · `conflicted` · `indifferent` · `not_stated` |
| `life_outside_work` (curator: scientists are often shown wholly absorbed by the work) | `balanced` · `sacrificed` · `work_only` · `not_stated` |

Both are coded only from what the dossier states; `not_stated` is expected often. The pilot
decides whether they are reliable enough to keep (α ≥ 0.67).

### 3.3 Relations

`genetic_parent_of` · `rearing_parent_of` · `genetic_sibling_of` · `rearing_sibling_of` ·
`genetic_source_of` (original of a clone, donor) · `shares_genome_with` · `partner_of` ·
`close_to` (friend) · `member_of`. "Creator of" is computed from `create` actions.

---

## 4. The judgement layer (describes clusters, never builds them)

The moral valence has two sides, kept apart so that the gap between them can be measured: what
happens (the **shape**, computed from §1, see §7.1) and how the work judges it (the **verdict**,
coded here). Evidence for the verdict is a plot fact stated in the dossier (who is rewarded or
punished, what the narration or a title card says, which characters the story sides with),
never a critic's sentence.

| Item | Level | Values |
|---|---|---|
| `portrayal` | work | `positive` · `negative` · `mixed` · `neutral`. **Same definition as the rubric's `overall_portrayal`**: the impression a viewer takes away about genetic science, its practitioners and hereditarian ideas, including works where no genetics is done (hereditarian prejudice counts). Coded blind: the coder does not see the existing value; the two are compared afterwards |
| `stance` | every `core` genetic action | `endorsed` · `condemned` · `contested` (characters the story respects disagree and it does not settle it) · `unmarked` |
| `framing` | participant | `hero` · `villain` · `ambivalent` · `neutral` (the rubric's field). Used to tell victims from punished villains |
| `determinism_thesis` | work | `genes_decide` · `both` · `environment_decides` · `not_addressed`: the work's thesis on whether genes decide **who a person is** (character, behaviour, abilities). A fully penetrant disease is not a thesis: *Still Alice* is `not_addressed`, *The Bad Seed* `genes_decide`. Continues the nature-nurture stance |
| `arguments_voiced` | work | `risk` · `consent` · `commodification` · `unnatural` · `inequality` · `identity` · `determinism` · `eugenics_history` · `animal_welfare` · `none`. Coded as said, not as endorsed |

## 4b. The makers' intent layer (curator, 2026-11-24)

What the makers (writers, directors, producers, source authors; not distinguished, curator) said
they meant. Kept apart from shape and verdict; never used for clustering.

| Field | Values |
|---|---|
| `stated_intent` (several) | `warn` · `endorse` · `explore` (raise questions without taking sides) · `entertain` (the genetics is only a device, or the work is meant as pure entertainment) · `not_documented` |
| `evidence` | for each value, the quoted sentence and its source file |

Rules: record what was stated, not what we infer; a statement is evidence of a claim, not of a
fact. A statement counts if it concerns the genetics or the science, or says the work is meant
only to entertain. Critics' and reviewers' readings never count.
Comparison with the verdict (fixed in advance): `warn` ↔ `negative`, `endorse` ↔ `positive`,
`explore` ↔ `mixed` or contested stances, `entertain` ↔ `neutral` and the shape.
Sources: the production, development, writing, background and themes sections of the cached
Wikipedia articles (591 of 744 English articles have one), not the dossier. New sources only
through `scripts/webget.py`, after the pilot.

---

## 5. Work facets (facts about the story world, used in clustering)

| Facet | Values |
|---|---|
| `time` | `past` · `contemporary` · `near_future` · `far_future` · `other_world` |
| `arena` | `enclosed_site` (lab, island, compound, ship) · `domestic` · `community` · `society` |
| `regime`: the status of genetic intervention in the story world | `natural_only` (none exists) · `clandestine` · `exceptional` · `normalised` |
| `register` (several) | `dramatic` · `comic` · `satirical` · `didactic` |
| `realism` of the central genetic act, judged by today's science | `real` · `extrapolated` · `impossible` · `supernatural` |
| `social_axis` (several) | `race_ethnicity` · `class` · `sex_gender` · `disability_health` · `minority_allegory` · `none` |
| `ending` | `threat_ended` · `threat_persists` · `open` · `not_applicable` (no threat) |
| `practice_at_end` | `abolished` · `contained` · `continues_covert` · `continues_open` · `not_addressed` |
| `coding_basis` | `complete` · `thin` (the dossier states no resolution, or fewer than 3 actions can be coded) · `anthology` (S9). Thin and anthology works are left out of the clustering; their share is reported per type and decade |

---

## 6. Computed, not coded

### 6.1 Genetic roles

Computed **for each action, from that action and the earlier ones only**, so the sequence never
leaks later events. When a participant has several, the first in this order is used in
signatures: `maker` > `sponsor` > `product` > `tester` > `source` > `carrier` > `investigator` >
`authority` > `kin` > `public` > `other`.

| Role | From |
|---|---|
| `maker` | intentional agent of `create`, `prevent` or `modify` |
| `sponsor` | instigator of a maker's action |
| `product` | product of `create` or `transmit`, or patient of `modify` |
| `tester` | agent of a genetic `discover` |
| `source` | patient with role `source` |
| `carrier` | agent of `transmit`, or `mark` disease_variant or trait_variant |
| `investigator` | agent of a non-genetic `discover` or of `reveal`, not a maker |
| `authority` | agent of `rule`, or of `confine` or `halt` with collectivity organisation |
| `kin` | related (§3.3) to a maker, product, source or carrier |
| `public` | population patient, not a product or carrier |
| `other` | none of the above |

### 6.2 Descriptors

| Descriptor | Computed as |
|---|---|
| victims | patients with a harm outcome, by genetic role, kind and relation (the curator's facet 4: created being = product; test subject; practitioner = maker; close ones via relations; social group, descendants, public via collectivity) |
| punished | the same for patients framed `villain` |
| victim and victimiser | a product that is later the agent of a harm |
| creator punished | a maker later harmed by its product, or with fate `dies` after its product's harm |
| defies design | a product made with purpose weapon, labour, spare_parts or control that later acts with purpose protect, or accepts or frees others |
| helpless | a maker whose product is later confined or used by another agent, or who suffers an `unforeseen` harm from it |
| consent deficit | share of capable or incapable patients of intentional genetic acts whose consent is not `agreed` or `proxy`; animals reported apart |
| vulnerable patients | patients unborn, children, captive or `incapable` |
| means only | `use` or `confine`, or `create` with purpose in resources or weapon, where the patient is not a beneficiary and consent is missing |
| conflicted proxy | proxy consent by a guardian who is also agent or beneficiary |
| warning ignored | `argue` with purpose `protect` addressed to an agent who then performs a genetic act, followed by a harm from it |
| dual use | the same product (being or thing) acting or used with two different purposes |
| why things go wrong | **nature**: first harm from a `nonvolitional` or agent-`none` cause with no intentional act behind it; **accident**: first harm `unforeseen`; **hubris**: harm `foreseen`, or after an `achieved` genetic act with motive curiosity or ambition; **malice**: motive cruelty, or purpose weapon against unconsenting patients; **power**: an organisation agent or instigator with purpose labour, spare_parts, weapon or control; **nothing**: no harm on the thread. Validated by hand on about 40 works |
| point of view | the genetic role of the protagonist (the participant the dossier follows) |
| scale | the largest collectivity among harmed patients |

---

## 7. From the coding to the objectives

### 7.1 Moral valence

| Measure | Computed as |
|---|---|
| **shape** | over intentional genetic actions and everything that follows from them through `caused_by`: benefits minus harms, weighted by domain (life highest) and by collectivity of the patient (population highest); plus the consent deficit and the share of harms `intended` or `foreseen`. Summarised as positive, negative, mixed or neutral with thresholds set on the pilot |
| **misfortune** | harms from nonvolitional or agentless causes (inherited disease, a natural plague), reported apart: they are not a moral shape |
| **verdict** | `portrayal` (§4), with the stances |

What the site can show: the portrayal per decade, continued; the gap between shape and verdict
(works that endorse harmful interventions, condemn beneficial ones); why works are negative (the
"why things go wrong" descriptor, victims, consent deficit) per decade and technique; the valence
per technique and per purpose.

### 7.2 Clustering

Only facts go in (§1, §3, §5); the judgement and intent layers and the themes describe the
clusters. `thin` and `anthology` works are left out.

1. **Feature vector per work.** Two sets:
   - a **core set of about 30 indicators**, chosen after the pilot by frequency and
     informativeness (act branches present, technique branches, purpose branches, consent
     missing, `unforeseen`/`foreseen` harm, victim and victimiser, creator punished, product
     confined or used, practice_at_end, regime, arena), for latent class analysis;
   - the **full set** (leaf-level acts, `branch[agent role → patient role]` pairs, all
     descriptors and facets; several hundred binary features, rare ones dropped), for
     Jaccard-based hierarchical clustering.
2. **Ordered sequence** of `act[agent role → patient role]` per work, compared by local alignment
   (Smith–Waterman, normalised by length so episodes and serials are comparable; substitution 0
   for the same leaf, 0.5 for the same branch, 1 otherwise, lower when the roles match). Run after
   the feature clusters have been reviewed.

The clusterings are compared (adjusted Rand index); where they agree, the story type is robust.

### 7.3 Typical plots

For each sequence cluster: the **consensus sequence** (steps present in at least half the members
after multiple alignment) is the typical plot; the **medoid** is its most typical real work. The
plot is written in words from the consensus with the most frequent slot values at each step, and
illustrated by the medoid and two or three members. Recurrent sub-sequences across clusters (the
warning ignored, the late discovery of one's origin, the creation turning on its maker) are
reported as **beats**, with their frequency per decade.

### 7.4 Agent types

The unit is the participant. Features: traits (§3), genetic roles, acts performed and suffered,
purposes, motives, instigator present or not, success, outcomes caused and received, consents
obtained and given, framing and fate. Clustered separately for:
- **scientists and clinicians who are makers or testers**: the kinds of scientist. Haynes's and
  the new types are then tested as patterns: alchemist = ambition or curiosity + indifferent +
  work_only; idealist = compassion + heal + scrupulous; helpless (§6.2); company or military
  scientist = an organisation instigator of that affiliation + duty; saving a loved one = love;
  detective = tester or investigator, not a maker; unfeeling = sacrificed; stupid virtuoso =
  register comic. The share of scientists each pattern covers, and the clusters none covers, are
  results;
- **products**: the kinds of creation;
- **sponsors and authorities**: the kinds of institution;
- **carriers and kin**: the figures of heredity dramas.

---

## 8. Examples (not pilot works; corrected after review)

Notation: `n. AGENT act{technique; trait} → PATIENT(role, consent; domain:valence:foresight) | purpose | motive | success | instigator | caused_by | stance`. Omitted slots are `not_applicable` by rule.

**Jurassic Park (1993).** HA Hammond (human, single, expertise authority, corporation, member_of
IG); WU Wu (scientist, corporation, member_of IG); IG InGen (organisation, corporation); DN
dinosaurs (animal, population, mind sentient); MA Malcolm (scientist, academia); NE Nedry (lay,
corporation); BS Biosyn (organisation); VI visitors and staff (human, group); EM embryos (thing).
1. WU create{cloning, engineering; whole_genome} → DN(product, n/a); DN(reproduction:benefit:unforeseen — the frog DNA lets the females breed) | spectacle | duty | achieved | instigator IG | stance contested
2. WU prevent{engineering; fertility} → DN(affected, incapable/no_one) (all made female so they cannot breed) | control | duty | failed | instigator IG | caused_by 1
3. IG confine → DN(affected, incapable/no_one; liberty:harm:intended) | spectacle | wealth | achieved | caused_by 1
4. MA argue → HA(addressee) | protect | duty | failed
5. NE use → EM (stolen) | acquire | wealth | failed | instigator BS
6. NE free → DN(affected; liberty:benefit:unforeseen), VI(affected; life:harm:unforeseen) | evade | wealth | achieved | caused_by 5
7. DN damage → VI(affected; life:harm) agency instinctive, motive drive | caused_by 6
8. HA halt → park(thing) | protect | duty | achieved | caused_by 7 | stance endorsed
Fates: HA, WU survive; NE dies. Portrayal: negative. Computed: warning ignored (4 → HA's park →
harm 7); why things go wrong: accident (6) + power (IG); creator punished: no; WU's profile:
company scientist.

**The Bad Seed (1956).** GM Bessie Denker; CH Christine; RB Richard Bravo; RH Rhoda (child); CL
Claude (child); LE Leroy. Relations: GM genetic_parent_of CH; RB rearing_parent_of CH; CH
genetic_parent_of RH.
1. GM transmit{natural_reproduction; behaviour} → CH(product; genome:none) agency nonvolitional
2. RB conceal → CH(addressee; mind:harm:intended) | protect | love | achieved
3. CH, father transmit{natural_reproduction; behaviour} → RH(product; genome:none) agency nonvolitional
4. RH damage → CL(affected; life:harm:intended) | acquire | wealth, cruelty | achieved
5. RB reveal → CH(addressee; mind:harm:unforeseen) | identify | duty | achieved | revealed_late yes
6. CH damage → RH(affected) | protect | duty, love | failed (no outcome: RH survives) | caused_by 4 | stance contested
7. (agent none) damage → RH(life:harm) | stance endorsed (the Production Code ending)
Portrayal: negative (hereditarian thesis). determinism_thesis: genes_decide. Shape: no
intentional genetic act (misfortune only). Why things go wrong: nature, then malice.

---

## 9. Coding protocol

1. **Pass 1, participants and relations** (Claude), producing a shared participant list.
2. **Pass 2a, segmentation** (Claude): the list of actions with n, agent, act, patients,
   caused_by and salience. Shared by both coders, so their slot codings are comparable.
   Segmentation agreement is measured separately, by a second Claude coder on a subset.
3. **Pass 2b, slot coding** (Claude and the local model, independently, on the shared list):
   slots are asked in batches per action (act + technique + trait + by_genotype; patients' roles,
   consent and outcomes; purpose + motive + success + instigator + beneficiary; revealed_late), each
   with its decision key, and each answer quotes the dossier sentence that supports it.
4. **Pass 3, judgement layer and work facets.** `portrayal` blind to the existing value.
5. **Pass 4, makers' intent**, from the production and themes sections of the sources, blind to
   passes 1-3.
6. **Agreement:** Krippendorff's α per slot (MASI distance for lists; half credit within a branch)
   and per trait. Slots with α < 0.67 get a sharper key or are merged up a level before the full
   run.
7. **Monitoring in the full run:** a leaf under 1% of works is merged; a slot with over 10%
   `not_stated` is missing a leaf.

## 10. Where the curator's settled facets went

| Facet (facets.md) | Here |
|---|---|
| 1 genetic element | act + technique |
| 2 created being | product's kind, origin, mark, or its creating action |
| 3 purpose | purpose (§1.10), extended to non-genetic acts |
| 4 victim | computed (§6.2) |
| 5 damage | outcome domains, harm side |
| 6 consent | consent (§1.8) |
| 7 aim achieved | success |
| 8 outcome | valence and foresight |
| 9 agent | agent, agency, participant traits |
| 10 agent affiliation | affiliation (+ `family`) |
| 11 scientist | motive per action; ethics and life outside work as traits; role computed |
| 12 creation agency | computed from the product's acts and mind |
| to discuss | point of view, scale: computed; ending: ending + practice_at_end; real-world anchor: realism + themes; setting: time + arena; tone: register; moral question: arguments_voiced |

## 11. Decisions taken (by Claude at the curator's request, 2026-11-24; open to revision)

1. Changes to the curator's earlier rulings: `proxy` split from `impossible` in consent;
   `replacement` and `resurrection` merged as `replicate`; `revenge` broadened to `redress`
   (`coercion` becomes consent `coerced` + motive `self_preservation`); creation agency and the
   scientist's role computed; motive coded per action.
2. 19 act leaves, merges decided on the pilot's frequencies.
3. `stance` on core genetic actions; `portrayal` keeps the rubric's definition, coded blind.
4. `instigator` and `beneficiary` required.
5. Units follow the database; procedural and anthology series are `anthology` (S9).
6. **Pilot (24 works):** The Island, The Boys from Brazil, GATTACA, Lorenzo's Oil, 28 Days Later,
   Splice, Conviction, Twins, TMNT: Mutant Mayhem, Okja, My Sister's Keeper, The Fly, Where Are My
   Children?, Orphan Black, Never Let Me Go, Lilo & Stitch, Rise of the Planet of the Apes, Like
   Father, Like Son, Still Alice, The Black Stork (tt0160056), and the episodes "Rightful Heir"
   (tt0708767, a clone), "Home" (tt0751137, inbreeding) and "Fragile Balance" (tt0709095, forensic),
   plus CSI (tt0247082) to test the anthology rule. Jurassic Park and The Bad Seed are left out
   because they are the examples given to the coders.

## 12. From the adversarial review (`review/review.md`)

Taken: the verdict keeps the rubric's definition and is coded blind (1); shape over intentional
acts only, misfortune apart, "nature" in why-things-go-wrong (2); one definition of a genetic
action, `by_genotype`, the role `tester` (3); `transmit` reached by the key, disease onset as an
outcome, parents as one action, unforeseen effects stay on the act that caused them (4); `mode`
dropped, `revealed_late` only when the dossier says so, critics never evidence (5); segmentation
by one Claude pass shared by both coders, S1(b) tightened (6); agency `instinctive` (7); examples
corrected and kept out of the pilot (8); act `raise`, traits `sex` and `ancestry`, `sex` and
`gender` as participant traits, `discover` widened, declining coded as the act with success `stopped`,
purposes `acquire`, `relieve`, `punish`, consent `proxy_deceived`, agent `not_stated` (9); the key
fixes for damage and care, testimony, discover and reveal, rule and reject, prevent and halt,
weapon, vaccines, contagion (10); `caused_by`, weights, roles computed up to each action with a
priority order, a 30-indicator core set for LCA, local normalised alignment, tighter "means only",
"warning ignored", "defies design", "helpless" and scale (11); consent coded only where used, and
`deceived` defined (12); `warned` replaced by `foreseen`, which requires the dossier to state it
(13); the anthology rule and a criterion for `thin` (14); the intent-verdict mapping fixed in
advance, "pure entertainment" statements admitted (15); `determinism` moved to the judgement layer
and limited to who a person is, `position` dropped, realism judged by today's science (16);
traits at first appearance in the story world, origin and mark only when not an action, embryos
as beings, a threshold for hybrid, multi-valued expertise, genetic and rearing siblings (17); the
trait key ordered, `identity` for kinship (18); sentinels everywhere (19); batched slot prompts
and a pilot with episodes, a forensic story, a silent eugenics film and an anthology (20).
Cut: `mode`, `repeated`, `instrument`, `position`, `intervention_outcome` and `purpose_valence`
(superseded by shape and success).

Not taken: dropping `life_outside_work` and `ethics` (the curator asked for them; the pilot will
measure their reliability instead); separating source authors from film-makers in the intent layer
(curator's ruling); an object (`target`) for `stated_intent` (the evidence quote carries it);
dropping `arena` (it describes the typical plots: the lab versus the home).
