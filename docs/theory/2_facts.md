# Coding genetics stories, 2: facts (draft 13, 2026-12-11; stage 1, 1b, stopped-run and stage 2 fixes)

Fact coding. What happens in the work, with no judgement of it. Read `1_foundations.md` first
(principles, evidence rules, glossary). A work is coded in five parts:

| Part | What it is |
|---|---|
| **participants** (§1) | the entities; they appear in actions and relations |
| **actions** (§2) | what happens, coded with the action template, in story-world order |
| **relations** (§4) | what holds between two participants, coded with the relation template |
| **context** (§5) | properties of the whole work (to be defined) |
| **coding notes** (§6) | the quality of the evidence |

---

## 1. Participants

A participant is anything that participates in an action (agent, patient, instigator, beneficiary),
or in a relation with another participant (a biological parent, a rearing parent, a clone's
original). Characters who take part in no coded action or relation are left out, however important
they are to the plot (the romantic lead of an outbreak film, the detective of a heist subplot). A
participant can be a single character, a group or organisation acting as one, a population, a thing
(a sample, a vaccine, a project), a piece of knowledge, an idea or a practice (§1.2). Agentless
causes (a spontaneous mutation) are not participants: their agent is `none`. When the dossier
implies a performer without naming it (the programme's scientists), code it as a group participant
of the right expertise, `member_of` its organisation.

Traits describe a participant from its **first appearance in the story world** (not in the
telling), and they **can change** as the story goes on: character development is a major feature of
these stories (Brundle goes from `kind: human`, `hybrid: no` to `kind: human, animal`, `hybrid:
yes`; Caesar gains a mind like a person's; a scientist leaves the company). Each trait has a
starting value and, if it changes, a list of later values. Each change records:

| Field | Values |
|---|---|
| `value` | the new value |
| `after` | the `order` of the last action before the change: when it happens, not why |
| `because_of` | the actions that contribute to it (a list of `order` numbers, often several), and/or `development` (the character's own inner development), or `not_stated` |

Example: the creature's `mind` goes from `sentient` to `person` after action 3, because of actions
2 and 3 (he is rejected, he learns language by watching a family) and `development`. A single
action is named only when the dossier points to it.

What finally becomes of a participant (death, transformation, captivity, freedom, a reward) is an
outcome of the action that ends its story (§3, S9).

### 1.1 Traits of concrete participants

| Trait | Values |
|---|---|
| `kind` (one or more) | `human` · `animal` · `plant` · `microbe` · `alien` · `machine` · `supernatural` · `environment` (an ecosystem, crops, a planet) · `thing` (sample, serum, vaccine, record, lab, project; embryos are beings, not things) · `contested` (the story deliberately leaves open what it is), with the candidates listed after it (Deckard, a man or a replicant: `contested`, `human`, `machine`). Several values for a being made of several kinds (Dren: `human`, `animal`) |
| `hybrid` | `yes` · `no` · `not_applicable`: the story presents its genome as a mix of species (one transgene is not enough). Independent of `kind`: a hybrid of two animals is `kind: animal`, `hybrid: yes` |
| `collectivity` | `single` · `group` (a few, individually distinguishable) · `organisation` (a structured body acting as one will: company, army, state, church; a species ruling a state) · `population` (not individually distinguishable: the clones, the infected, the 533 children, humanity; a species as a kind of being) |
| `origin` | how it came to exist: `natural` · `assisted` · `selected` · `cloned` · `engineered` · `assembled` (made from parts of bodies: corpses joined and reanimated) · `contested` (the story deliberately leaves it open) · `not_stated` · `not_applicable`. Always coded, also when its making is a coded action; a member of a created population takes the population's origin |
| `genetic_status` (several allowed) | what the story makes genetically distinctive about it. **copy** (shares its genome with another being): `clone` (made as a copy) · `identical_twin` (a natural copy). **variant** (carries a genetic difference the story cares about): `disease_variant` (hereditary disease, carrier status, a predicted risk) · `trait_variant` (a non-disease trait: a power, a talent, a temperament, designed traits). `lineage` (belongs to a line or group the story treats as heritably distinct: a royal bloodline, a cursed family, a "race" in hereditarian films) · `none` · `not_applicable` |
| `variant_origin` (variants only) | `inherited` (received from its parents) · `new_mutation` (a new natural mutation, not inherited: the X-Men) · `induced` (produced by an intervention: a serum, gene therapy, engineering) · `not_stated` · `not_applicable` |
| `knows_origin` (beings whose origin or genetic status the story makes an issue: clones, products, switched or donor-conceived children, carriers) | `yes` · `no` · `not_applicable`: does the participant know what it is or where it comes from? Changeable: the change from `no` to `yes` is the turn of many stories (*The Island*, *Moon*, *Starbuck*'s children) |
| `mind` | `person` · `sentient` (feels, does not reason) · `non_sentient` · `contested` (the story leaves it open) · `not_applicable` |
| `life_stage` | `unborn` · `child` · `adolescent` · `adult` · `mixed` · `not_applicable` (as the story presents it, not by body or calendar age: the two-week-old Jem'Hadar is an adolescent) |
| `sex` | `female` · `male` · `intersex` · `mixed` · `not_stated` · `not_applicable` (biological) |
| `gender` | coded only when it differs from `sex` or is at issue (a boy raised as a girl): `woman` · `man` · `other` · `mixed` (as presented and raised) |
| `expertise` (several) | `scientist` · `clinician` · `investigator` (police, forensic, journalist) · `authority` (official, executive, judge, officer) · `operative` (agent, soldier, enforcer) · `legal` (lawyer, judge acting as a jurist) · `engineer` (builds machines or systems, not living beings) · `lay` · `not_applicable`. Key: `clinician` if the character treats or tests patients; add `scientist` if shown doing research; add `authority` if they run the organisation (the IVF geneticist who designs embryos for clients: `clinician`, `scientist`) |
| `affiliation` | the organisation the participant acts for: `independent` (a professional working on their own account: a lone scientist, a private detective) · `family` (only when the family acts as a body: a family firm, parents who commission a child) · `corporation` · `military` · `civil_government` (civilian state bodies, including intelligence services) · `academia` · `medical_institution` · `criminal` · `religious` · `community` (a clan, tribe or village acting as a body) · `unknown` (an organisation exists but the story does not say which) · `not_applicable` (acts for no organisation: most lay people, children, animals, things). A lay person living with a family is `not_applicable`, not `family` |
| `real_person` | `yes` (a historical person portrayed: Mengele, Watson, Franklin) · `no` |
| `narrative_role` | the participant's place in the story's structure, not a judgement of it: `protagonist` (whose story it is; several allowed) · `antagonist` (who opposes the protagonist) · `supporting` · `minor` · `not_applicable` (things, abstract participants). Can change (in *28 Weeks Later* Don goes from protagonist to antagonist) |
| `life_outside_work` (scientists and clinicians; curator: they are often shown wholly absorbed by the work) | `balanced` · `sacrificed` (loses relationships to the work) · `work_only` · `not_stated` |
| `attitude_to_own_work` (scientists and clinicians; can change) | how the character regards their own genetic work, as a fact of the plot, apart from the work's judgement: `committed` · `doubting` (has misgivings but goes on) · `regretful` (repents of it, whether or not they act on it) · `not_stated` |
| `method` (scientists; curator, 2026-12-11) | how the character does science, as the plot shows it: `rigorous` (patient, methodical, makes no claim before the evidence) · `intuitive` (leaps ahead, believes before the evidence, reasons from hunches) · `not_stated`. *Life Story*: Franklin `rigorous`, Watson `intuitive` |
| `manner` (individuals with a person's mind) | does the character keep to social conventions? `conventional` · `eccentric` (odd, out of step with norms: the professors of *Ball of Fire*) · `not_stated` |
| `practical_sense` (idem) | can the character cope with ordinary life? `practical` · `unworldly` (brilliant in their field, inept or absent-minded outside it) · `not_stated` |
| `warmth` (idem) | how does the character relate to people emotionally? `warm` · `cold` (detached, unemotional, treats people as objects) · `not_stated` |
| `fixation` (idem) | how single-minded is the character about a goal? `balanced` · `obsessive` (one goal above everything else) · `not_stated` |
| `mental_state` (idem) | is the character's mind sound? `sound` · `unstable` (deranged, paranoid, breaking down) · `not_stated` |

The five portrayal traits (`manner` to `mental_state`; curator, 2026-11-27) describe how a character
is shown, not whether the work approves of it: a cold scientist can be the hero, an eccentric one the
villain. They are coded when the plot as told in the dossier states or clearly shows them, **or**
when the dossier characterises how the work presents the character ("Seth Brundle, a brilliant but
eccentric scientist"; "described as brilliant, but mentally unstable"; "she is cold and
transactional"), and they can change (Brundle goes from `sound` to `unstable`). Each filled trait
records its basis in `trait_basis`: `plot` (an event or a line shows it) or `label` (a
characterisation in the dossier, with its source tag quoted in `evidence`). A label is the only
reading allowed in the fact coding, and only for these five slots (curator, 2026-12-11, after stage 1:
the dossiers describe characters mostly by labels, and the traits were almost always empty).
`not_stated` when the dossier gives neither. A label counts only when the dossier cites a source for
it (a source tag such as `[wikipedia_en]` or a review); an untagged characterisation by the
dossier's writer is not used. Stereotypes such as the mad scientist or the stupid virtuoso are not
values: whether they appear is a result of the analysis. But a sourced stereotype label fills the
traits it states (stage 1b, 2026-12-11): "a mad scientist" → `mental_state: unstable`; "an
absent-minded professor" → `practical_sense: unworldly`; a label that states no trait fills none. Arrogance and hubris are judgements
(hubris is computed from `foreseen` harms); courage shows in the actions.

The curator's created-being tree is recovered from kind, hybrid, origin and genetic status.
"Monster", "mutant", "clone", "zombie" and "super-soldier" are not values.

### 1.2 Abstract participants

| Kind | What it is | Examples |
|---|---|---|
| `knowledge` | something known or sought | the secret of life, a formula, a genome, the truth about someone's origin |
| `idea` | a claim about heredity | evil is inherited; genes are destiny; racial purity; you are more than your genes |
| `practice` | a technique as a whole, coded when something is done to it as a whole, and always when the work's world has a genetic regime (`regime` coded in §5), so that its fate can be recorded in `practice_at_end` (stopped run, 2026-12-11) | cloning banned by law; eugenics abolished; the registry and selection of *GATTACA* |

They fill action slots like any participant (Frankenstein `discover` → the secret of life; a law
`rule` → cloning). An idea voiced or argued is the `topic` of the action that voices it (§2.6). A
work also lists the **ideas it is built to test**, even when no action names them: in *Trading
Places* no one argues "breeding decides", but the swap is built to test it.

A question of heredity that the story tests is coded **once**, as one idea in its asserting form,
"heredity decides X" (breeding makes the man; evil is inherited; animal nature will out), whatever
the characters believe; the characters' positions for or against it are `argue` actions with their
`stance`, and the story's answer is `borne_out`. An experimenter who sets out to prove that heredity
does *not* matter (*Alraune*) is arguing against the idea, not holding a separate one. An idea that
a made being's inherited nature will resurface (animal nature, violence in its genes) claims `mind`;
`natural_order` is kept for claims about meddling with heredity itself.

Ideas are named in a few words, as the story puts them, and classified so that they can be compared
across works (curator: by what they claim, from the work's own point of view, not by whether they
are good science; a film is not a research paper):

| Slot | Values |
|---|---|
| `claim` | what the idea says heredity decides: `health` (diseases of the body and their risks) · `body` (appearance, physical abilities, lifespan) · `mind` (character, intelligence, talent, behaviour, criminality, insanity and mental illness) · `group` (the worth or rank of races, classes, bloodlines; purity; eugenic improvement) · `identity` (who someone is or who their kin are: a clone is the same person, blood ties make a family) · `natural_order` (claims about meddling with heredity itself: it is wrong, it cannot be controlled, life finds a way) |
| `polarity` | `asserts` (heredity does decide it) · `denies` (it does not: upbringing, will or chance decide). For `natural_order`: `asserts` = meddling with heredity is wrong, or cannot be controlled · `denies` = heredity can be, or may rightly be, mastered |

Ideas also have the fact slot `borne_out`: do the story-world events bear the idea out? `yes` · `no` ·
`mixed` · `open` (the story leaves it undecided) · `not_tested` (voiced, but nothing in the story
tests it). *Trading Places*, "breeding decides": `no` (Valentine thrives, Winthorpe falls apart).
When `borne_out` is `no` or `mixed`, `decided_by` records what the story shows deciding it instead
(several allowed): `upbringing` (how the being was raised or taught) · `circumstances` (the
situation it is put in: wealth, opportunity, treatment by others) · `will` (the being's own effort
or choice) · `chance` · `not_stated`; `not_applicable` otherwise. *Trading Places*: `circumstances`;
*GATTACA*, "genes decide what one can achieve": `will`.
*The Bad Seed*, "evil is inherited": `yes`. Whether the **work endorses** the idea is a separate
question for the value judgement analysis: usually it follows `borne_out`, and the cases where it does
not are findings.

---

## 2. Actions

Every action is coded following this template:

> an **agent** does an **act** to a **patient**, with or without **consent**, for a **purpose**
> (and out of a **motive**), with more or less **success**; and the action has **outcomes** for
> each patient.

```
action
  order · caused_by · backstory         when; the earlier action it responds to; before the story
  agent(s) · agency                     who is responsible, and whether they will it
  act · stance · technique · trait      what is done
  by_heredity · by_omission · defies · expression
  patient(s), each with role · consent · outcomes (domain, valence, foresight)
  purpose · motive · success            what for, why, and whether it worked
  instigator · beneficiary              who ordered it; whom it is meant to benefit
  revealed_late
```

**Naming the act.** An act is named by the change the agent brings about in the patient; what the
agent intended goes in purpose and foresight. Nedry disables the fences to escape: the dinosaurs are
freed, so the act is `free`, with purpose `evade` and foresight `unforeseen`. The one exception is
the body branch (§2.3), where the agent's intention for the patient's body decides between `damage`
and `care` (an amputation that saves a life is `care`).

### 2.1 order, caused_by

`order`: the action's place in the story-world chronology (1, 2, 3...). When the dossier gives no
chronology for two actions, they may share an order number. `caused_by`: the `order` of the earlier
action this one is a consequence of or a response to (the rescue of the clones responds to their
confinement), or `none`. `backstory`: `yes` when the action happens before the first scene of the
story as told (the war that made the world, the experiment that made the hero), whether it is shown
in flashback or only told; else `no`. World-level stories (the world was already like this) depend
on it.

### 2.2 agent and agency

`agent`: the participant(s) the story holds responsible; `the_work` for narration, title cards and
epilogue text that state a view (only with `argue`, `reveal`; an explicit statement by the work, such as a prologue arguing a thesis: agency `intentional`, motive `belief`, and its judgement is `endorsed`); `contested` when the story leaves
deliberately open who did it (*Defending Jacob*: Jacob or Patz), listing the candidates;
`not_stated` (the story does not name who); or `none` (no cause). Several agents only when they act
together. A subordinate who only executes (a henchman, a set-on dog) is not coded: whoever ordered
it is the agent. Whoever orders or funds the work of someone who decides how to do it is the
`instigator`.

| `agency` | Definition |
|---|---|
| `intentional` | acts with deliberation (people, created beings that plan) |
| `instinctive` | goal-directed without deliberation: animals, zombies, programmed creatures |
| `nonvolitional` | causes the effect without any will: a pathogen, a substance, parents who pass on a variant without knowing of it |
| `none` | no participant causes it: spontaneous mutation, lightning |
| `not_stated` | the dossier names an agent but does not say whether it acted deliberately |
| `contested` | the story leaves open whether it was deliberate (an accident or not) |

Key: a cause? no → `none`; pursues a goal? no → `nonvolitional`; deliberates? no →
`instinctive`; else `intentional`.
Rules: for `instinctive`, purpose, success and foresight are `not_applicable` and motive is
`drive`. For `nonvolitional` and `none`, purpose, motive, success and foresight are
`not_applicable`. For a contagion the pathogen is the agent, not the infected host. An accident is
an intentional act with an `unforeseen` outcome, coded on that act: an infection that an accident
causes (a scientist infected by a spill, a keeper bitten during an experiment) is an outcome of the
act in which the accident happens; the later spread, from one host to the next, has the pathogen as
agent (stopped run, 2026-12-11). Harm caused by what an agent
failed to do (negligence) is coded with `by_omission` (§2.4).

### 2.3 act (19 leaves in 7 branches)

Level-1 criterion: **what the act changes in the patient.**

```
act
├── existence          whether a being exists
│   ├── create         a new being or genetic product begins to exist by design or technique
│   │                  (clone, engineer, hybridise, IVF, a virus, vaccine or enzyme made in a
│   │                  lab; not a drug or other chemical substance: §2.4)
│   ├── transmit       a new being is conceived by ordinary descent and inherits a variant the
│   │                  story cares about
│   └── prevent        stops a being from being conceived, born or reproducing (sterilisation,
│                      abortion, destroying embryos, a ban on breeding)
├── genome
│   └── modify         changes the genome of an existing being (engineering, gene therapy, serum,
│                      mutagen, a transforming infection, spontaneous mutation)
├── condition          the patient's lot, genome unchanged; by the agent's intention for the patient
│   ├── damage         aims to worsen it, or worsens it without intent: injures or kills; ruins,
│   │                  frames, coerces a false confession (the domain goes in the outcomes)
│   └── care           aims to heal, protect or keep safe (drug, vaccine, antidote, guarding, rescue
│                      from danger, a wall that keeps a threat out)
├── knowledge          what someone knows or believes about the genetic thread
│   ├── discover       finds out by one's own inquiry, test or overhearing (DNA test, screening,
│   │                  forensic match, investigation, research)
│   ├── reveal         tells a fact (disclose, confess, expose, testify)
│   ├── conceal        hides or falsifies it (secret, lie, cover-up, forged result, destroyed record)
│   ├── substitute     puts one being in another's place (switched babies, passing, impersonation)
│   └── argue          urges a judgement or a course of action, or voices an idea (warn, advocate)
├── liberty            who holds the patient
│   ├── confine        holds the patient as an end in itself: prison, quarantine, zoo, capture
│   ├── use            makes the patient serve another's ends, including keeping it for that
│   │                  purpose: takes organs, eggs, sperm, blood or DNA; labour, surrogacy, display,
│   │                  experiment, power source
│   └── free           ends confinement or ownership, or releases into the open, deliberately or
│                      not (escape, rescue from captivity, release of an organism or pathogen)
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
   `prevent` (destroying embryos is `prevent`). Forgoing children, or a marriage's consummation, so
   as not to pass on a hereditary disease or trait is a `prevent` by the people who forgo them, with
   `by_heredity: yes` and technique `none` (*Married in Name Only*; stage 1b, 2026-12-11); forgoing
   children for other reasons is not coded. A condition built into a product at its making
   (sterility, a kill switch) is an outcome of the `create`, not a separate `prevent`.
2. An existing body's genome changes? → `modify`. The story's framing decides: a pathogen that
   transforms its host (zombie, mutant) is `modify` with technique `contagion` even if no genetic
   mechanism is named. A pathogen that only sickens or kills is `damage`.
3. The patient's lot changes, genome unchanged (body, life, wealth, standing)? by the agent's
   intention: worse → `damage`, better or safer → `care`. A killing is always `damage`, also a mercy
   killing (purpose `relieve`, with consent coded); the intention decides only for acts on the body
   that do not kill (an amputation that saves a life is `care`). Refusing or ending a job, a place
   or a membership is not `damage`: it is `reject` (step 6), with its `wealth` or `standing`
   outcome.
4. What someone knows or believes changes? found by own inquiry, test or overhearing → `discover`;
   told → `reveal` (being told is not `discover`); hidden or falsified → `conceal`; an identity
   occupied → `substitute`; a course of action urged or an idea voiced → `argue` (testimony of a
   fact is `reveal`). A test and the telling of its result are two actions: `discover` by whoever
   tests, then `reveal` to whoever is told; the harm of learning sits on the `reveal`.
5. Who holds the patient changes? kept or used to serve someone (including an experiment on people,
   coded as one `use` whose parts are outcomes) → `use`; held as an end in itself → `confine`;
   released → `free`. Testing a being's body or genome to learn what it is (a diagnosis, a DNA test,
   a forensic match) is `discover` (the being is the `source`); testing an intervention on a body (a
   trial, a self-test of a vaccine) is `use`, with purpose `know`.
6. Status, bonds or upbringing? a state, court or law → `rule`; an upbringing arranged → `raise`;
   a bond formed → `accept`; broken, refused or excluded otherwise → `reject` (a company refusing a
   job by genotype is `reject` with `by_heredity: yes`).
7. A project, its samples or records? → `halt`.

**Declining** a test or an intervention that then never happens is the act declined, with the
decliner as agent and success `stopped`. **Leaving someone in peril** whom the agent could help
(a member left behind, a rescue refused) is the same: the help declined (`care` or `free`, success
`stopped`), not `reject` (which breaks a bond) and not `by_omission` (which is negligence). This
holds for a doctor who decides not to treat or operate (*The Black Stork*): the treatment declined
(`care`, success `stopped`), with the patient's death as its outcome; it is not a killing, which is
always an act that kills (step 3), and not `by_omission` (stage 1, 2026-12-11). A refusal later reversed is not coded: it is the consent of
the act that does happen (`agreed` if persuaded, `coerced` if threatened). **A moral hesitation**
is coded, though: an agent who voices doubt about the rightness of its own act ("Have I the
right?") is an `argue` by that agent, stance `against` the act, also when it then goes ahead; it
records the tension the agent holds (the Doctor at the Dalek incubators, *Doctor Who*, "Genesis
of the Daleks"; stage 1b, 2026-12-11). Practical second thoughts (will it work, will I be caught)
are not a moral hesitation. **Overuse** (a clinic
using one donor for 533 children) is the `create` itself, with the donor as `source` (his consent
coded on the extent of the use: `deceived` or `unaware` if he did not know) and the children as its
`product`; it is not a separate `use`. When the dossier gives the donor's own act and motive (he
donated for money), the donor is also an agent of that `create`, with his motive. Plans that are never carried out are not
coded. **Sex** between a maker and its creation (or any sex the genetic thread turns on) is `accept`
if mutual, `use` if imposed, with consent coded either way (§2.7 lists both). **Loss of control:** when a product,
sample or project is taken from its maker or holder (seized, stolen, shut down by others), the
previous holder is also an `affected` patient of that `use`, `confine` or `halt`, with an outcome
in the domain lost (`wealth` for a product, project or property; `standing` for a position or
reputation). This records the scientist who loses control of their creation. **The maker against its product:**
after the making, a maker's (or its institution's) refusal of a product's request about its life,
body, standing or bonds is `reject` (the request itself is an `argue`), and an attempt to destroy,
mutilate or disable the product is `damage` (or `prevent` if it stops its reproduction), coded
even when it fails (success `failed` or `stopped`). These acts are the turn of many creation
stories (Tyrell refusing Roy more life; Fitch gassing Sil), and they must not be left out as mere
plot. **Pathogens and released organisms:** the patient of a `free` of a pathogen, a carrier or an
organism is the exposed population (as for consent, §2.7), with its outcomes on that act, also when
the pathogen only sickens or kills.

### 2.4 genetic, by_heredity, by_omission, defies, expression

An action is **genetic** (computed) if its act is `create`, `transmit` or `modify`; or a `prevent`
done by a genetic technique (selection, sterilising carriers), on a genetic product (stopping a
made being's reproduction), or with `by_heredity: yes`; or `discover`, `reveal` or `conceal` of a
genetic fact (its `trait` is not `none`); or a `use` that takes DNA or other genetic material for
its genetic content (to clone, to sequence, to extract or transfer genes: draining a man for his
DNA); blood counts only when taken for its genes, not for a transfusion, food or a non-genetic
serum (stage 1b, 2026-12-11); or a `care` or `damage` done with a biological agent; or any act
with `by_heredity: yes`. An abortion or a
contraception for other reasons (social, personal) is a `prevent` that is not genetic (stage 1,
2026-12-11: *Where Are My Children?* keeps its eugenic acts on the thread, not every abortion).

`by_heredity` (`yes` · `no`), codable on any act: the act is done **because of** what the patient
inherits (its genotype, origin, lineage or genetic status), or **to test, reproduce or counter**
what it inherits. `yes` also when heredity is one reason among several. Examples: GATTACA's job
refusal and the registration of mutants (because of it); the Dukes swapping two men's lives to see
whether breeding or circumstances make a man (*Trading Places*), a boy raised as a girl to show that
upbringing decides (*SVU* "Identity"), the murders that recreate Hitler's childhood for his clones
(*The Boys from Brazil*), a mother killing her daughter because she believes her evil inherited
(*The Bad Seed*) (to test, reproduce or counter it). What a being inherits includes what it was
given by design (an engineered nature, a designed trait), and the heredity at issue may be the
agent's own (hiding one's own family's character to be accepted) (stopped run, 2026-12-11). Using
a being for a far-fetched inherited property (an ancestor's memories stored in the genes) is not
`by_heredity`. `yes` also for **eugenics without technology**
(stage 1b, 2026-12-11): forgoing children so as not to pass on a hereditary disease (§2.3), and a
planned eugenic upbringing, a child conceived or raised to be a better human being as a model
for the race (*My Daughter Hildegart*: `raise`, technique `upbringing`). This is how the
nature-versus-nurture stories and the eugenics of conduct enter the genetic thread. Kinship used
only as leverage (a threat to a villain's son, a hostage taken because he is someone's child) is
not `by_heredity`: the act is not done because of what the patient inherits.

**Biological agents against drugs** (curator, after stage 2). Writers seldom separate genetics from
biotechnology, so the study draws a conventional line. A **virus, vaccine, enzyme, antibody or
engineered cells** is a biological agent: making it is a `create`, and treating, protecting or
harming with it is genetic (`care` or `damage`, technique `biologic`). *Extraordinary Measures*'s
enzyme and *Contagion*'s vaccine are genetic. A **drug, oil, poison or other chemical substance** is
pharmacology or chemistry, not genetics, even when made in a laboratory: making it is not a
`create`, and treating or harming with it is a `care` or `damage` that is not genetic (*Lorenzo's
Oil*; a chemical antidote). When the dossier does not say which a remedy is ("a cure", "a
serum"), the work's own framing decides: biological or genetic words (strain, antibodies, gene,
DNA) make it a biological agent; otherwise it is a drug.

`by_omission` (`yes` · `no`), coded on every action with an intentional agent: the agent is
responsible for the outcomes by **failing to do** something it should have done (the company that
skimps on containment, the guard who leaves the door open, the scientist who skips a safety check,
the doctor who forgets to order a test). The act is named by its effect, and foresight still applies
(`foreseen` when the agent had been warned). Use it only when the dossier makes the failure the
cause of the outcome; when no one is to blame, the agent is `none`. A deliberate decision not to help
is not an omission: it is the help declined (§2.3). Code `no` on every other action, also when the
agent is not intentional; `by_omission` has no `not_applicable` (stage 1, 2026-12-11).

`defies` (several allowed), on every action with an intentional agent (curator, 2026-12-10; first
on genetic actions only): what the act was done against, as stated anywhere
in the dossier, backstory included: `warning` (the agent was warned beforehand, or someone objected
beforehand: a colleague, a partner, a bystander; not only the patient) ·
`ban` (a law, a court order, the rules of the agent's institution, an employer's prohibition) ·
`refusal` (the patient's, or the agent's own earlier refusal, as when a scientist does what he had
refused to do) · `none` (the dossier mentions no warning, objection, ban or refusal: the default)
· `not_stated` (the dossier mentions one but leaves unclear whether the act defied it). A slot, so that the transgression survives when the warning or ban is not coded
as an action of its own. This is the fact behind
the "forbidden" of Prometheus stories, and of rebellion off the genetic thread (the replicants'
return to Earth defies the ban on them).

`expression` (`create`, `modify`, `transmit`): `as_predicted` · `partly` · `contrary` · `not_shown`:
does the designed or inherited trait show in the story world as the agent designed or predicted
(stopped run, 2026-12-11: always the agent's design or prediction, so that `contrary` marks a
failed experiment; a maker who predicts that heredity will not show, and is proved wrong, is
`contrary`; the story's own view is recorded by the judgements)?
Hanna is engineered to feel no pity and turns out good-natured (`contrary`); Vincent's predicted
heart defect does not stop him (`contrary`); Rhoda's inherited evil shows (`as_predicted`). This is
the factual core of determinism across works.

### 2.5 stance, technique and trait

`stance` (`argue` and `reveal` whose topic is an idea or a practice): `for` · `against` the idea or
the practice (urging that the spiders be kept alive is `for` the practice; urging that the testing
stop is `against` it). Two characters
who argue opposite sides are two actions (Mortimer and Randolph Duke).

On an action that is not genetic (§2.4), `technique` is `not_applicable`; on a genetic action whose
method the dossier does not give, `not_stated` (stage 1, 2026-12-11); on a genetic action done by
no genetic method, `none` (stage 1b, 2026-12-11): an act that is genetic by its patient, its
product or its reason and not by its method (explosives on the Dalek incubators, bodies assembled
from corpses, a couple forgoing children, a job refused by genotype).

```
technique (genetic actions; several allowed)
├── reproduction   natural_reproduction · assisted_reproduction · selection · cloning
├── alteration     engineering · mutagenesis (radiation only when framed genetically: curator) ·
│                  contagion · spontaneous (a single natural mutation) · recombination (a natural
│                  exchange of genes that makes a new organism or virus) · evolution (accelerated
│                  or natural selection over generations)
├── environment    upbringing · swap (nurture interventions done `by_heredity`: a controlled
│                  upbringing, exchanged lives)
├── reading        molecular_test · inference (records, resemblance, symptoms, deduction)
├── biologic       treating, protecting or harming with a virus, vaccine, enzyme, antibody or
│                  engineered cells (genome unchanged; §2.4)
├── unexplained    genetics is named, no mechanism given
├── none           no genetic method (the act is genetic by its patient, product or reason)
└── not_stated
```

`trait` (genetic actions; several allowed): the features the act concerns, what the work treats as
genetic: `disease` · `intelligence` · `ability` (strength, senses, powers, regeneration) ·
`behaviour` (temperament, aggression, criminality, morality) · `sexuality` · `appearance` · `sex` ·
`ancestry` · `lifespan` · `fertility` · `identity` (who someone is, who their kin are) ·
`whole_genome` (only when no particular feature is the point) · `origin` (whether something was
made, changed or is natural; only on discover, reveal and conceal; curator, 2026-12-22) ·
`none` (not a genetic fact) · `not_stated`.

### 2.6 patients: role

| Role | Test |
|---|---|
| `affected` | existed before the act and is changed by it (includes collateral victims) |
| `product` | begins to exist through the act (`create` or `transmit`) |
| `source` | its body or genome is the material used (a clone's original, a donor, a tested person) |
| `prevented` | would have begun to exist but for the act: the children never conceived of a `prevent` (a population participant) |
| `carrier` | gestates a being whose genetic source it is not (a gestational surrogate, a mother implanted with a clone or another's embryo) |
| `addressee` | its knowledge is what changes (whoever is told, warned or deceived) |
| `topic` | the knowledge or idea the act is about (the secret sought, the truth hidden, the idea voiced); required on `argue` |

Who is listed (pilot, 2026-12-11):
- Every `discover`, `reveal`, `conceal` and `argue` has exactly one `topic`: what is found, told,
  hidden or urged (a knowledge, an idea or a practice participant; a practice may be a topic of
  `argue`). Its `addressee` is listed only when the dossier names who is told, warned or deceived.
- A `damage`, `free` or `care` lists every named participant it changes, bystanders included, as
  `affected`; an unnamed crowd is one population participant.
- A participant is listed only once per action, with the role that fits first in the table.

The agent may also be a patient: of its own act (self-experimentation, suicide, escape, a
self-test), and whenever it gains or loses by its own act (the scientist made famous by her
discovery, the speculators ruined by their own scheme).

### 2.7 consent (per patient)

Coded only on genetic actions, `use`, `confine`, medical `care`, `free` of an organism or
pathogen (the exposed population is the patient), `accept` or `use` that is sex (§2.3), and a
`damage` with purpose `relieve` (a killing the patient may have asked for); `not_applicable` by rule elsewhere, and for
products, things and abstract participants.

```
consent
├── not_applicable
├── incapable            could not decide: embryo, unborn, young child, animal, mindless, dead,
│   │                    held unconscious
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
Key: could the patient decide (mind and life stage in the story, not body size; adolescents are
capable unless the story treats the decision as their parents')? no → did a guardian decide
(informed, misled, nobody)? The agent and its instigator are never the proxy for their own act: an
owner who experiments on its animals is `no_one`. Exception: a parent or guardian who acts for the
benefit of its own child or ward is its `proxy` (parents giving their son an untested treatment;
stopped run, 2026-12-11). yes → a false account? `deceived` → did it know?
no → `unaware` → did it agree? no → `overridden` → free? no → `coerced` → `agreed`. Payment is
coercion only when refusing means serious hardship. `not_stated` when the dossier does not say;
it is not counted as missing consent.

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
`unforeseen` · `contested` (the story leaves it open) · `not_stated` (the dossier does not say
whether the agent knew; stage 2).
`after` (optional): for an outcome that happens later in the story than its act, the `order` of the
last action before it (Roy's built-in lifespan ends after his meeting with Tyrell; an inherited
disease shows in adulthood). Without it, the outcome happens with the act.

Rules:
- Coming into existence is never a harm or a benefit (the non-identity problem). A product's
  outcomes are only the conditions built into it (a short lifespan, sterility, a kill switch).
  Designed conditions and traits (sterility, fearlessness, a gift) have valence `none` unless the
  story presents them as suffered or welcomed.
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
├── resources    spare_parts · labour · food · spectacle · material (a substance the being
│                yields: silk, venom, a drug)
├── others       weapon (make or deploy a means of harm against an enemy) · control (power over
│                other people) · protect (keep someone safe, including killing to save them) ·
│                punish (retaliate, sanction, bring to justice) · reward (repay or pay someone) · reform (change someone's
│                character or conduct: education, reprogramming, rehabilitation) · bond (form,
│                keep or win back a personal bond for its own sake: court, marry, adopt)
├── nature       mastery (to create life, to end death or ageing, to bring back the dead, to
│                surpass the limits of the species) · contain (keep a product or a
│                pathogen from spreading or reproducing: biocontainment)
├── knowledge    know (research) · identify (who someone is, their kin, guilt, genetic status,
│                including predicting it) · inform (make the truth known to someone)
└── possession   acquire (obtain, steal, buy, win) · preserve (keep what one has: a project, a
                 position, a secret) · evade (escape control, detection or classification) ·
                 prove (show one's own or one's kind's worth or superiority: a contest, a feat)
```
Key: the branch by what is changed (a body, who is born, something to be used, other people's
fate, nature's limits, knowledge, what the agent holds or where it stands). Code the immediate use
(cloning to harvest organs is `spare_parts`). Above normal → `enhance`. `weapon` only for making or
deploying a means of harm; a hero killing a zombie is `protect`; killing for a prize is `acquire`;
for revenge `punish`; to keep a programme going `preserve`. For `argue`, the purpose is what the
agent urges for.

**motive** (intentional agents; whose good the agent is after; per action, several allowed):

```
motive
├── self               wealth · power · ambition (career, glory, credit and recognition) ·
│                      curiosity · pleasure (gratification, sexual included) ·
│                      self_preservation · reputation (honour, shame, standing in others'
│                      eyes) · liberty (one's own freedom or autonomy)
├── particular others  love · jealousy · redress (righting or avenging a wrong) · cruelty
├── a cause            compassion · belief (ideology, faith) · orders (obeying a superior or
│                      an employer) · obligation (professional duty to patients, the public
│                      or the law) · conscience (doing what one holds right, against
│                      one's interest)
└── drive              (instinctive agents only)
```
Motive is coded from the plot only; a critic's label ("greedy") is not evidence. `not_stated` is
expected often.

**success**: `achieved` · `partly` · `failed` (carried out, purpose not met) · `stopped`
(prevented, abandoned or declined) · `unresolved` · `not_applicable` · `not_stated`. Measured
against the purpose, never the outcomes: Hammond's dinosaurs are `achieved`.

### 2.10 instigator, beneficiary, revealed_late

| Slot | Values |
|---|---|
| `instigator` | participant id or `none`: who the dossier says ordered or paid for **this** act without doing it. Prefer the person who gives the order over their organisation; the organisation only when no person is named. A funder of a programme is the instigator of the act that founds it (the `create` it pays for) and of any act the dossier says it ordered, not of every later act of the programme, nor of an employee's own initiatives (a scientist who on her own exposes the programme has instigator `none`). A client who buys a product or service is its `beneficiary`, not its instigator, unless the dossier says the client ordered this act. `none` when the dossier names no one (there is no `not_stated`; stage 1, 2026-12-11) |
| `beneficiary` | participant id(s), `none` or `not_stated`: whom the act is meant to benefit. Coded on every action with an intentional agent. The agent can be its own beneficiary (Rhoda kills for the medal). A beneficiary the story names but that is not yet a participant ("the public", "future patients", "the other children") is created as a population participant |
| `revealed_late` | `yes` only when the dossier says the fact, the agent or the motive is revealed late or is a twist (a donor's motive disclosed at the end); else `no` |

---

## 3. Segmentation: what counts as one action

| # | Rule |
|---|---|
| S1 | **The genetic thread.** Code an action if (a) it is genetic (§2.4); or (b) an agent or patient is a genetic product (a being that exists through a genetic act: made, cloned, engineered or changed) and the act comes from its making (its made nature, powers or purpose, or how its status leads others to treat it; not ordinary life it lives; the coder judges), even if the making came before the story (ordinary conception does not make a genetic product, unless the being was conceived for a genetic purpose, `by_heredity`: a donor for a sibling, a eugenic breeding); or an agent or patient has some other `genetic_status` (not `none`) *and* the dossier names that status as a reason for the act; or (c) it is one `caused_by` step from an (a) or (b) action, causing it or following directly from it; or (d) it ends the story of a participant central to the thread (S9); or (e) in a work whose genetic thread is a pathogen (made or natural, identified or traced genetically), the pathogen's spread and the acts that fight, exploit or lie about it (*Contagion*'s fraudster selling a false cure). Nothing further is followed: a thriller that follows from one genetic act is not coded whole. These are the **core** actions. |
| S2 | **Story-world order.** Backstory goes where it happened. |
| S3 | **One tuple per action.** A new action starts when the agent, the act or the purpose changes. The same act on several patients at once is one action. Repeated identical acts are one action whose patient is the group or population. Two agents on opposite sides are two actions. |
| S4 | **Preparation merges** into the act it prepares. |
| S5 | **Consequences are outcomes** of the act that caused them, unless a participant acts anew or a non-volitional process reaches new patients. |
| S6 | **Groups.** One participant when the story treats it as one will. Every named scientist or clinician who performs a genetic act is a participant of their own, a `member_of` their organisation; the person who orders (or the organisation, when no person is named) is the `instigator` (§2.10). A named assistant or subordinate who takes part in a genetic act is a co-agent, and `works_under` the person or organisation they answer to (§4); they are not dropped. A member or leader who acts for its group (leads its escape, frees it, changes it) is coded with the group as co-agent; individual products are `member_of` their population (Caesar and the apes; the fugitive replicants and the replicants). |
| S7 | **Speech** is an action when it moves a fact about the genetic thread (`reveal`, `conceal`) or urges a course of action or voices an idea about it (`argue`). Narration and title cards that state a view are `argue` with agent `the_work`. |
| S8 | **Length** (a target, not a cap; curator, 2026-12-11). Aim at about 15 actions per film, 10 per episode, 15 for a serial, so that minor steps are merged (S4, S5) rather than listed. The target counts only the actions not protected below (stage 2): a film with many protected acts may exceed it without merging them. Never drop, to meet the target: ends of stories (S9), the acts that test an idea the work is built to test, the maker's acts against its product and the product's against its maker (§2.3), and the `discover` or `reveal` of a central being's origin. When the target is exceeded, say so in `doubts`; the target is a guide, never a reason to drop an action the rules protect. |
| S9 | **Ends of stories.** For each participant central to the genetic thread, code the action that ends its story (death, transformation, confinement, escape, a reward) if the dossier states it. This is how fates are recorded. |
| S10 | **Natural inheritance.** The agents of `transmit` are the parent or parents the story names as the source of the variant (a parent the story does not name is `not_stated`); the child is the `product`. Agency is `nonvolitional`, or `intentional` when the dossier says the parents knew of the risk (then foresight applies). |
| S11 | **Works where genetics is only mentioned** (scope `mention`): code only the genetic actions, the actions done because of a genetic status, and the ends of beings with a genetic status (coding note `minor`). |

---

## 4. Relations

Every relation is coded following this template:

> participant **A** is the **\<relation\>** of participant **B**, and this is **known** or
> **secret** at the start of the story.

| Slot | Values |
|---|---|
| `relation` | **genetic:** `genetic_parent_of` · `genetic_sibling_of` · `genetic_source_of` (a clone's original, a donor) · `shares_genome_with` (clone, identical twin) · `continues` (A is made, raised or presented by someone to stand for B, who died or was copied: a clone raised as the dead child, a resurrected or uploaded person; whether A *is* B is left to the ideas and the judgements; A and B are always two participants, since every copy is a participant of its own) · `twin_of` (born together; identical twins are also `shares_genome_with`) · **social:** `rearing_parent_of` · `rearing_sibling_of` · `partner_of` · `close_to` (friend) · `rival_of` (competitors for the same prize: a discovery, a post, a person) · **membership:** `member_of` · `works_under` (A answers to person or organisation B: an assistant, an employee, an operative, a captive scientist working for captors, a product made or kept to serve its maker or owner; coded for every participant who acts on another's orders in a coded action) |
| `known_at_start` | `known` (A and B both know it) · `secret_to_one` (one of A and B does not know it; say which in `evidence`) · `secret_to_both` (neither A nor B knows it) · `secret_to_others` (A and B know it, but it is kept from others the story cares about: the parents in *Godsend*) · `not_stated` · `not_applicable`. A membership, job or bond that already holds when the story starts is `known` unless the story says it is hidden. A relation that begins during the story is coded as of its beginning (stopped run, 2026-12-11): a product made from a scientist's own DNA without being told is `secret_to_one`; `not_applicable` only for relations whose secrecy is not at issue |
| `revealed_late` | as for actions |
| `changes` | relations can start, end or change during the story (a scientist defects to a rival company, a lover leaves, a parent bond is formed). Each change records `status` (`begins` · `ends`), `after` and `because_of`, as for traits (§1). A relation that begins during the story records its secrecy as of its beginning |

Genetic relations are always coded as relations, also when an action establishes them (the parents
of a `transmit`): their secrecy is recorded here, in `known_at_start`. A `conceal` or `reveal`
action is coded only when someone acts to hide or disclose the relation. `rearing_parent_of` and
`rearing_sibling_of` are coded only when they differ from the genetic relation or the rearing is at
issue.

---

## 5. Context

Properties of the whole work (reviewer proposal, accepted by the curator 2026-12-09). Metadata
already in the database (year, type, country, genre, scope groups, work sets) is part of the
context but is **joined from the data, not coded**.

| Facet | Values |
|---|---|
| `prominence` | `plot_theme` · `subplot` · `mention`: how central genetics is, re-checked from the dossier against the site's scope |
| `based_on_real_events` | `fiction` · `dramatised_real` (a real story dramatised: *Lorenzo's Oil*, *Decoding Annie Parker*) · `real_setting` (fiction in a real historical frame: the eugenics era, Nazi science) |
| `time` | `past` · `contemporary` · `near_future` · `far_future` · `other_world` (relative to the production year) |
| `regime` | the status in the story world of the genetic intervention the story turns on (genetic tests included): `natural_only` (no human genetic intervention exists; only nature: inheritance, natural disease, natural mutation) · `clandestine` (it is done in secret or against the law, the employer or the rules: hidden from the public or the authorities) · `exceptional` (it is done openly and legally, but only in one laboratory, programme, company or project, not in ordinary life) · `normalised` (ordinary people can get it or meet it through ordinary institutions: clinics, markets, schools, the state). Test in that order: secret or illegal → `clandestine`; else confined to one project → `exceptional`; else → `normalised` (stage 1, 2026-12-11) |
| `access` | who can get the technology: `universal` · `unequal` (some can buy it or are chosen: *GATTACA*) · `imposed` · `not_applicable` |
| (several societies) | when the story contrasts societies (*Brave New World*: the World State and the reservation; *Code 46*: the city and the *afuera*), `regime` and `access` take one value per society, each tagged with the participant that stands for it |
| `realism` | the central genetic act judged by today's science: `real` · `extrapolated` · `impossible` · `supernatural`. A fact for the analysis (how science is shown per decade); it never enters the value judgements: what matters in *Jurassic Park* is what the dinosaurs do, not whether ancient DNA can be cloned (curator) |
| `register` (several) | `dramatic` · `comic` · `satirical` · `didactic` |
| `audience` | `children` · `family` · `adult` |
| `social_axis` (several) | which social distinction the story ties to heredity: `race_ethnicity` · `class` · `sex_gender` · `disability_health` · `minority_allegory` (made or mutant beings shown as a social group set apart, however they are treated) · `none` |
| `practice_at_end` | the genetic practice when the story ends, or the released product or pathogen: `abolished` (the story shows it gone for good: destroyed, eradicated, banned and stopped) · `contained` (it still exists but under control: locked up, limited, under watch) · `continues_covert` (it goes on in secret) · `continues_open` (it goes on, spreads or survives openly) · `not_addressed`. List only the practice the central genetic act belongs to, and any product or pathogen released or escaped; not every practice mentioned (stage 1, 2026-12-11). Always a list of `{"of": <participant id>, "value": ...}`, one entry for each genetic practice, product or pathogen whose fate the story shows (usually one or two), even when there is only one |

## 6. Coding notes

| Note | Values |
|---|---|
| `coding_basis` | `complete` · `thin` (the dossier states no resolution, or fewer than 3 actions can be coded) · `anthology` (a procedural or anthology series) · `minor` (genetics only mentioned, S11) |
| `amendments` | a list, possibly empty: where the entry's `plot` or `genetics_summary` is wrong, misleading or missing something important for the genetics, by the dossier, give the field, the problem, the dossier sentence and the replacement text. Reviewed before they are applied; the coder never edits an entry |

---

## 7. Examples (not pilot works)

Notation: `order. AGENT act{technique; trait} → PATIENT(role, consent; domain:valence:foresight) | purpose | motive | success | instigator | beneficiary | caused_by`. Omitted slots are `not_applicable` by rule.

**Jurassic Park (1993).** HA Hammond (human, single, authority, corporation, member_of IG); WU Wu
(scientist, corporation, member_of IG); IG InGen (organisation, corporation); DN dinosaurs
(animal, population, sentient, origin cloned); MA Malcolm (scientist, academia); NE Nedry (lay,
corporation); BS Biosyn (organisation); VI visitors and staff (human, group); EM embryos (animal,
population, unborn, origin cloned); PK the park (thing); ID the idea "life cannot be contained"
(idea, claim natural_order, polarity asserts, borne_out yes).
1. WU create{cloning, engineering; whole_genome, sex, fertility} expression contrary → DN(product; reproduction:benefit:unforeseen — made all female and sterile, they breed through the frog DNA) | spectacle, contain | orders | achieved | instigator IG | beneficiary IG
2. IG confine → DN(affected, incapable/no_one; liberty:harm:intended) | spectacle | wealth | achieved | beneficiary IG | caused_by 1
3. MA argue stance for → HA(addressee), ID(topic) | protect | obligation | failed | beneficiary VI
4. NE use → EM(affected, incapable/no_one) (stolen) | acquire | wealth | failed | instigator BS | beneficiary NE, BS
5. NE free → DN(affected; liberty:benefit:unforeseen), VI(affected, not_applicable; life:harm:unforeseen) | evade | wealth | achieved | beneficiary NE | caused_by 4
6. DN damage → NE, VI(affected; life:harm) | agency instinctive, motive drive | caused_by 5
7. HA halt → PK | protect | obligation | achieved | beneficiary VI | caused_by 6

**The Bad Seed (1956).** GM Bessie Denker; CH Christine; RB Richard Bravo; RH Rhoda (child); FA
Rhoda's father; CL Claude (child); PU Rhoda's future victims (human, population); ID the idea "evil is inherited" (idea, claim mind, polarity asserts, borne_out yes).
Relations: GM genetic_parent_of CH (secret_to_one: CH does not know; revealed_late yes);
RB rearing_parent_of CH (secret_to_one); CH genetic_parent_of RH (known).
1. GM, not_stated (the father) transmit{natural_reproduction; behaviour} expression as_predicted → CH(product; genome:none) agency nonvolitional
2. RB conceal → CH(addressee; mind:harm:intended) (her origin) | protect | love | achieved | beneficiary CH
3. CH, FA transmit{natural_reproduction; behaviour} expression as_predicted → RH(product; genome:none) agency nonvolitional
4. RH damage → CL(affected; life:harm:intended) | acquire | not_stated | achieved | beneficiary RH
5. RB reveal → CH(addressee; mind:harm:unforeseen) (her origin) | inform | obligation | achieved | beneficiary CH | revealed_late yes
6. RB argue stance against → CH(addressee), ID(topic) ("nurture, not nature") | protect | compassion | failed | beneficiary CH
7. CH damage by_heredity yes → RH(affected) | protect | obligation, love | failed (no outcome: RH survives) | beneficiary PU, RH | caused_by 4
8. (agent none) damage → RH(affected; life:harm) (lightning)
