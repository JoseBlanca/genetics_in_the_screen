# Facets for describing the works (work in progress with the curator)

> Superseded by `agents/codification/1_foundations.md` and its companions (2026-11-26). Kept as the record of the
> curator's rulings on each facet.

Part A is the event model that organises everything (participants and actions). Part B holds the
facets, which are now the vocabularies of its slots; each has a small vocabulary plus "none". Nothing changes in the data until all facets are settled; then the current
themes are restructured in one pass. Values may be revised once the open coding
(agents/tag_discovery/open_codes_*.json) shows what real titles need.

# Part A. The event model (draft 2026-11-24, curator's proposal)

A story is coded as **participants** (who and what takes part, with stable traits) and an ordered
list of **actions** (what happens: these are the story beats). Every action has the same
structure: an agent does something to a patient, with or without consent, for a purpose; the aim
is achieved or not, and the action has outcomes for each patient. Modelled on semantic roles
(Fillmore's case grammar) and on the agent-patient dyad of moral psychology (Gray and Wegner).
The facets of Part B become the vocabularies of the slots; the work-level descriptions (who the
victims are, whether a creation is both victim and victimiser, how often consent is absent) are
computed from the actions. Only what is not an action stays a work-level facet (setting, tone,
scale, point of view, real-world anchor, moral question).

## A1. Participants

One record per character, group or thing that acts or is acted on. Minor characters are grouped
(the villagers, the town).

```
participant
  id            short label (victor, creature, villagers)
  kind          see the tree below
  affiliation   facet 10 (individuals and organisations)
  close_one_of  another participant's id, if family, partner or friend (empty otherwise)
  traits        scientists: facet 11 (motive, ethics, role, life outside the work)
                created or changed beings: facet 2 (created being kind), facet 12 (agency)
```

```
kind
├── human
│   ├── individual
│   │   ├── scientist        scientist, doctor, technician
│   │   └── layperson        no scientific training
│   └── collective
│       ├── organisation     a company, army, state, church... acting as such (type from facet 10)
│       ├── social_group     people defined by their genes, race or class (the "invalids")
│       ├── descendants      future generations
│       └── public           a crowd, a town, humanity at large
├── created_being            made by an intervention (kind from facet 2)
├── non_human
│   ├── animal               an existing animal (altered or not)
│   ├── plant
│   ├── microorganism        an existing one; an engineered pathogen is a created_being
│   ├── environment          an ecosystem, crops, the planet
│   └── alien
└── nature                   only as agent of natural processes (inheritance, mutation)
```

Change to settled facets: `organisation` is now a participant that can act (the company orders
the work), instead of only an affiliation; to confirm with the curator.

## A2. Actions

One record per morally relevant event, in story order; typically 5 to 15 per work.

```
action
  n             order in the story
  agent         participant id(s)
  act           see A3
  patient       participant id(s) acted on (an existing being that is changed is a patient)
  product       participant id of a being made by the act (a clone, a hybrid); empty otherwise
  consent       per patient: facet 6
  purpose       facet 3 for genetic acts; for other acts: revenge, protection, escape, profit,
                concealment... (open list in the pilot)
  aim_achieved  facet 7
  outcomes      list of {participant, valence: harm | benefit, intended: yes | no (from the
                agent's view), domain: see A4}
```

## A3. Action vocabulary (draft)

Top level: what the act works on. Valence is not part of the act (killing in self-defence and
killing for revenge are both `kill`); it is in the outcomes.

```
act
├── genetic                 acts on genes (values = facet 1, minus the natural processes)
│   ├── genetic_engineering, gene_modification, cloning, breeding_selection,
│   ├── reproductive_technology, genetic_testing, dna_identification,
│   └── pathogen_engineering, mutagen_exposure
├── natural                 no one acts (agent = nature)
│   ├── inherit             a trait or disease passes to offspring
│   └── mutate              a natural mutation appears
├── physical                acts on bodies or things
│   ├── kill
│   ├── injure              attack, wound, mutilate
│   ├── infect              spread a disease (a person, a pathogen, a zombie)
│   ├── confine             capture, imprison, enslave
│   ├── release             free from confinement
│   ├── escape              the agent frees itself
│   ├── rescue              save from danger
│   ├── treat               non-genetic medical care
│   ├── destroy             a thing: the lab, the research, the stock of embryos
│   └── harvest             take organs, tissue or blood
├── social                  acts on relationships, status or power
│   ├── order               commission or command the work
│   ├── take_over           seize the work or the creation from its maker
│   ├── exploit             use as labour, weapon or product
│   ├── discriminate        rank or exclude by genes
│   ├── persecute           hunt, harass, attack as a group
│   ├── reject              abandon, disown, refuse to accept
│   ├── accept              adopt, love, recognise as a person
│   ├── rebel               turn against makers or masters
│   └── regulate            ban, license, legislate
└── epistemic               acts on knowledge
    ├── investigate         look for the truth
    ├── discover            learn the truth (the clone learns what she is)
    ├── reveal              make the truth known (expose, whistleblow)
    ├── conceal             hide the truth, cover up
    └── deceive             make someone believe something false
```

In the pilot, coders may add `other: <verb>` when nothing fits; the vocabulary grows from those.

## A4. Outcome domains

Harm and benefit fall in the same domains, so damage (facet 5) becomes the harm side of one tree.
The benefit side is new.

```
domain              harm                          benefit
├── bodily
│   ├── life        death                         life given or saved
│   ├── health      disease                       cure
│   └── body        deformity                     ability, enhancement
├── personal
│   ├── identity    loss or confusion             self-knowledge, a self accepted
│   ├── autonomy    taken                         freedom gained
│   └── relationships broken                      formed or restored
├── social
│   ├── status      discrimination                equality, recognition
│   └── social_order reshaped or subjugated        improved
└── ecological      harm to species, ecosystems   species restored
```

## A5. Example (Frankenstein, simplified; reanimation is not genetic, used only to show the shape)

```
participants: victor (scientist, independent; ambition, indifferent, creator, work_only)
              creature (created_being: novel_being/humanoid; independent, rebellious)
              elizabeth (layperson, close_one_of victor)   villagers (public)
actions:
1 victor  —create→  product creature   purpose knowledge  achieved
          outcomes: creature harm unintended identity
2 victor  —reject→  creature           outcomes: creature harm intended relationships
3 villagers —persecute→ creature       outcomes: creature harm intended autonomy
4 creature —kill→ elizabeth            purpose revenge  outcomes: elizabeth harm intended life;
                                        victor harm intended relationships
```

Computed: victims = creature, elizabeth (close_ones), victor (practitioner); the creature is both
agent of harm and harmed patient (victim and victimiser).

## A6. Mapping of Part B facets to the model

| Facet | Becomes |
|---|---|
| 1 genetic element | act/genetic and act/natural |
| 2 created being | kind of a product participant |
| 3 purpose | action purpose (genetic acts) |
| 4 victim | computed: patients with a harm outcome, classified by kind and relation |
| 5 damage | outcome domains, harm side |
| 6 consent | action consent |
| 7 aim achieved | action aim_achieved |
| 8 outcome | action outcomes (valence, intended) |
| 9 agent | participant kind of the action's agent |
| 10 agent affiliation | participant affiliation |
| 11 scientist | participant traits |
| 12 creation agency | participant traits |

# Part B. Facets (the slot vocabularies)

## 1. Genetic element (settled 2026-11-23)

What genetic phenomenon or technique does the story involve?

| Value | What it covers | From current themes |
|---|---|---|
| `genetic_engineering` | creating or modifying an organism's genome by design, including synthetic organisms | genetic_engineering |
| `gene_modification` | changing the genes of an existing living individual, for any aim (gene therapy is this with the aim of curing; the aim goes in its own facet) | gene_therapy |
| `cloning` | making a genetic copy of an organism or person | cloning |
| `breeding_selection` | controlling who reproduces: breeding programmes, eugenic selection, sterilisation | part of eugenics |
| `reproductive_technology` | IVF, donor conception, artificial wombs, embryo selection | donor_conception |
| `genetic_testing` | reading a genome of any being: screening, prediction, sequencing, analysis | genetic_testing |
| `dna_identification` | identifying a person by DNA | dna_identification |
| `pathogen_engineering` | making or modifying a pathogen | engineered_pathogens |
| `mutagen` | an agent that changes the genes without design: a serum, virus, chemical or radiation (radiation counts only when the story frames it genetically) | new |
| `inheritance` | natural heredity: traits, family resemblance, hereditary disease | heredity, genetic_disease |
| `natural_mutation` | mutation that nobody causes, including evolution | part of mutants, evolution |

Where the other current themes go: created being (hybrids_chimeras, mutants, zombies, resurrected
species); aim or progress (human_enhancement, de_extinction, regeneration); victim and consent
(human_experimentation, animal_experimentation); damage (pandemic, bioweapon as use,
genetic_discrimination); moral question (nature_nurture, religion); real-world anchor (nazi,
real_science); setting (post_apocalyptic); aim of a society (eugenics).

## 2. Created being (settled 2026-11-24)

What being does the genetic element produce or change? Values describe what the being is, never
what it does or how the story judges it: "monster" is out (curator), because it mixes the kind of
being with its actions. Frankenstein's creation is both victim and victimiser; that belongs to the
facets on the creation's agency and on victims. A neutral `creature` replaces it.

Design rules (curator, modelled on biological ontologies): a hierarchy in which each level uses one
criterion and sibling values are mutually exclusive; each being gets exactly one leaf (a work can
list several beings). Values say what the being is, never what it is for (that is the purpose
facet) nor how it was made (facet 1) nor what it does. Pathogens are microorganisms here; their
effects belong to other facets.

```
created_being
├── human_derived
│   ├── human_clone        a genetic copy of a person
│   ├── designed_child     a person whose genome was chosen or engineered before birth
│   ├── human_hybrid       a person mixed with another species (animal, alien)
│   └── altered_human      a living person whose genome was changed after birth
├── non_human_derived
│   ├── animal_clone       a copy of an existing animal
│   ├── resurrected_species an extinct species brought back
│   ├── non_human_hybrid   a mixture of non-human species
│   └── altered_organism   an existing non-human species changed
│       ├── altered_animal
│       ├── altered_plant
│       └── altered_microorganism
└── novel_being            no existing species as template
    ├── humanoid
    └── non_humanoid
```

Key, in this order: (1) no single existing species as template → novel_being; (2) human-derived
or not; (3) an identical copy → clone (a copy of a living or known individual; an extinct species
→ resurrected_species); (4) humans: genome set before birth → designed_child; (5) a mix of
species → hybrid; (6) otherwise altered. "Mutant" is not a value: the state is altered, the
process (natural mutation, mutagen) is in facet 1. Enhanced, impaired or transformed are not
values: what a being is for goes in the purpose facet, and harm in the damage facet.

## 3. Purpose (settled 2026-11-23)

What is the intervention meant to do? Distinct from the practitioner's motive (why the person acts:
profit, power, love, curiosity; already recorded per practitioner): a cure can be pursued for
profit. Values are not exclusive.

