# Coding genetics stories, 2: facts (draft 4, 2026-11-26)

Fact coding. What happens in the work, with no judgement of it. Read `1_foundations.md` first (principles,
evidence rules, glossary). A work is coded in five parts:

| Part | What it is |
|---|---|
| **participants** (§1) | the entities; they appear in actions and relations |
| **actions** (§2) | what happens, coded with the action template, in story-world order |
| **relations** (§4) | what holds between two participants, coded with the relation template |
| **context** (§5) | properties of the whole work (to be defined) |
| **coding notes** (§6) | the quality of the evidence |

---

## 1. Participants

A participant is anything that participates in an action (agent, patient, instigator,
beneficiary), or in a relation with another participant (a biological parent, a rearing parent, a
clone's original). Other characters are not coded. A participant can be a single character, a
group or organisation acting as one, a population, a thing (a sample, a vaccine, a project), a
piece of knowledge, an idea or a practice (§1.2). Agentless causes (a spontaneous mutation) are not
participants: their agent is `none`.

Traits describe a participant at its **first appearance in the story world** (not in the telling)
and do not change; changes are actions. What finally becomes of a participant (death,
transformation, captivity) is the outcome of the action that ends its story (§3, S9).

### 1.1 Traits of concrete participants

| Trait | Values |
|---|---|
| `kind` | `human` · `animal` · `plant` · `microbe` · `hybrid` (the story presents it as a mix of species; one transgene is not enough) · `alien` · `machine` · `supernatural` · `environment` (an ecosystem, crops, a planet) · `thing` (sample, serum, vaccine, record, lab, project; embryos are beings, not things) |
| `collectivity` | `single` · `group` (a few, individually distinguishable) · `organisation` (a structured body: company, army, state, church) · `population` (not individually distinguishable: the clones, the infected, the 533 children, humanity) |
| `origin` | `natural` · `assisted` · `selected` · `cloned` · `engineered` · `not_stated` · `not_applicable`. Coded only when its making is not a coded action |
| `mark` | what is genetically distinctive at first appearance: `none` · `disease_variant` · `trait_variant` (a power, "bad blood", a lineage) · `copy` (clone, identical twin) · `altered` (changed before the story) · `not_applicable`. Coded only when not a coded action |
| `mind` | `person` · `sentient` (feels, does not reason) · `non_sentient` · `contested` (the story leaves it open) · `not_applicable` |
| `life_stage` | `unborn` · `child` · `adult` · `mixed` · `not_applicable` |
| `sex` | `female` · `male` · `intersex` · `mixed` · `not_stated` · `not_applicable` (biological) |
| `gender` | `woman` · `man` · `other` · `mixed` · `not_stated` · `not_applicable` (as presented and raised) |
| `expertise` (several) | `scientist` · `clinician` · `investigator` (police, forensic, journalist) · `authority` (official, executive, judge, officer) · `lay` · `not_applicable` |
| `affiliation` | `independent` · `family` · `corporation` · `military` · `civil_government` · `academia` · `medical_institution` · `criminal` · `religious` · `unknown` · `not_applicable` |
| `life_outside_work` (scientists and clinicians; curator: they are often shown wholly absorbed by the work) | `balanced` · `sacrificed` (loses relationships to the work) · `work_only` · `not_stated` |

The curator's created-being tree is recovered from kind, origin and mark, or from the `create`
and `modify` actions. "Monster", "mutant", "clone", "zombie" and "super-soldier" are not values.

### 1.2 Abstract participants

| Kind | What it is | Examples |
|---|---|---|
| `knowledge` | something known or sought | the secret of life, a formula, a genome, the truth about someone's origin |
| `idea` | a claim about heredity | evil is inherited; genes are destiny; racial purity; you are more than your genes |
| `practice` | a technique as a whole, coded only when something is done to it as a whole | cloning banned by law; eugenics abolished |

They fill action slots like any participant (Frankenstein `discover` → the secret of life; a
law `rule` → cloning). An idea voiced, argued or demonstrated is the `topic` of the action that
voices it (§2.6). Their only trait is `kind`. The value judgement coding judges them like any participant.

---

## 2. Actions

Every action is coded following this template:

> an **agent** does an **act** to a **patient**, with or without **consent**, for a **purpose**
> (and out of a **motive**), with more or less **success**; and the action has **outcomes** for
> each patient.

```
action
  n · caused_by                         order; the earlier action it responds to
  agent(s) · agency                     who is responsible, and whether they will it
  act · technique · trait · by_genotype what is done
  patient(s), each with role · consent · outcomes (domain, valence, foresight)
  purpose · motive · success            what for, why, and whether it worked
  instigator · beneficiary              who ordered it; whom it is meant to benefit
  revealed_late · salience
```

### 2.1 n, caused_by

`n`: order in the story world. `caused_by`: the `n` of the earlier action this one is a
consequence of or a response to (the rescue of the clones responds to their confinement), or `none`.

### 2.2 agent and agency

`agent`: the participant(s) the story holds responsible; `not_stated` (the story does not name
who); or `none` (no cause). Several agents only when they act together (both parents in one
`transmit`). A subordinate who only executes (a henchman, a set-on dog) is not coded: whoever
ordered it is the agent. Whoever orders or funds the work of someone who decides how to do it is
the `instigator`.

| `agency` | Definition |
|---|---|
| `intentional` | acts with deliberation (people, created beings that plan) |
| `instinctive` | goal-directed without deliberation: animals, zombies, programmed creatures |
| `nonvolitional` | causes the effect without any will: a pathogen, a parent passing on a variant, a substance |
| `none` | no participant causes it: spontaneous mutation, lightning |

Key: a cause? no → `none`; pursues a goal? no → `nonvolitional`; deliberates? no →
`instinctive`; else `intentional`.
Rules: for `instinctive`, purpose, success and foresight are `not_applicable` and motive is
`drive`. For `nonvolitional` and `none`, purpose, motive, success and foresight are
`not_applicable`. For a contagion the pathogen is the agent, not the infected host. An accident
is an intentional act with an `unforeseen` outcome, coded on that act.

### 2.3 act (19 leaves in 7 branches)

Level-1 criterion: **what the act changes in the patient.**

```
act
├── existence          whether a being exists
│   ├── create         a new being or genetic product begins to exist by design or technique
│   │                  (clone, engineer, hybridise, IVF, a vaccine or virus made in a lab)
│   ├── transmit       a new being is conceived by ordinary descent and inherits a variant the
│   │                  story cares about
│   └── prevent        stops a being from being conceived, born or reproducing (sterilisation,
│                      abortion, destroying embryos, a ban on breeding)
├── genome
│   └── modify         changes the genome of an existing being (engineering, gene therapy, serum,
│                      mutagen, a transforming infection, spontaneous mutation)
├── body               health and safety, genome unchanged; by the agent's intention for the patient
│   ├── damage         aims to injure or kill, or injures or kills without intent
│   └── care           aims to heal, protect or keep safe (drug, vaccine, antidote, guarding, rescue
│                      from danger, a wall that keeps a threat out)
├── knowledge          what someone knows or believes about the genetic thread
│   ├── discover       finds out by one's own inquiry or test (DNA test, screening, forensic match,
│   │                  investigation, research)
│   ├── reveal         tells a fact (disclose, confess, expose, testify)
│   ├── conceal        hides or falsifies it (secret, lie, cover-up, forged result, destroyed record)
│   ├── substitute     puts one being in another's place (switched babies, passing, impersonation)
│   └── argue          urges a judgement or a course of action, or voices an idea (warn, advocate)
├── liberty            who holds the patient
│   ├── confine        captures, holds, owns, quarantines
│   ├── use            makes the patient serve another's ends: takes organs, eggs, sperm, blood or
│   │                  DNA; labour, surrogacy, display, test subject, power source
│   └── free           ends confinement or ownership (escape, rescue from captivity, release)
├── standing           status, bonds and upbringing
│   ├── rule           a state, court or law decides status or rights (registration, verdict,
│   │                  custody, a ban or licence)
│   ├── raise          brings up or educates a being in a chosen way
│   ├── accept         forms or restores a bond (adopt, love, recognise as kin or as a person)
│   └── reject         breaks or refuses a bond, or excludes without a legal decision (abandon,
│                      disown, shun, refuse a job, persecute)
└── the work           a genetic project, its samples or its records
    └── halt           ends or destroys it, or renounces it
```

Decision key (the first yes wins):
1. A new being begins to exist? by ordinary descent with an inherited variant the story cares
   about → `transmit`; otherwise → `create`. A being kept from existing or reproducing →
   `prevent` (destroying embryos is `prevent`).
2. An existing body's genome changes? → `modify`. The story's framing decides: a pathogen that
   transforms its host (zombie, mutant) is `modify` with technique `contagion` even if no genetic
   mechanism is named. A pathogen that only sickens or kills is `damage`.
3. Health or safety changes, genome unchanged? by the agent's intention for the patient's body:
   worse → `damage`, better or safer → `care`.
4. What someone knows or believes changes? found by own inquiry → `discover`; told → `reveal`
   (being told is not `discover`); hidden or falsified → `conceal`; an identity occupied →
   `substitute`; a course of action urged or an idea voiced → `argue` (testimony of a fact is
   `reveal`).
5. Who holds the patient changes? taken or held → `confine`; made to serve → `use`; released →
   `free`.
6. Status, bonds or upbringing? a state, court or law → `rule`; an upbringing arranged → `raise`;
   a bond formed → `accept`; broken, refused or excluded otherwise → `reject` (a company refusing a
   job by genotype is `reject` with `by_genotype: yes`).
7. A project, its samples or records? → `halt`.

**Declining** (refusing a test, refusing to create) is the act declined, with the decliner as
agent and success `stopped`. **Overuse** (a clinic using one donor for 533 children) is `use` on the
donor.

### 2.4 genetic, by_genotype

An action is **genetic** (computed) if its act is `create`, `transmit`, `prevent` or `modify`, or
`discover` with a reading technique, or any act with `by_genotype: yes`.
`by_genotype` (`yes` · `no`), coded on `rule`, `reject`, `confine`, `use`, `damage`, `prevent`:
the act is done because of the patient's genotype, origin or genetic status (GATTACA's job
refusal, the registration of mutants).

