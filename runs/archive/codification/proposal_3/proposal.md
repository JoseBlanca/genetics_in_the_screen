# Proposal 3: a codification of genetics stories (narrative-scholar angle, corpus-led)

Structure as set by the curator: **participants** (stable traits) + ordered **actions**
(`agent — act — patient — consent — purpose — aim achieved — outcomes per patient`).
This proposal fills every slot, adds four small optional action slots and a short list of
work-level facets, and tests everything on 15 works.

## 0. What the corpus says (the evidence behind the choices)

Sources read: all 696 open codes (`agents/tag_discovery/open_codes_*.json`), `keyness.md`, the
rubric's practitioner vocabulary, ~130 sampled open-code records in full, 84 heredity/drama records,
and the dossiers of the 15 test works.

Titles (of 696) whose open codes contain a recurring act or situation (regex counts, rough):

| situation | titles | | situation | titles |
|---|---|---|---|---|
| experiments on people | ~150 | | sacrifice | 78 |
| escape | 143 | | containment / quarantine | 75 |
| outbreak / infection | 113 | | grief, replacing the dead | 69 |
| cure / antidote / vaccine | 111 | | captivity / abduction / enslavement | 63 |
| ending open, cliffhanger, "cycle continues" | 93 | | reunion / found family | 60 |
| hunt / pursuit | 91 | | impersonation / replacement / infiltration | 57 |
| identity or origin discovered | 90 | | rebellion / turning on the maker | 55 |
| inherited trait central | 89 | | cover-up | 46 |
| exposure / whistleblowing | 89 | | discrimination / registration / persecution | 45 |
| accident | 42 | | theft of samples or embryos | 35 |
| breeding programme | 26 | | switched babies, paternity, donors | 25 |
| DNA identification / forensics | 20 | | diagnosis | 15 |

Top social-theme words: identity 214, nature/nurture 206/143, corporate 116, exploitation 107,
ethics 98, family 94, power 90, class 77, parental 66, control 59, greed 58, hubris 37,
determinism 36, gender 32, autonomy 30. Settings: contemporary, post-apocalyptic, future,
isolated/secret laboratory, island, domestic.

What this tells a narrative scholar:

1. The corpus is **not one genre**. It is at least three narrative families that share genetic
   material: (a) SF/horror *making* stories (a being is made or altered, escapes control, harms,
   is destroyed or contained; Tudor's "knowledge-based horror", Turney's Frankenstein script);
   (b) *outbreak* stories (pathogen released, people transformed, containment, cure); (c) domestic
   *knowledge* dramas (a hereditary fact is hidden, tested, disclosed, and a family accepts or
   rejects someone: Bad Seed, switched babies, donors, prenatal tests, hereditary disease).
   The act vocabulary must carry all three with the same alphabet, otherwise clustering just
   recovers the genres.
2. **Information acts are as frequent as biological ones** (identity, exposure, cover-up,
   impersonation, testing). Genetics on screen is about *knowing who someone is* as much as
   about making them. Hence a full group of information acts.
3. **Control acts structure the plots**: capture, confinement, escape, rescue, use as resource
   (exploitation 107, organ farms, test subjects, labour, spectacle). Propp's
   interdiction/violation and Greimas's subject/object struggle appear here as "who holds the
   created being".
4. **Endings are often open** (93 titles): Tudor's distinction between *secure* horror (threat
   defeated) and *paranoid* horror (threat persists) is visible in the data, so it becomes a facet.
5. Many genetic situations have **no human agent** (natural inheritance, spontaneous mutation,
   accidental sex change, a pathogen spreading). These become actions whose agent is a *force*
   or a *microbe* participant.

Design principle borrowed from Propp (*Morphology*, ch. 3 and 6): **functions are defined
independently of who performs them, and character types are defined by their "spheres of
action"**. So the act vocabulary never says who does it ("creature rebels" is not an act; it is
`attack` with a made being as agent and its maker as patient), and character types (maker,
creature, victim, scientist types) are **computed** from actions plus a few stable traits, never
coded directly. This keeps every value to one thing, and lets story shapes and character types
come out of clustering instead of being presupposed.

---

## 1. Action slots

Every action: `agent(s) — act — patient(s) — consent — purpose — motive — aim — outcome per patient`,
plus optional `technique`, `instrument`, `instigator`, `timing`. Agents and patients are participant
IDs. The agent may also be a patient (reflexive: suicide, self-experiment, escape, sacrifice).

### 1.1 `act` (what is done) — 20 leaves in 6 groups

Level-1 criterion: **which aspect of the patient the act changes**. Level 2: the specific change.

```
act
├── A heredity: changes whether a being exists or what it inherits / carries in its genome
│   ├── create     brings a new being into existence (reproduction, cloning, engineering, de-extinction)
│   ├── alter      changes the genome or inherited make-up of an existing being (gene therapy, serum,
│   │              transforming infection, mutagen, spontaneous mutation)
│   ├── select     decides which beings are born or reproduce (embryo selection, breeding plan,
│   │              sterilisation, abortion, forbidding a marriage, letting a newborn die)
│   └── transmit   passes a trait to offspring by descent, without intervention (inheritance)
├── B information: changes what is known about the patient's heredity, origin or identity
│   ├── investigate seeks the truth by test or inquiry (DNA test, diagnosis, forensic match, detective work)
│   ├── disclose   makes a truth known (tells, confesses, reveals origin, exposes publicly)
│   ├── conceal    keeps a truth hidden or falsifies it (secret, lie, cover-up, forged result)
│   ├── substitute puts one being in another's place (baby swap, impersonation, clone replacing
│   │              original, "borrowed ladder", infiltrator)
│   └── argue      urges a judgement or course of action on a genetic matter (warns, advocates,
│                  testifies, debates)
├── C control: changes who holds the patient or the genetic work
│   ├── capture    takes or keeps control (abduct, steal, buy, imprison, contain, quarantine)
│   ├── use        draws benefit from a held being (harvest organs or tissue, labour, display,
│   │              surrogate, non-genetic test subject, coerced work)
│   ├── free       ends someone's control (escape if reflexive, rescue, release, containment breach)
│   └── halt       ends a genetic project, procedure or product (shut down, abort the process,
│                  destroy lab / samples / records, renounce)
├── D standing: changes the patient's official or social status
│   ├── rule       an authority decides status (law, verdict, sentence, custody, ban, registration)
│   └── exclude    denies rights, access or membership (job refusal, segregation, persecution, shunning)
├── E body: changes the patient's safety or health by direct action
│   ├── attack     harms or kills by force or by an instrument (incl. hunt, assassinate, unleash a
│   │              pathogen that only sickens or kills)
│   ├── protect    keeps from harm (guard, defend, hide, spare, refuse to hand over)
│   └── remedy     treats or cares for illness, injury or an unwanted change by non-genetic means
│                  (vaccine, antidote, transplant, care)
└── F bonds: changes a personal relationship
    ├── accept     forms or restores a bond (adopt, love, befriend, reunite, recognise as kin or person)
    └── reject     breaks or refuses a bond (abandon, disown, leave, refuse a child)
(+ none: the work has no action in this slot; used only for an empty action list)
```