| Value | What the intervention is meant to do |
|---|---|
| `cure` | treat or prevent disease or disability |
| `enhancement` | give abilities beyond the normal |
| `weapon` | use as a weapon or armed force, for attack or defence (the valence is in the practitioner's motive) |
| `replacement` | copy or replace a person: a lost child, a dead partner, the self |
| `spare_parts` | supply organs or tissue |
| `labour` | produce workers or servants |
| `reproduction` | let someone have a child |
| `population_improvement` | improve a population by controlling who is born (eugenics) |
| `resurrection` | bring back the extinct or the dead |
| `food_production` | crops, livestock, food |
| `knowledge` | find out, experiment for its own sake |
| `identification` | find out who someone is or who their relatives are |
| `spectacle` | entertain or exhibit: theme parks, novelties |

## 4. Victim (settled 2026-11-23)

Who bears the cost of the genetic intervention? One value per victim; a work can list several.

```
victim
├── created_being           a being that exists because of the intervention (clone, hybrid, designed child, novel being), human or not
├── human
│   ├── test_subject        a person experimented on or altered, who is not a created being
│   ├── practitioner        the scientist or sponsor
│   ├── close_ones          the practitioner's family, partner or friends
│   ├── social_group        people disadvantaged as a group (the "invalids", a race, the unmodified)
│   ├── future_generations  descendants who inherit the consequences
│   └── public              bystanders, a town, humanity at large
├── non_human
│   ├── animal              animals used, altered or harmed (an existing animal that was altered stays an animal: the apes)
│   └── environment         ecosystems, crops, the planet
└── none                    no one bears a cost (explicit, so the facet is visibly coded)
```

Key, in this order: created being (made by the intervention: Dren, the clones) → practitioner →
close ones → test subject → future generations → social group → public. An existing being that
was altered is not a created being here: a person is a test subject, an animal is an animal.
## 5. Damage (settled 2026-11-23)

What kind of harm does the genetic intervention cause? Only the harm: who suffers it is the victim
facet, how it ends is the ending facet. A work can have several values (a zombie: deformity and
autonomy).

```
damage
├── bodily
│   ├── death           people or beings die
│   ├── disease         illness, infection, an outbreak
│   └── deformity       the body is disfigured, transformed or degenerates
├── personal
│   ├── identity        loss or confusion of identity (the clone who learns what she is)
│   ├── autonomy        will or freedom taken: confinement, control by others, compulsion, a mind taken over
│   └── relationships   a family or couple broken by the intervention
├── social
│   ├── discrimination  people ranked or excluded by their genes
│   └── social_order    a society reshaped or subjugated: eugenic states, genetic castes, a takeover
├── ecological          harm to species, ecosystems, crops
└── none
```

## 6. Consent (settled 2026-11-24)

Did the subjects of the intervention agree to it? One value per subject; a work can list several.

```
consent
├── given
│   ├── informed      agreed knowing the risks (includes self-experimentation: Jekyll, The Fly)
│   └── uninformed    agreed, but deceived or not told the risks
├── not_given
│   ├── coerced       forced, or with no real choice (prisoners, captives, desperate patients)
│   ├── unaware       did not know it was happening (secretly dosed, a "vaccinated" town)
│   └── impossible    could not consent: embryos, the unborn, animals, created beings at their making
└── none              nobody is subjected to anything (identification only, natural inheritance)
```

Key, in this order: agreed? → if yes, told the truth? (no → uninformed) → if not agreed, did they
know? (no → unaware) → could they have agreed at all? (no → impossible) → otherwise coerced.
Self-experimentation is `informed`, not a value of its own (curator); the scientist as victim is
already in the victim facet (`practitioner`).

## 7. Aim achieved (settled 2026-11-24)

Does the intervention reach its aim (the aim is the purpose facet)? One value per intervention.

```
aim_achieved
├── achieved            the aim is reached (the villain's weapon works, the clone is born)
├── partly_achieved     reached only in part, or only for a while (kept for now; revisit after the first coding rounds)
├── not_achieved        it doesn't work
└── none                no aim pursued (natural inheritance, a mutation nobody caused)
```

## 8. Outcome (settled 2026-11-24)

Is the result good or bad, and was it meant? Several values per work. "Mixed" is not a value: it is
computed (at least one benefit and one harm value). What kind of harm is the damage facet; who
suffers it is the victim facet.

```
outcome
├── benefit
│   ├── intended        the good that was sought (a working cure)
│   └── unintended      an unforeseen good
├── harm
│   ├── intended        the harm that was sought (the villain's bioweapon)
│   └── unintended      an unforeseen harm (Jurassic Park's escaped dinosaurs)
└── none                no consequence worth noting
```

Points of view (curator): intended or unintended is judged from the agent who acts; benefit or
harm from whoever or whatever receives the consequences. Examples: villain with a bioweapon =
achieved + harm/intended; a cure that creates zombies = not_achieved + harm/unintended.

## 9. Agent (settled 2026-11-24)

Who acts with moral weight: who carries out the intervention, and who causes harm or benefit.
With the victim facet it forms the agent-patient pair of the dyadic model of morality (Gray and
Wegner; curator). A work lists every agent. Frankenstein's creature is agent and victim at once
(victim-and-victimiser profile: created_being in both facets). Who did the intervention is the
scientist's role (creator); who did what to whom, in order, is in the beats. Organisations are
the agent affiliation facet (an executive = layperson + corporation). This merges the former
perpetrator proposal.

```
agent
├── human
│   ├── individual
│   │   ├── scientist     scientist, doctor, technician (refined by facet 11)
│   │   └── layperson     no scientific training (a parent, an executive, a teenager with a kit)
│   └── public            people acting as a crowd or society: a mob, a persecuting town
├── non_human
│   ├── created_being     the being made or changed by the intervention
│   └── alien
├── nature                nobody acts: inherited disease, a natural mutation
└── none
```

## 10. Agent affiliation (settled 2026-11-24)

What organisation, if any, does the agent act for? Close to the existing practitioner `affiliation`
field, so it can be derived from the data (government renamed civil_government; `other` to be reviewed).

```
agent_affiliation
├── independent          acts on their own account
├── organisation
│   ├── corporation
│   ├── military         armed forces, defence agencies
│   ├── civil_government civilian state, agencies, eugenic states
│   ├── academia         universities, research institutes
│   ├── medical_institution hospitals, clinics, research hospitals
│   ├── criminal         syndicates, terrorists
│   └── religious        churches, cults
├── unknown              an organisation is implied but not identified
└── none                 no agent
```

Key: the organisation that employs the agent for this work wins (a military doctor is military).
academia and medical_institution stay separate (curator); where they overlap, an institution that
treats patients is medical_institution (a research hospital), otherwise academia.

## 11. Scientist (settled 2026-11-24)

Coded per scientist (agent = scientist). Haynes's types mix criteria (goal, attitude, loss of
control, plot role, comic register), so they are not values: they are profiles computed from these
sub-facets and others. Loss of control is not a sub-facet (curator): it is unintended harm in the
outcome facet, the creation's agency facet, or a beat ("the work is taken over").