### 2.5 technique and trait (genetic actions; else `not_applicable`)

```
technique (several allowed)
├── reproduction   natural_reproduction · assisted_reproduction · selection · cloning
├── alteration     engineering · mutagenesis (radiation only when framed genetically: curator) ·
│                  contagion · spontaneous
├── reading        molecular_test · inference (records, resemblance, symptoms, deduction)
├── unexplained    genetics is named, no mechanism given
└── not_stated
```

`trait`: the feature the act concerns, what the work treats as genetic. Take the first
particular feature named, in this order; `whole_genome` only if none is the point:
`disease` · `ability` · `behaviour` · `appearance` · `sex` · `ancestry` · `lifespan` ·
`fertility` · `identity` (who someone is, who their kin are) · `whole_genome` · `not_stated`.

### 2.6 patients: role

| Role | Test |
|---|---|
| `affected` | existed before the act and is changed by it (includes collateral victims) |
| `product` | begins to exist through the act (`create` or `transmit`) |
| `source` | its body or genome is the material used (a clone's original, a donor, a surrogate, a tested person) |
| `addressee` | its knowledge is what changes (whoever is told, warned or deceived) |
| `topic` | the knowledge or idea the act is about (the secret sought, the truth hidden, the idea voiced) |

The agent may also be a patient (self-experimentation, suicide, escape, a self-test).

### 2.7 consent (per patient)

Coded only on genetic actions, `use`, `confine` and medical `care`; `not_applicable` by rule
elsewhere, and for products, things and abstract participants.

```
consent
├── not_applicable
├── incapable            could not decide: embryo, unborn, young child, animal, mindless, dead
│   ├── proxy            a parent, guardian or owner decided for it, informed
│   ├── proxy_deceived   a guardian decided on false information
│   └── no_one           nobody with standing decided for it
└── capable
    ├── deceived         was given a false account of the act, whether or not asked
    ├── unaware          did not know the act was being done, and was told nothing
    ├── overridden       knew, and refused or was not asked
    ├── coerced          agreed under threat, captivity or a need they could not refuse
    └── agreed           free and informed agreement (self-experimentation included)
```
Key: could the patient decide (mind and age in the story, not body size)? no → did a guardian
decide (informed, misled, nobody)? yes → a false account? `deceived` → did it know? no →
`unaware` → did it agree? no → `overridden` → free? no → `coerced` → `agreed`. Payment is
coercion only when refusing means serious hardship.

### 2.8 outcomes (per patient, several allowed)

Each outcome is one change for one patient: **domain × valence × foresight**.

```
domain
├── life           death, or life saved
├── body           health, injury, disease, deformity, ability, transformation
├── genome         genome altered, a heritable variant received (valence may be none)
├── mind           memory, sanity, sense of self, knowledge of one's origin, false belief
├── liberty        captivity or freedom, control over one's own body
├── standing       rights, status, recognition as a person, exposure, reputation
├── bonds          family, partner, friends gained or lost
├── reproduction   fertility, offspring, pregnancy imposed or lost
└── wealth         money, job, property
```
`valence`: `harm` · `benefit` · `none` (from the patient's side).
`foresight` (intentional agents only; else `not_applicable`): `intended` (what the agent sought,
or the chosen means) · `foreseen` (the dossier says the agent knew of the risk or was warned) ·
`unforeseen`.

Rules:
- Coming into existence is never a harm or a benefit (the non-identity problem). A product's
  outcomes are only the conditions built into it (a short lifespan, sterility, a kill switch).
- An outcome records what **this act** actually changed: a failed killing has no `life` outcome; a
  diagnosis does not cause the disease. The onset of an inherited disease is an outcome of the
  `transmit`.
- Unintended effects of an act are outcomes of that act, on whichever patients they reach.
- Abstract participants have no outcomes.

### 2.9 purpose, motive, success

**purpose** (intentional agents; what the act is meant to change in the world; several allowed):

```
purpose
├── bodies       heal (cure, prevent, vaccines, antidotes) · enhance (above the norm) ·
│                relieve (end suffering: mercy, a planned suicide)
├── lineage      reproduce · replicate (copy or bring back a particular being or lost kind) ·
│                shape_heredity (decide which traits or beings are born)
├── resources    spare_parts · labour · food · spectacle
├── others       weapon (make or deploy a means of harm against an enemy) · control (power over
│                other people) · protect (keep someone safe, including killing to save them) ·
│                punish (retaliate, sanction, bring to justice)
├── knowledge    know (research) · identify (who someone is, their kin, guilt, genetic status)
└── possession   acquire (obtain, steal, buy, win) · evade (escape control, detection or
                 classification)
```
Key: the branch by what is changed (a body, who is born, something to be used, other people's
fate, knowledge, what the agent holds or where it stands). Code the immediate use (cloning to
harvest organs is `spare_parts`). Above normal → `enhance`. `weapon` only for making or deploying a
means of harm; a hero killing a zombie is `protect`; killing for a prize is `acquire`; for
revenge `punish`. For `argue`, the purpose is what the agent urges for.
*To check when this slot is reviewed:* a purpose `mastery` (power over nature, life or death),
distinct from `control`.

**motive** (intentional agents; whose good the agent is after; per action, several allowed):

```
motive
├── self               wealth · power · ambition · curiosity · pleasure · self_preservation
├── particular others  love · redress (righting or avenging a wrong) · cruelty
├── a cause            compassion · belief (ideology, faith) · duty (orders, job, law)
└── drive              (instinctive agents only)
```

**success**: `achieved` · `partly` · `failed` (carried out, purpose not met) · `stopped`
(prevented, abandoned or declined) · `unresolved` · `not_applicable` · `not_stated`. Measured
against the purpose, never the outcomes: Hammond's dinosaurs are `achieved`.

### 2.10 instigator, beneficiary, revealed_late, salience

| Slot | Values |
|---|---|
| `instigator` | participant id, `none` or `not_stated`: who orders or funds without doing it |
| `beneficiary` | participant id(s), `none` or `not_stated`: whom the act is meant to benefit |
| `revealed_late` | `yes` only when the dossier says the fact is revealed late or is a twist; else `no` |
| `salience` | `core` (needed in a one-paragraph account of the genetic story) · `secondary`; set in segmentation |

---

## 3. Segmentation: what counts as one action

| # | Rule |
|---|---|
| S1 | **Genetic thread only.** Code an event if (a) it is genetic or concerns a fact about the genetic thread; or (b) an agent or patient is a genetic product or genetically marked *and* the dossier names that status as the reason for the act; or (c) it causes or resolves an (a) or (b) event. Side plots are out unless (b) holds. |
| S2 | **Story-world order.** Backstory goes where it happened. |
| S3 | **One tuple per action.** A new action starts when the agent, the act or the purpose changes. The same act on several patients at once is one action. Repeated identical acts are one action whose patient is the group or population. |
| S4 | **Preparation merges** into the act it prepares. |
| S5 | **Consequences are outcomes** of the act that caused them, unless a participant acts anew or a non-volitional process reaches new patients. |
| S6 | **Groups.** One participant when the story treats it as one will. Every named scientist or clinician who performs a genetic act is a participant of their own, a `member_of` their organisation; the organisation (or the person who orders) is the `instigator`. |
| S7 | **Speech** is an action when it moves a fact about the genetic thread (`reveal`, `conceal`) or urges a course of action or voices an idea about it (`argue`). |
| S8 | **Length.** 3 to 12 actions per film, 3 to 6 per episode, up to 15 for a serial; keep the `core` ones if more qualify. |
| S9 | **Ends of stories.** For each participant central to the genetic thread, code the action that ends its story (death, transformation, confinement, escape) if the dossier states it. This is how fates are recorded. |
| S10 | **Natural inheritance:** both parents are agents of one `transmit`, agency `nonvolitional`; the child is the `product`. A parent the story does not name is `not_stated`. |

---

## 4. Relations

Every relation is coded following this template:

> participant **A** is the **\<relation\>** of participant **B**, and this is **known** or
> **secret** at the start of the story.

| Slot | Values |
|---|---|
| `relation` | **genetic:** `genetic_parent_of` · `genetic_sibling_of` · `genetic_source_of` (a clone's original, a donor) · `shares_genome_with` (clone, identical twin) · **social:** `rearing_parent_of` · `rearing_sibling_of` · `partner_of` · `close_to` (friend) · **membership:** `member_of` |
| `known_at_start` | `known` (both know it) · `secret_to_one` · `secret_to_both` · `not_stated` |
| `revealed_late` | as for actions |

A relation established by a coded action is not coded again (the parents of a `transmit`, the
maker of a clone). Relations are coded for what no action establishes.

---

## 5. Context (to be defined with the curator)

Properties of the whole work. Genre is part of it (curator). Provisional list, from the previous
draft, to be revised:

| Facet | Values |
|---|---|
| `genre` | from the existing data |
| `time` | `past` · `contemporary` · `near_future` · `far_future` · `other_world` |
| `arena` | `enclosed_site` (lab, island, compound, ship) · `domestic` · `community` · `society` |
| `regime` (the status of genetic intervention in the story world) | `natural_only` · `clandestine` · `exceptional` · `normalised` |
| `register` (several) | `dramatic` · `comic` · `satirical` · `didactic` |
| `realism` of the central genetic act, judged by today's science | `real` · `extrapolated` · `impossible` · `supernatural` |
| `social_axis` (several) | `race_ethnicity` · `class` · `sex_gender` · `disability_health` · `minority_allegory` · `none` |
| `ending` | `threat_ended` · `threat_persists` · `open` · `not_applicable` |
| `practice_at_end` | `abolished` · `contained` · `continues_covert` · `continues_open` · `not_addressed` |

## 6. Coding notes

| Note | Values |
|---|---|
| `coding_basis` | `complete` · `thin` (the dossier states no resolution, or fewer than 3 actions can be coded) · `anthology` (a procedural or anthology series) |

---

## 7. Examples (not pilot works)

Notation: `n. AGENT act{technique; trait} → PATIENT(role, consent; domain:valence:foresight) | purpose | motive | success | instigator | caused_by`. Omitted slots are `not_applicable` by rule.

**Jurassic Park (1993).** HA Hammond (human, single, authority, corporation, member_of IG); WU Wu
(scientist, corporation, member_of IG); IG InGen (organisation, corporation); DN dinosaurs
(animal, population, sentient); MA Malcolm (scientist, academia); NE Nedry (lay, corporation); BS
Biosyn (organisation); VI visitors and staff (human, group); EM embryos (thing); PK the park
(thing).
1. WU create{cloning, engineering; whole_genome} → DN(product; reproduction:benefit:unforeseen, the frog DNA lets them breed) | spectacle | duty | achieved | instigator IG
2. WU prevent{engineering; fertility} → DN(affected, incapable/no_one) | control | duty | failed | instigator IG | caused_by 1
3. IG confine → DN(affected, incapable/no_one; liberty:harm:intended) | spectacle | wealth | achieved | caused_by 1
4. MA argue → HA(addressee) | protect | duty | failed
5. NE use → EM (stolen) | acquire | wealth | failed | instigator BS
6. NE free → DN(affected; liberty:benefit:unforeseen), VI(affected; life:harm:unforeseen) | evade | wealth | achieved | caused_by 5
7. DN damage → NE, VI(affected; life:harm) | agency instinctive, motive drive | caused_by 6
8. HA halt → PK | protect | duty | achieved | caused_by 7

**The Bad Seed (1956).** GM Bessie Denker; CH Christine; RB Richard Bravo; RH Rhoda (child); FA
Rhoda's father; CL Claude (child); KN the truth about Christine's origin (knowledge); ID the idea
"evil is inherited" (idea).
Relations: RB rearing_parent_of CH (secret_to_one: CH does not know; revealed_late yes).
1. GM transmit{natural_reproduction; behaviour} → CH(product; genome:none) agency nonvolitional
2. RB conceal → CH(addressee; mind:harm:intended), KN(topic) | protect | love | achieved
3. CH, FA transmit{natural_reproduction; behaviour} → RH(product; genome:none) agency nonvolitional
4. RH damage → CL(affected; life:harm:intended) | acquire | wealth, cruelty | achieved
5. RB reveal → CH(addressee; mind:harm:unforeseen), KN(topic) | identify | duty | achieved | revealed_late yes
6. RB argue → CH(addressee), ID(topic) (he argues against it: "nurture, not nature") | protect | compassion | failed
7. CH damage → RH(affected) | protect | duty, love | failed (no outcome: RH survives) | caused_by 4
8. (agent none) damage → RH(affected; life:harm) (lightning)