**Decision key** (take the first question answered yes):

1. Does the act make a being, change its genome, decide who is born, or pass on a trait? → **A**:
   by descent with no intervention → `transmit`; choosing among candidates or preventing birth/
   reproduction → `select` (a selection that yields a child is `select`, outcome `created`);
   a new being made → `create`; an existing being changed → `alter`. A pathogen that *transforms*
   its host (zombie, mutant, vampire) is `alter`; one that only sickens or kills is `attack` with the
   pathogen as instrument.
2. Does it act on knowledge of heredity, origin or identity? → **B**: seeking it → `investigate`;
   making it known → `disclose`; hiding or falsifying it → `conceal`; occupying another's identity
   or place → `substitute`; urging a judgement or action → `argue`.
3. Does it change who holds a being or a genetic work? → **C**: ending a genetic project or
   product → `halt`; ending someone's hold on a being → `free`; drawing benefit from a held
   being → `use`; otherwise taking/keeping hold → `capture`.
4. Does an authority or community change the patient's status? → **D**: formal decision → `rule`;
   otherwise → `exclude`.
5. Does it act on the patient's body or safety? → **E**: harm → `attack`; treatment or care → `remedy`;
   shielding → `protect`.
6. Does it make or break a personal bond? → **F**: `accept` / `reject`.

Fall-back merges if the curator wants ≤15 leaves: `argue`→`disclose`, `substitute`→`conceal`,
`rule`+`exclude`→`exclude`, `protect`→`free`, `remedy`→`alter`-or-`protect`. I advise against it:
`argue` carries the "warning ignored" beat, `substitute` the passing/impersonation beat, both very
frequent and distinctive.

### 1.2 `technique` (how, genetically) — optional; required for group A, `investigate` and genetic `remedy`

Level-1 criterion: what the means does with genetic material.

```
technique
├── makes a being from existing genomes
│   ├── natural_reproduction   ordinary conception and inheritance
│   ├── assisted_reproduction  IVF, insemination, donor gametes, surrogacy, artificial womb
│   ├── selection              choosing embryos, mates or breeders; sterilisation
│   └── cloning                copying a genome into a new being
├── changes a genome
│   ├── engineering            designed modification: editing, splicing, transgenesis, lab hybridisation, a "DNA serum"
│   ├── infection              a pathogen or parasite whose spread changes its hosts
│   └── mutation               mutagen (radiation, chemical, accident framed genetically) or spontaneous mutation
├── reads a genome
│   └── testing                DNA identification, paternity, ancestry, prenatal, diagnostic sequencing
├── unexplained                the story names genetics but gives no mechanism (alien device, magic, "machine")
└── none
```

Key: reading only → `testing`; new being from genomes → which of the four; genome changed →
by design `engineering`, by contagion `infection`, else `mutation`; no mechanism → `unexplained`.

### 1.3 `purpose` (what the act is meant to bring about in the world) — 11 leaves

Level-1 criterion: **what the act is meant to change**.

```
purpose
├── a body's condition
│   ├── heal        cure, treat or prevent disease or disability (incl. "preventing hereditary defects")
│   └── enhance     raise capacities above the norm (individual or population; positive eugenics)
├── which beings exist
│   ├── reproduce   give someone offspring, an heir, or restore their kin (IVF child, donor, swap back)
│   ├── replicate   re-create a specific being or lost kind (dead child, pet, Hitler, dinosaurs)
│   └── produce     make a resource or product (organs, food, proteins, labour, spectacle, patents)
├── other beings' fate
│   ├── harm        injure, kill, wage war, terrorise, exterminate (weapons, assassins, bioweapons)
│   ├── control     dominate, subdue, govern, contain, track, sort a population
│   └── protect     defend or keep safe (incl. military defence, rescue, hiding someone)
├── knowledge
│   └── know        learn, test a hypothesis, identify, diagnose, prove
├── the agent's own position
│   └── evade       escape control, detection or classification (flee, pass, disguise, cover one's tracks)
├── none            no purpose: natural process, accident, impulse
└── not_stated
```

Purpose ≠ motive: *Clive and Elsa create Dren* — purpose `know` (and `reproduce` for Elsa),
motive `curiosity_ambition` (+ `attachment`). *InGen creates dinosaurs* — purpose `produce`,
motive `gain` + `curiosity_ambition`. Key: ask "if it works, what is different in the world?"

### 1.4 `motive` (what the agent seeks) — new slot, 10 leaves

The curator's rule separates purpose and motive; the structure has a purpose slot only, so motive
is added per action (the same agent changes motive: Elsa from ambition to attachment).

```
motive
├── for self       gain (money, goods, comfort) | power (domination, status, own immortality)
│                  | curiosity_ambition (knowledge, discovery, fame) | survival (self-preservation, freedom)
├── for others     attachment (love, family, grief, wish for a child) | compassion (helping strangers, humanity)
├── for a cause    ideology (eugenic, racial, religious, political project) | duty (orders, job, law)
├── against others revenge | malice (cruelty, envy, jealousy, hatred)
├── none           force, non-sapient agent, accident
└── not_stated
```