a. Motive: what does the person seek for themselves, or whom do they serve?
Purpose (facet 3) is what the intervention does in the world; motive is the person's drive. Values
that were really purposes (mastery, humanity, knowledge) were removed.

```
curiosity      the wish to know, or to see if it can be done
ambition       fame, recognition, being first, surpassing limits
wealth         money
power          control over others
compassion     the welfare of people in general
love           a particular person (a wife, a daughter)
belief         an ideology or faith: a vision of what humanity should be
duty           it is their job, or they were ordered to
coercion       forced: a captive, under threat
revenge
not_shown
```

b. Ethics: how do they weigh people against the work?

```
scrupulous     respects limits, refuses to cross lines
conflicted     crosses lines but struggles or regrets it
indifferent    people do not enter the reckoning
cruel          seeks or enjoys the harm
```

c. Role in the story: what do they do in the plot?

```
creator        makes or changes the being or the technology
investigator   uncovers what happened (detective, forensic scientist)
fighter        fights, flees or rescues (action scientist)
opponent       resists the system they belong to (whistleblower, insider saboteur)
bystander      present but not driving events
```

d. Life outside the work (curator: scientists are often shown as wholly absorbed by the work)

```
balanced       has a life beyond the work: family, friends, interests
sacrificed     neglects or loses relationships for the work (the unfeeling scientist)
work_only      the work is the whole person; no life outside it is shown or wanted (the obsessive)
not_shown      the story does not show enough of them to tell
```