The rubric's `research_purpose` maps cleanly: benevolent→purpose `heal`/`protect` + motive
`compassion`; commercial→`gain`; military→purpose `harm`/`protect` + motive `duty`;
power→`power`; curiosity→`curiosity_ambition`; personal→`attachment`; ideological→`ideology`;
revenge→`revenge`; malevolent→purpose `harm` + motive `malice`.

### 1.5 `consent` (of each patient)

```
consent
├── cannot apply
│   ├── self            the agent acts on itself
│   ├── impossible      patient cannot consent: unborn, made by this act, newborn, non-sapient, dead
│   └── not_applicable  patient is a thing, a force or an institution as such
└── could apply
    ├── not_asked       patient was not asked or did not know
    ├── refused         patient objected and was overridden
    ├── coerced         patient agreed under threat, captivity or desperate need
    ├── uninformed      patient agreed while deceived or not told what mattered
    └── given           free and informed agreement
(+ not_stated)
```

Key: is agent = patient? → `self`. Can the patient consent at all? no → `impossible` / `not_applicable`.
Asked? no → `not_asked`. Agreed? no → `refused`. Free? no → `coerced`. Informed? no → `uninformed`, else `given`.
"Consent missing" for computations = {not_asked, refused, coerced, uninformed}; `impossible` is
reported separately (it is the defining condition of every creation story).

### 1.6 `aim` (was the agent's aim achieved?)

`achieved` | `partly` | `not_achieved` | `abandoned` (agent stops it) | `unresolved` (pending at the end)
| `not_applicable` (no aim: force, accident, impulse) | `not_stated`.
"Backfired" is not a value: it is computed (aim achieved but outcomes harm the agent or its side).

### 1.7 `outcome` (per patient) — 15 leaves, several may apply

Level-1 criterion: **what changes for the patient**.

```
outcome
├── existence and body
│   ├── created      comes into existence
│   ├── improved     healed, enhanced, gains abilities
│   ├── impaired     injured, sickened, disabled, sterilised, deformed
│   ├── transformed  changes kind (becomes hybrid, infected, monster, another species); combine with improved/impaired
│   ├── marked       acquires a heritable trait or genetic label the story focuses on, with no immediate gain or harm
│   └── dies         dies, or (for things) is destroyed
├── control
│   ├── confined     captured, imprisoned, enslaved, quarantined
│   ├── freed        leaves someone's control
│   └── used         body, labour or life made to serve another's ends
├── standing and bonds
│   ├── included     gains family, belonging, rights or recognition
│   └── excluded     loses family, rights, job, membership, or is officially punished
├── knowledge
│   ├── learns       learns a truth about own or kin's heredity or origin
│   ├── exposed      others learn the truth about the patient (unmasked, identified, labelled)
│   └── deceived     is led to hold a false belief
├── unchanged
└── not_stated
```

### 1.8 Optional slots (case-grammar roles the corpus needs)

| slot | values | why |
|---|---|---|
| `instrument` | participant ID or `none` | bioweapons, clone assassins, attack dogs, a DNA test kit: lets us compute "created being used as instrument" |
| `instigator` | participant ID or `none` | who orders or funds without doing (Greimas's *sender*; the rubric's `sponsor`): Biosyn → Nedry, InGen investors, the boss who orders the prenatal test |
| `timing` | `before_story` / `in_story` / `epilogue` | creation and inheritance usually happen in backstory |
| `reveal` | `shown` / `revealed_later` | fabula vs syuzhet: the late-revealed origin (clones, adoption, switched babies) is a defining device of this corpus |

Actions are listed in **fabula (chronological) order**; `reveal` keeps the discourse order
recoverable.

---

## 2. Participants

### 2.1 Traits (stable for the work)

| trait | vocabulary | criterion |
|---|---|---|
| `kind` | `human`, `animal`, `plant`, `hybrid` (body combines species), `sapient_nonhuman` (alien, android, AI being, vampire), `microbe` (pathogen, parasite), `force` (nature, chance, heredity, providence), `thing` (object, record, sample, place, project), `not_stated` | what it is |
| `number` | `individual`, `group` (acts as one: a company, an army, a family), `population` (undifferentiated mass: a city, humanity, the infected) | how many it counts as |
| `genetic_history` (multi) | `born_natural`, `assisted`, `selected`, `cloned`, `engineered` (designed before birth), `altered` (genome changed after birth), `inherited_trait` (carries an inherited variant the story centres on), `not_applicable`, `not_stated` | how genetics made or changed it |
| `sapience` | `sapient`, `non_sapient`, `not_applicable` | does it act with understanding (drives consent and the "creature as subject vs beast" contrast) |
| `life_stage` | `unborn`, `child`, `adult`, `mixed`, `not_applicable` | designed children and unborn patients are a core motif |
| `sex` | `female`, `male`, `mixed`, `none`, `not_stated` | gender of scientists and of victims is a classic comparison (Weingart et al. 2003; Steinke) |
| `expertise` | `researcher`, `clinician`, `investigator` (police, forensic, journalist, Nazi hunter), `authority` (official, officer, executive, judge), `layperson`, `not_applicable` | relation to knowledge |
| `affiliation` (multi) | the rubric's list: `academia`, `corporation`, `government`, `military`, `medical`, `religious`, `criminal`, `independent`, `other`, `unknown` + `not_applicable` | reused, not re-coded where a practitioner exists |
| `narrative_role` | `protagonist`, `antagonist`, `helper`, `opponent`, `object` (what is sought or at stake), `bystander`, `not_stated` | structural position (Greimas: subject / helper / opponent / object); says nothing about judgement |
| `framing` | rubric's `hero`, `villain`, `ambivalent`, `neutral` | how the story judges it (kept apart from role) |
| `fate` | `survives`, `dies`, `unresolved`, `not_applicable` | end state (deaths are not always coded actions) |

`kind` deliberately has no "clone", "mutant", "monster", "super-soldier", "zombie": those mix kind
with origin, purpose or behaviour. A clone is `human` + `cloned`; a zombie is `human`
(population) + `altered` + outcome `transformed`; X-Men's mutants are `human` + `inherited_trait`;
Dren is `hybrid` + `engineered`; Stitch is `sapient_nonhuman` + `engineered`.

### 2.2 Relations (pairs of participants)