Derived profiles: alchemist = ambition or curiosity + indifferent + work_only; power maniac = power; amoral = curiosity +
indifferent; idealist = compassion + scrupulous; helpless = unintended harm or the work-taken-over
beat; heroic adventurer = fighter; detective = investigator; against authority = opponent;
company or military scientist = duty + corporate or military affiliation; saving a loved one =
love; ordinary professional = scrupulous, no extreme motive; stupid virtuoso = comic tone; unfeeling = sacrificed.

Motive replaces (when the data are restructured) the current research_purpose field
(benevolent/malevolent → ethics and outcome; commercial/military → affiliation).

## 12. Creation agency (settled 2026-11-24)

Does the being made or changed by the intervention act on its own, and how? Covers created beings
and existing beings that were changed (Caesar). A being can take several values as it changes
along the story (Frankenstein's creature: independent and rebellious); the order is in the beats.

```
creation_agency
├── inert            does not act: a crop, an embryo, a sample, a product
├── instinctive      acts by nature, with no intentions towards anyone: dinosaurs, a virus, a zombie
├── willed           has a mind of its own
│   ├── obedient     does what its makers want (soldier clones, servants)
│   ├── independent  seeks a life of its own without fighting its makers
│   └── rebellious   turns against its makers or against humanity
└── none             no being is made or changed
```

Key: acts? (no → inert) → intentions? (no → instinctive) → does what its makers want? (obedient)
→ turns against them? (rebellious, otherwise independent).

## General rules for all facets

- Every facet has an explicit `none`, so an uncoded facet is distinguishable from an empty one (curator).
- Values say one thing only: what a being is, what an intervention is for, who suffers... never mixed.

## Facets still to discuss

point of view, society's response, scale,
moral question, ending, real-world anchor, setting, tone.