`genetic_parent_of`, `rearing_parent_of`, `genetic_copy_of` (clone, identical twin, duplicate),
`sibling_of`, `partner_of`. Splitting genetic and rearing parenthood is what the nature/nurture
dramas (switched babies, adoption, donors, Bad Seed) turn on, and it exposes the recurring
*scientist experiments on own child / own DNA* (Splice, Hulk, Founder's Mutation, Night of
Desirable Objects). "Creator of" is not a relation: it is computed from `create`/`alter` actions.

### 2.3 Computed, not coded (the payoff of the structure)

- **Genetic roles (Propp's spheres of action):** *maker* (agent of create/alter/select), *made*
  (patient of create/alter), *carrier/heir* (patient of transmit), *tester/tested*,
  *user/used*, *victim* (patient with impaired/dies/confined/used/excluded), *beneficiary*.
- **Beat tokens for alignment:** `act[agent role→patient role]`, e.g. `attack[made→maker]`
  (the rebellion beat), `free[made→made]` (escape), `disclose[*→made]` (learning one's origin),
  `argue[*→maker]` + aim `not_achieved` (warning ignored), `halt[maker→work]` (renunciation).
  Substitution costs from the act tree: same leaf 0, same group 0.5, otherwise 1; role match lowers cost.
- **Defies design:** a made being whose later actions' purpose contradicts the purpose of its
  creation (Stitch: created for `harm`, later `protect`). Computable because creation purpose is coded.
- **Consent deficit**, **who pays** (negative outcomes by `genetic_history`, `life_stage`, `kind`),
  **made being as both victim and victimiser**, **focalisation** (genetic role of the protagonist:
  maker's story, made being's story, witness's story, kin's story).
- **The curator's "why things go wrong":** *accident* = first harmful outcome follows a `free`
  or `alter` with agent `force`; *malice* = harmful act with motive malice/revenge and purpose harm;
  *power and abuse* = maker or user with affiliation corporation/military/government and motive
  gain/power; *hubris* = harmful outcomes for maker or bystanders from a create/alter whose aim was
  achieved, motive curiosity_ambition or attachment. Hand-code it on ~40 works to validate the rule.
- **Scientist types:** cluster participants with `expertise` researcher/clinician on affiliation,
  motives and purposes of their acts, consent they obtain, whether they halt/renounce,
  self-experiment, act on kin, framing and fate. Compare the result with Haynes's types afterwards,
  do not code Haynes.

---

## 3. Work-level facets (not actions)

| facet | values | note |
|---|---|---|
| `setting_time` | `past`, `contemporary`, `future`, `other_world` | relative to production year |
| `arena` | `enclosed_site` (lab, island, ship, compound), `domestic`, `community` (town, school, workplace), `society` (a whole state or world) | the isolated lab vs the family home is a major split |
| `tone` | `serious`, `comic`, `satirical`, `mixed` | genre tags exist but don't give tone |
| `closure` | `resolved`, `threat_persists`, `open` (cliffhanger, cancelled, ambiguous), `not_stated` | Tudor's secure vs paranoid horror; 93 titles end open |
| `heredity_verdict` | `nature`, `nurture_or_will`, `both`, `not_addressed` | extends the existing nature_nurture stance to all works |
| `social_axis` (multi) | `race_ethnicity`, `class`, `sex_gender_sexuality`, `disability_health`, `minority_allegory` (made or mutant beings as a persecuted group), `none` | which social distinction the story ties to heredity |
| `coding_basis` | `complete`, `thin` | flag dossiers too thin to code endings (Strain) |

Stakes (individual → humanity) are computed from the `number` of patients with harmful outcomes.

### Coding rules

- 3–12 actions per film, 3–6 per episode, up to 15 for a series (main arc only).
- Code every group-A act and every genetic test; the acts that cause them; their direct
  consequences; the acts that resolve the genetic thread. Leave out unrelated subplots.
- A group that acts as one is one participant. Several agents and patients are allowed; each
  patient gets its own consent and outcomes.
- One act per action; if an event does two things, the decision key picks the act, the purpose
  slot carries the rest (Lamar falsifies Vincent's test: `conceal`, purpose `protect`).

---

## 4. Test codings (15 works)

Notation. Participants: `ID kind/number; history; sapience; stage; sex; expertise; affiliation;
role; framing; fate`. Actions: `n [timing/reveal] AGENT act PATIENT {technique} c=consent p=purpose
m=motive a=aim → outcomes`. `B` = before_story, `R` = revealed_later, `E` = epilogue.
Defaults omitted (sapient human adult, shown, in_story).

### 4.1 Splice (2009) — hybrid / created creature
P: `CE` Clive+Elsa human/group; born_natural; researcher; corporation; protagonist; ambivalent; Clive dies, Elsa survives ·
`D` Dren hybrid; engineered; sapient; child→adult; F→M; object→antagonist; ambivalent; dies ·
`FG` Fred & Ginger hybrid/group; engineered; non_sapient; bystander; dies ·
`N` Newstead (Chorot, Barlow) human/group; authority; corporation; opponent; villain ·
`NAT` force. Relations: Elsa genetic_parent_of D; Elsa rearing_parent_of D.
1. CE create FG {engineering} c=impossible p=produce m=duty a=achieved → FG created
2. CE create D {engineering, assisted} c=impossible p=know,reproduce m=curiosity_ambition,attachment a=achieved → D created (against N's orders: instigator none)
3. CE conceal D (from N) p=protect a=partly
4. CE capture D (farm) c=not_asked p=control → D confined
5. NAT alter FG, D {mutation} (spontaneous sex change) c=impossible p=none a=not_applicable → transformed
6. FG attack FG (at the public presentation) p=none a=not_applicable → dies
7. E use D (amputates stinger, extracts protein) c=refused p=produce m=curiosity_ambition → D impaired, used
8. D accept C (seduction) c=given → (bond; see lessons)
9. CE attack D c=not_asked p=harm m=survival a=not_achieved → D unchanged
10. N investigate D's samples {testing} p=know → D, CE exposed
11. D attack Barlow, Gavin, C → dies; D attack E (rape) → impaired
12. E attack D → dies
13. N use E (pays her to carry Dren's child) c=given p=produce m=gain → E used
Facets: contemporary; enclosed_site→domestic; serious; threat_persists; heredity not_addressed; social_axis sex_gender_sexuality.

### 4.2 Jurassic Park (1993) — de-extinction / creature
P: `IG` InGen (Hammond, Wu) human/group; researcher+authority; corporation; helper; ambivalent; survives ·
`DN` dinosaurs animal/group; cloned, engineered; non_sapient; object→opponent; neutral · `GSM` Grant, Sattler, Malcolm human/group; researcher; academia; protagonist; hero ·
`KID` Lex & Tim child · `NE` Nedry; corporation; opponent; villain; dies · `BS` Biosyn; corporation; opponent; villain · `PK` the park thing · `NAT` force.
1. [B] IG create DN {cloning, engineering} c=impossible p=produce m=gain,curiosity_ambition a=achieved → created
2. [B] IG select DN (all female) {engineering} p=control a=not_achieved
3. [B] IG capture DN → confined; IG use DN (attraction) p=produce → used
4. [B] DN attack handler → dies (triggers the inspection)
5. Gennaro/GSM investigate PK p=know (instigator: investors)
6. Malcolm argue IG (warning) a=not_achieved
7. NE capture embryos (theft) instigator=BS m=gain a=not_achieved → embryos dies (lost)
8. NE free DN (disables fences) p=none a=not_applicable → DN freed
9. DN attack Gennaro, NE, Muldoon, Arnold → dies; Malcolm → impaired
10. [R] NAT alter DN {engineering→frog DNA} → transformed; DN create offspring {natural_reproduction} → created
11. Grant protect KID a=achieved
12. GSM+IG halt PK (refuse to endorse) a=achieved → PK dies
Facets: contemporary; enclosed_site; serious; resolved (franchise: threat_persists in sequels).

### 4.3 Never Let Me Go (2010) — cloning
P: `SYS` the donation system human/group; authority; unknown(government implied); antagonist; villain; survives ·
`CL` Kathy, Tommy, Ruth human/group; cloned; child→adult; layperson; protagonist; hero; Ruth & Tommy die, Kathy unresolved ·
`HM` Miss Emily & Madame; authority; academia; helper/opponent; ambivalent · `LU` Miss Lucy; helper; hero.
1. [B,R] SYS create CL {cloning} c=impossible p=produce m=survival a=achieved → created
2. HM capture CL (Hailsham) c=impossible(child)/not_asked p=control,know m=compassion → confined
3. HM use CL (art for the Gallery) c=uninformed p=know m=ideology → used
4. LU disclose CL (their fate) p=know m=compassion → learns; HM exclude LU (fired) → excluded
5. Kathy accept Tommy (later) → included; Ruth reject → excluded
6. SYS use CL (organ donation) c=not_asked p=produce → impaired, used; Ruth, Tommy dies
7. CL investigate HM (seek deferral) p=evade a=not_achieved; HM disclose CL (deferrals a myth; the Gallery's purpose) → learns
Facets: past(alternate); society; serious; threat_persists; heredity not_addressed; minority_allegory.
Note: the *absence* of `free` is the point; the shape differs from *The Island* only by missing escape.

### 4.4 GATTACA (1997) — eugenics / designed children / forensics
P: `SOC` Gattaca + registry human/group; authority; corporation,government; antagonist; villain ·
`V` Vincent; born_natural, inherited_trait; layperson; protagonist; hero; survives · `PA` parents ·
`AN` Anton; selected; investigator; government; opponent→helper · `J` Jerome; selected; helper; hero; dies ·
`I` Irene; selected, inherited_trait; helper · `LA` Dr Lamar; clinician; corporation; helper; hero.
1. [B] PA create V {natural_reproduction} c=impossible p=reproduce m=attachment → created
2. [B] clinicians investigate V {testing} c=impossible p=know → V marked, exposed
3. [B] PA select AN {selection, assisted} c=impossible p=enhance m=attachment → AN created, improved
4. SOC exclude V c=not_asked p=control m=ideology → excluded
5. V substitute J (borrowed ladder) c=given p=evade m=curiosity_ambition a=achieved → J used; SOC deceived
6. SOC investigate V (eyelash) {testing} p=know a=not_achieved → V unchanged
7. I investigate V (secret hair test) {testing} c=not_asked → I deceived
8. AN investigate V → V exposed; AN conceal V's identity (does not report him) p=protect m=attachment → V unchanged
9. LA investigate V {testing} → exposed; LA conceal (alters result) p=protect m=attachment → V included
10. J attack J (suicide) c=self → dies
Facets: future; society; serious; resolved; nurture_or_will; disability_health, class.

### 4.5 Where Are My Children? (1916) — eugenic propaganda
P: `R` Richard Walton; authority (DA); government; protagonist; hero · `ED` Edith; layperson; antagonist; ambivalent ·
`HO` Dr Homer; clinician; independent; helper; hero · `MA` Dr Malfit; clinician; criminal; opponent; villain ·
`LI` Lillian; victim; dies · `UNF` "unfit" families human/population; inherited_trait (alcoholism); bystander · `UB` unborn children human/population; unborn; object.
1. R rule HO (prosecution) p=control m=duty a=not_stated
2. HO argue R/court (contraception for the hereditarily unfit) p=heal m=compassion,ideology a=not_stated → (UNF are the topic)
3. ED+MA select UB (abortions) {none} c=impossible p=evade m=gain(comfort) → UB dies; ED impaired (sterile)
4. LI+MA select LI's unborn → dies; LI → dies
5. R investigate MA's ledger → ED exposed; R reject ED → excluded
6. R rule MA → confined, excluded
Facets: contemporary; community; serious; resolved; nature; class, sex_gender_sexuality.
Note: the eugenic content is only `argue`: in propaganda films genetics is advocated, not performed.

### 4.6 The Bad Seed (1956) — nature vs nurture
P: `GM` Bessie Denker (serial killer, absent) · `CH` Christine; inherited_trait; protagonist; ambivalent; survives ·
`RH` Rhoda; inherited_trait; child; antagonist; villain; dies(presumably) · `RB` Richard Bravo; investigator (journalist); helper ·
`CL` Claude, `LE` Leroy; bystanders; die · `NAT` force (providence).
Relations: GM genetic_parent_of CH; RB rearing_parent_of CH; CH genetic+rearing parent_of RH.
1. [B,R] GM transmit CH {natural_reproduction} c=impossible p=none → marked
2. [B] RB conceal CH (adoption) p=protect m=attachment → CH deceived
3. [B] CH transmit RH → marked
4. RH attack CL (kills for the medal) p=harm m=gain → dies
5. CH investigate RH → RH exposed; RB disclose CH's origin → CH learns
6. RB argue CH (nurture, not nature) a=not_achieved
7. RH attack LE → dies
8. CH attack RH (pills) a=not_achieved; CH attack CH (shot) c=self → impaired
9. NAT attack RH (lightning) → dies
Facets: contemporary; domestic; serious; resolved; nature.

### 4.7 Like Father, Like Son (2013) — switched babies, DNA testing
P: `RY` Ryōta, `MI` Midori; protagonists; ambivalent/hero · `KE` Keita (raised), `RS` Ryūsei (genetic); children; object ·
`SA` Saiki couple; helper; hero · `NU` nurse; clinician; medical; antagonist; ambivalent · `HO` hospital; medical.
Relations: RY/MI genetic_parent_of RS, rearing_parent_of KE; SA the reverse.
1. [B,R] NU substitute KE↔RS c=impossible (babies), not_asked (parents) p=harm m=malice(envy) → parents deceived
2. HO investigate KE {testing} c=given p=know → parents learn; KE exposed
3. court rule HO (instigator: both couples, who sue) → HO excluded (pays damages); NU disclose NU (confesses) c=self → exposed
4. RY+SA substitute KE↔RS (exchange) c=not_asked p=reproduce m=attachment → KE, RS excluded (lose families), included
5. RS free (runs back) c=self p=evade m=attachment a=not_achieved
6. RY accept KE (apology) → included; both families accept each other
Facets: contemporary; domestic; serious; resolved; nurture_or_will; class.

### 4.8 Strain (2020) — hereditary disease (thin dossier)
P: `PA` Nnamdi & Yemi (carriers); inherited_trait · `EK` Ekene; inherited_trait; child; protagonist · `DR` Dr Hassan; clinician · `GC` genetic counsellor; clinician.
1. [B] PA transmit EK {natural_reproduction} c=impossible p=none → impaired (sickle cell)
2. DR investigate EK {testing} p=know → PA learn, EK exposed
3. GC disclose PA (inheritance pattern) p=know,heal → learns
4. PA remedy EK (care) → not_stated
Facets: contemporary; domestic; serious; not_stated; nature; disability_health; coding_basis thin.

### 4.9 28 Weeks Later (2007) — pathogen / zombie-like
P: `RV` rage virus microbe/population; engineered (prequel); non_sapient · `INF` the infected human/population; altered · `DO` Don; protagonist→antagonist; ambivalent; dies ·
`AL` Alice; inherited_trait (immunity); dies · `TA` Tammy, `AN` Andy (inherited_trait); child; protagonists; hero · `NA` NATO/Gen. Stone; authority; military; opponent; villain ·
`SC` Maj. Scarlet; clinician; military; helper; hero; dies · `DY` Doyle; helper; hero; dies · `NAT` force.
1. [B] INF attack survivors → dies; DO free DO (flees) c=self p=evade m=survival; DO reject AL → excluded
2. NA capture population (District One) p=protect,control m=duty → confined
3. [B] AL transmit AN (heterochromia, immunity) → marked
4. TA+AN free TA+AN (leave the zone) p=reproduce(find mother) m=attachment; NA capture TA, AN, AL → confined
5. SC investigate AL {testing} → exposed (asymptomatic carrier); SC argue NA (keep her for a cure) a=not_achieved
6. DO accept AL (kiss); RV alter DO {infection} c=not_asked p=none → transformed; DO attack AL → dies; DO attack soldiers → dies
7. NA attack population (code red, firebombing) p=control m=duty → dies
8. SC, DY free TA+AN (help escape) p=protect m=compassion; NA attack DY → dies
9. DO attack SC → dies; DO attack AN; RV alter AN {infection} → transformed, marked (carrier); TA attack DO → dies
10. [E] NAT free RV (carried to France) → RV freed; INF attack Paris → dies
Facets: contemporary; society; serious; threat_persists; nature; none.

### 4.10 Lilo & Stitch (2002) — children's, created creature
P: `JU` Jumba; researcher; independent; opponent→helper; ambivalent · `ST` Stitch sapient_nonhuman; engineered; protagonist; hero · `FED` Galactic Federation; authority; government ·
`GA` Gantu; military; opponent; villain · `LI` Lilo; child; protagonist; hero · `NA` Nani; helper · `CB` Cobra Bubbles; authority; government.
1. [B] JU create ST {engineering} c=impossible p=harm m=curiosity_ambition → created
2. FED rule JU (conviction) → confined, excluded; FED rule ST (exile) → confined
3. ST free ST (escape) c=self p=evade m=survival → freed
4. LI accept ST (adopts him at the shelter) → included
5. JU capture ST c=refused a=not_achieved (instigator FED)
6. CB rule LI (removal from Nani) a=not_achieved
7. GA capture ST, LI → confined
8. ST, JU, NA free LI p=protect m=attachment → freed
9. FED rule ST (may stay with Lilo) → included
Facets: contemporary; domestic; comic; resolved; nurture_or_will; minority_allegory.
Computed: defies design (create p=harm → ST later p=protect).

### 4.11 The Boys from Brazil (1978) — cloning, eugenic ideology
P: `MG` Mengele; researcher; criminal; antagonist; villain; dies · `KA` Kameraden; criminal; opponent · `HC` 94 boys human/group; cloned; child; object ·
`BW` Bobby Wheelock (one of HC); cloned; child · `HI` Hitler (genome source) · `LI` Lieberman; investigator; independent; protagonist; hero · `FA` adoptive fathers; bystanders; die · `BE` Bennett; opponent.
Relations: HC genetic_copy_of HI.
1. [B,R] MG create HC {cloning} c=impossible p=replicate,control m=ideology → created
2. [B,R] MG+KA substitute (place clones as adopted sons) / use FA c=uninformed p=replicate → FA deceived, used
3. KA attack Kohler → dies (p=evade: protect the secret)
4. KA attack FA (instigator MG) p=replicate → dies
5. LI investigate MG plan; Bruckner disclose LI (how cloning works) → LI learns
6. KA halt the project (lab destroyed) a=partly
7. MG attack Wheelock → dies; MG attack LI → impaired
8. MG disclose BW (origin) → BW learns; MG argue BW (embrace destiny) a=not_achieved
9. BW attack MG (instrument: dogs) p=harm m=revenge → dies
10. BE argue LI (kill the clones) a=not_achieved; LI protect HC (burns the list) p=protect m=compassion → HC unchanged
Facets: contemporary; society; serious; threat_persists; both; race_ethnicity.
Computed: made attacks maker (BW→MG); ending ambiguous (BW's fascination: heredity_verdict both).

### 4.12 Memories of Murder (2003) — forensics
P: `KI` killer (unidentified); antagonist; villain; unresolved · `PC` Park & Cho; investigator; government; protagonist; ambivalent · `SE` Seo; investigator; protagonist ·
`BA` Baek; layperson; bystander; dies · `HG` Hyeon-gyu; suspect; opponent · `US` US laboratory; researcher; other · `VI` victims human/population; female; die.
1. KI attack VI → dies
2. PC investigate BA (beating, forced confession) c=refused p=know → BA impaired
3. SE investigate KI (deduction) a=not_achieved
4. police investigate HG {testing} (agent US, instigator SE/PC) c=not_asked p=know a=not_achieved → HG unchanged
5. SE attack HG (gunpoint) a=not_achieved; PC protect HG
6. [E] KI free (never caught) → threat persists
Facets: past; community; serious; open; not_addressed; none.
Note: the single genetic act is a failed test; the work clusters with "failed investigation" dramas.

### 4.13 Jurassic Bark (Futurama, 2002) — comedy
P: `FR` Fry; layperson; protagonist; hero · `SE` Seymour animal; non_sapient; object; dead · `PF` Farnsworth; researcher; independent; helper; neutral · `BE` Bender sapient_nonhuman; opponent→helper.
1. FR argue museum (protest) a=achieved → fossil given
2. PF investigate SE's fossil {testing} p=know → feasible
3. PF create SE clone {cloning} instigator FR c=impossible p=replicate m=attachment a=abandoned
4. BE attack fossil (into lava) m=malice(jealousy) a=not_achieved; BE protect fossil (retrieves it) c=self → BE impaired
5. FR halt the cloning p=protect m=attachment a=achieved → SE unchanged
6. [E] (Seymour waited: dramatic irony; no action) → FR deceived (by his own inference)
Facets: future; domestic; mixed (comic → tragic); resolved; not_addressed; none.

### 4.14 The Twilight of the Golds (1997) — prenatal testing
P: `SU` Suzanne; protagonist; hero · `RO` Rob; researcher; academia/medical; opponent; ambivalent→villain · `FE` fetus; unborn; inherited_trait; object · `DA` David (gay brother); inherited_trait; helper; hero · `PG` parents; opponent; ambivalent · `BO` Rob's boss.
1. RO investigate FE {testing} instigator BO c=impossible p=know → FE marked, exposed
2. RO disclose SU, PG → learn
3. RO argue SU (abort) a=not_achieved; RO select FE (abortion) a=not_achieved
4. PG reject DA → excluded; DA reject PG
5. DA argue PG (the "tapestry" speech) a=partly
6. SU accept FE (keeps the baby) → included, created
7. RO reject SU+FE (leaves) → excluded
Facets: contemporary; domestic; serious; resolved; both; sex_gender_sexuality.

### 4.15 X-Men (2000) — natural mutation, no human maker
P: `NAT` force (evolution) · `MU` mutants human/population; inherited_trait · `MG` Magneto; antagonist; ambivalent · `XA` Xavier; researcher; academia; protagonist; hero · `RG` Rogue; child; protagonist ·
`LO` Logan; helper; hero · `KE` Sen. Kelly; authority; government; opponent; villain; dies · `MY` Mystique; opponent.
1. [B] NAT alter MU {mutation} c=impossible p=none a=not_applicable → improved, marked
2. RG attack boyfriend (first kiss) p=none → impaired
3. KE rule MU (Registration Act) p=control m=ideology a=unresolved → excluded
4. MG capture KE; MG alter KE {mutation (machine)} c=refused p=control m=ideology → transformed; later dies
5. KE free KE c=self → freed
6. MG capture RG; MG use RG (powers the machine) c=refused p=control → impaired, used
7. X-Men attack Brotherhood; LO halt the machine → dies(destroyed)
8. LO remedy RG (gives his healing) → improved; LO impaired
9. XA capture MG → confined; [E] MY substitute KE (impersonation) → Senate deceived
Facets: contemporary; society; serious; threat_persists; nature; minority_allegory.

### 4.16 What did not fit, and the fixes made

| problem | where | fix |
|---|---|---|
| Inherited traits with no gain or harm (dispositions, carrier status, a genetic label) had no outcome | Bad Seed, 28 Weeks, Twilight, X-Men | outcome `marked` |
| Being made to serve others had no outcome (surrogacy for pay, organs, power source) | Splice, Never Let Me Go, X-Men | outcome `used` |
| Warnings, advocacy and debate are central and frequent, but are not disclosure | Jurassic Park, Where Are My Children?, Bad Seed, Twilight | act `argue`; "warning ignored" = `argue` + `not_achieved` |
| Purpose for non-genetic acts (passing, fleeing, hiding) | GATTACA, Lilo & Stitch | purpose `evade`; `none` allowed |
| Re-creating a specific being is not "reproduction" | Boys from Brazil, Jurassic Bark, JP | purposes split: `reproduce` vs `replicate` |
| Self-directed acts (suicide, escape, self-experiment, sacrifice) | GATTACA, Bad Seed, 28 Weeks | agent may be a patient; consent `self` |
| Who orders vs who does; weapon vs wielder | JP (Biosyn→Nedry), Twilight (boss), Boys from Brazil (dogs) | optional `instigator`, `instrument` |
| Origins revealed late are the twist of many works | Never Let Me Go, Bad Seed, Boys from Brazil, Like Father | `timing` + `reveal`; fabula order |
| No human agent | X-Men, JP sex change, Splice sex change, 28 Weeks spread, Bad Seed lightning | participants of kind `force` and `microbe` as agents |
| Unwitting carriers | Strain, Bad Seed, 28 Weeks | agent of `transmit` is the parent participant (keeps carrier guilt visible), purpose `none` |
| A character's moral turn (Stitch reformed) is not an act | Lilo & Stitch | computed "defies design" from creation purpose vs later purposes, plus `heredity_verdict` |
| Releasing a creature and rescuing a captive are the same act with different moral colour | JP, 28 Weeks | one leaf `free`; colour comes from purpose, outcomes and framing |
| Abortion not on genetic grounds | Where Are My Children? | coded `select` (decides who is born); see open question 3 |
| Creator–creation sex | Splice | coded `accept`; flagged (open question 4) |
| Thin dossier gives no ending | Strain | `coding_basis: thin`, outcomes `not_stated`; excluded from clustering |
| Single genetic act in a non-genetic plot | Memories of Murder | coding rule: code only acts linked to the genetic thread, its causes and the resolution |

What the tests suggest about story shapes (to be confirmed by clustering, not assumed):

- **making → hold → loss of control → harm → destruction/halt** (Splice, JP);
- **making → use → disclosure to the made → (no) escape** (Never Let Me Go; *The Island* would add `free`);
- **made being escapes → is hunted → is accepted** (Lilo & Stitch; Maximum Ride, Hanna in the open codes);
- **outbreak**: alter{infection} → attack → capture(quarantine) → attack(military) → free → threat persists (28 Weeks);
- **concealed heredity**: transmit/substitute [B,R] → conceal → investigate → disclose → accept/reject (Bad Seed, Like Father, Twilight, GATTACA's subplot);
- **regime**: select/exclude by society → substitute (passing) → investigate → conceal-to-protect (GATTACA);
- **natural minority**: alter{nature} → rule/exclude → capture/use → attack (X-Men);
- **renunciation**: create → halt by the would-be maker (Jurassic Bark; JP's ending).

The same 20 acts carry SF horror, outbreak, domestic drama and comedy, so clusters can cut
across genre (e.g. GATTACA should sit near switched-baby dramas through
`substitute`/`investigate`/`conceal`, not only near SF).

---

## 5. Key design choices and rejected alternatives

| choice | rejected alternative | reason |
|---|---|---|
| Acts defined by what changes in the patient, never by who acts | Propp-style labelled functions ("creature rebels", "creator punished", "warning ignored") | they mix act with participant type and judgement; they are recoverable as computed tokens `act[role→role]` (Propp himself defined dramatis personae by spheres of action) |
| 20 act leaves in 6 groups | ≤15 leaves | below ~18 the information and identity acts collapse, and these are what the drama half of the corpus is made of; the group level (6) gives the coarse alphabet for alignment; a merge path is given |
| `free` covers escape, rescue, release, breach | separate "escape" and "release" | same change of control; perspective and morality come from agent, purpose and framing |
| `technique` as its own slot | technique inside the act ("clone", "engineer") | how something is made must not be mixed with what is done |
| `motive` added | relying on purpose alone, or the rubric's mixed `research_purpose` | curator's rule; the rubric value is a mix (curiosity and revenge are motives, cure and weapon are purposes); mapping provided |
| `narrative_role` and `framing` both | one hero/villain field | structural position and moral judgement differ (Don in 28 Weeks is protagonist then antagonist, framed ambivalent) |
| `kind` without clone/mutant/monster/zombie/super-soldier | the familiar labels | each mixes kind with origin, purpose or behaviour; they are recomputed from kind + genetic_history + outcomes |
| genetic vs rearing parenthood as relations | a "nature/nurture" trait | the dramas turn on the split itself; relations make it countable |
| `closure` facet (Tudor) | ending inferred only from last action | open endings are frequent and not always an action |
| Character types, scientist types, story types, "why it goes wrong": computed | coding Haynes types or story types directly | the brief wants them to come out of the data; coding them would make clustering circular |
| Themes, genre, overall portrayal kept out of clustering | include them | they describe clusters afterwards (as in the methodology doc) |

Left out, and why:
- **Scientific accuracy, visual style, iconography, music**: not story structure; separate study.
- **Emotional subplots unrelated to genetics** (romance, careers): inflate sequences; coded only when they are the genetic act's cause or consequence (Kathy–Tommy is coded because it drives the deferral quest).
- **Specific body horrors, creature anatomy, powers**: content tags, not story slots.
- **Real people and history** (Nazis, Mengele, Mendel): already a theme (`nazi`, `real_science`).
- **A "genetic accuracy" or "plausibility" slot**: belongs to the evaluation if anywhere.
- **Severity scales** (how badly harmed): low reliability for a local model; `impaired` vs `dies` is enough.

---

## 6. Open questions for the curator

1. **Act count.** 20 leaves exceed the ~15 guideline. Keep (my advice), or apply the merge path in §1.1?
2. **Motive as an action slot.** Accept the added slot, or record motive once per participant?
3. **Abortion and non-genetic selection.** Should `select` cover decisions about birth that are not made on hereditary grounds (*Where Are My Children?*), or only hereditary ones (*Twilight of the Golds*, *Black Stork*)? I coded the broad version; the hereditary ground is visible from the patient's traits.
4. **Sexual acts between creator and creation** (*Splice*, *Species*-type stories): code as `accept` (bond), as `use`, or as `attack` when non-consensual? I'd follow consent: `accept` when consensual, `attack` otherwise.
5. **Agent of natural inheritance:** the parents (my choice: keeps carrier guilt visible) or a `force` "heredity"?
6. **Series:** code the main arc (≤15 actions) or each season separately?
7. **`heredity_verdict`** extends the existing `nature_nurture` stance to all works: replace the scope stance, or keep both?
8. **Should `instrument` and `instigator` be mandatory?** They cost little and feed the corporate/military analyses (sponsors), but add coder load.
9. **Validation set for "why things go wrong":** hand-code ~40 works to test the computed rule before trusting it?
