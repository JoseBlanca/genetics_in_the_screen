# Coding genetics stories, 5: prototypical stories (draft 2, 2026-12-10)

The stories that genetics fiction keeps retelling, most of them much older than genetics. They
are interesting in themselves (curator), and for the project they are what the scientist types are
for characters: **results of the analysis, never coded labels**. The list is a set of
**references** (curator): the analysis should find these prototypes or others. Prototypes are
combinations of elemental tensions (`6_tensions.md`). Each prototype is defined here as
a pattern over the fact and value judgement analysiss (`2_facts.md`, `3_judgements.md`), so that
whether a work tells it can be computed, and how often each is told, per decade and in which
combinations, becomes a finding.

Draft 2 follows the prototype test (two coders, 41 works, `prototype_test/P` and `Q`): patterns
tightened where they over-matched, examples that failed their own pattern replaced, and the
prototypes the test found missing added.

## Three levels

Prototypes are not all the same kind of thing:

| Level | What it is | Where it shows in the coding |
|---|---|---|
| **plot** | a sequence of actions with a typical ending | actions, their order and `caused_by`, outcomes, fates |
| **figure** | the arc of one participant (the made being, the hero) | one participant's acts, the acts it suffers, its trait changes and fate |
| **world** | the state of the story world, often set before the story begins | context (`regime`, `access`, `practice_at_end`), actions with `backstory: yes`, organisations as agents |

A work can tell several prototypes at once, on different levels or on the same one: *Frankenstein*
is Prometheus + golem + the maker's rejection; *Jurassic Park* is golem + Pandora; a golem plot can
take place in a Brave New World world. So prototypes are matched separately, never as one class per
work. A work may have the shape without the ending; whether matches are all-or-nothing or scored is
for the analysis to decide.

## The prototypes

Each with its story, its core in coding terms, and examples from the database. "Maker" is the agent
of a `create` or `modify`; "product" its patient with role `product`.

### Plots of making and power

| Prototype | The story | Core pattern | Examples |
|---|---|---|---|
| **Prometheus** | someone seizes knowledge or power forbidden to humans and is punished for it | a genetic act with `defies` warning or ban, or done against an endorsed `natural_order` idea; the agent's fate is a harm with `fate_earned: yes` (or an atoning sacrifice). Any purpose: forbidden knowledge (`know`, `mastery`) and the illicit cure (`heal` by forbidden means) are its two variants | *Deep Blue Sea* (illicit cure), *The Island of Dr. Moreau* |
| **Golem** | a maker creates a being to serve; it escapes control and does harm | `create` or `modify` with a purpose that makes the product serve (`labour`, `weapon`, `spectacle`, `control`, `spare_parts`, `food`, `know`) → the product's harm is `caused_by` a `free`, the end of a `confine` or `use`, or the maker's loss of control. A product that harms without having escaped is not a golem | *Jurassic World*, *Morgan* |
| **Frankenstein** | Prometheus + golem, with the maker turning against the creature as the hinge | after the making, the maker or its institution acts against the product (`reject` of its request, `confine`, a `damage` or `prevent` meant to destroy it, even when it fails) → the product `damage`s the maker or others, `caused_by` that act | *Blade Runner* (Tyrell refuses Roy), *Splice*, *Species* |
| **Pandora** | something is released that cannot be put back | `free` (deliberate or not) of a pathogen or organism whose patient is a population of people or an environment, with `life` or `body` harm; or `modify{contagion}` or a pathogen's `damage` spreading through such a population. The released thing need not be engineered; animals let out of pens are not enough | *28 Days Later*, *Outbreak* |
| **The cure that kills** | good intentions bring catastrophe | a genetic act with purpose `heal`, whose `unforeseen` outcomes (or those of the acts `caused_by` it) harm a population or many others. No transgression needed (unlike Prometheus), no release needed (unlike Pandora) | *I Am Legend*, *Rise of the Planet of the Apes* |
| **Jekyll and Hyde** | the experimenter is transformed by his own experiment, and the transformed self does harm | `modify` with the agent as its own patient → `body` or `mind` changes (`kind`, `hybrid`, `mental_state`), often recurring; the transformed self's `damage` | *The Fly*, *Hulk*, *The Amazing Spider-Man* |
| **Pygmalion** | the maker shapes a being and loves or desires it | the maker of a product (or its rearer, `raise`) forms a bond of desire with it: `accept` or `partner_of`, or a sexual `use`. Parental love alone (`rearing_parent_of`) is not Pygmalion | *Alraune*, *Splice* (Clive and Dren) |
| **Orpheus / Lazarus** | bringing back the dead, or cheating one's own death | `create` with purpose `replicate`, the product `continues` a dead participant (or the agent himself: self-resurrection, motive `self_preservation`); often the copy is not the original (`expression` partly or contrary) | *Godsend*, *Replicas*, *Womb*, *The 6th Day* (Drucker) |
| **Faust** | the scientist strikes a bargain and pays the price | either the scientist does what he had refused (`defies: refusal` of his own stance, under an instigator or employer he `works_under`), or he trades his work for youth, health or power for himself (himself as patient, purpose `enhance` or `heal`, motive `self_preservation` or `power`); his fate is a harm with `fate_earned: yes`. Working for a corporation is not enough | *The Amazing Spider-Man* (Connors), *Doctor Who* "The Lazarus Experiment" |
| **The secret experiment** | an organisation experiments on people who do not know it, and it is exposed | `use`, `create` or `modify` by an organisation (or its scientists) on a group or population with consent `unaware` or `deceived` → `discover` and `reveal` of it, often `revealed_late` | *The Third Twin*, *The X-Files* "Eve", *Allegiant* |

### Arcs of the made being

| Prototype | The story | Core pattern | Examples |
|---|---|---|---|
| **Pinocchio** | the made being learns what it is and claims a life as a person | a product with `mind: person` (from the start or by a change) whose `knows_origin` changes from `no` to `yes`, and who then claims a life (`free`, `substitute`, seeks `accept`), against a denial (`conceal` of what it is, `use`, `rule`, `reject`) | *Blade Runner*, *The Island* |
| **The disposable copy** (the harvested) | beings made to be used for their bodies or labour, and used up | `create` with purpose `spare_parts`, `labour` or `reproduce` + `use` of the product's body or life (consent `deceived`, `unaware` or `no_one`), `life` harm intended. Unlike the golem, the products do not turn; unlike Pinocchio, they need not escape | *Never Let Me Go*, *Moon*, *The Island* |
| **Exodus / the persecuted kind** | a kind marked by heredity is persecuted; it may rise and free itself | a population or group of products or carriers is the patient of `confine`, `use`, `rule` or `reject` with `by_heredity: yes` (the persecution); in the rising variant, the population (or a member who leads it, with the group as co-agent) `free`s itself. `social_axis: minority_allegory` | *X-Men* (persecution), *Rise of the Planet of the Apes* (rising) |
| **The uplift** | animals are raised to a human level; either the animal nature returns (reversion) or the uplifted surpass and overthrow their makers (surpassing). Unlike the golem, the aim is to make people, not servants | `create` or `modify` of animals (`kind` animal, often `hybrid`), usually with `mind: person` or a change to it, purpose `reform` or `mastery`, often a `raise` or a law imposed by the maker. Reversion: a `body` or `mind` change back (when a treatment stops, or `expression: contrary`), with an idea "animal nature will out" (claim `mind`, asserts) `borne_out: yes`. Surpassing: the products `free` themselves and overthrow the makers | *The Island of Dr. Moreau* (reversion), *Rise of the Planet of the Apes* (surpassing) |
| **The double** | the copy meets the original: who is the real one? | two participants who `shares_genome_with` (at least one a clone) meet; `knows_origin` or the relation is secret at the start and revealed; `substitute`, identity outcomes in `mind` | *Moon*, *The 6th Day* |

### Plots of heredity

**Nature against nurture: one family, three endings.** Three prototypes read the same question,
"does heredity decide?", tested by the story as one idea in its asserting form (`2_facts.md` §1.2),
and differ by its answer:

| Prototype | The story | Core pattern | Examples |
|---|---|---|---|
| **The curse of the blood** (House of Atreus) | an inherited taint comes out, whatever is done | `transmit` or `create` (assisted, selected) of a `mind` or `disease` trait, `expression: as_predicted`; an idea claim `mind` or `group`, asserts, `borne_out: yes`; efforts against it (`by_heredity`, purpose `reform`, `heal` or `protect`) fail | *The Bad Seed*, *Heredity* (1912), *Alraune* |
| **The prince and the pauper** | a swap or a separation tests nature against nurture | `substitute`, a swapped `raise`, or two who `shares_genome_with` raised apart; the idea is one the work is built to test (`built_to_test: yes`, `2_facts.md` §1.2); `decided_by` says what decides instead; `borne_out` (often `mixed`) tells which side wins | *Trading Places*, *Twins* |
| **Defying destiny** | the hero overcomes the genetic prediction | a genetic test or classification of the protagonist (`discover`, `rule`, `reject` by heredity) predicts or ranks him; he succeeds against it (`conceal`, `substitute`); the idea asserts, `borne_out: no`, `expression: contrary` | *GATTACA* |

| Prototype | The story | Core pattern | Examples |
|---|---|---|---|
| **The foundling** | a hidden origin is discovered | a genetic relation of a central participant `secret_to_one` or `secret_to_both` at the start, or its `knows_origin: no`; `discover` and `reveal` of it, `revealed_late` or the cause of later acts; `bonds` and `mind` outcomes; `accept` or `reject` follows | *Switched at Birth*, *Starbuck* |
| **Oedipus** (kin incest) | an unknowing union between genetic kin | `accept`, `partner_of` or a sexual `use` between two participants with a genetic relation (`genetic_parent_of`, `genetic_sibling_of`, `continues` a parent), usually secret at the start | *Code 46*, *Womb*, *Splice* |
| **The sins of the father** | the child pays for the parent's genetic act | a parent's `modify` (often on himself) followed by a `transmit` of the altered trait to a child (`heritable` was dropped after the pilot: the `transmit` shows it) → the child's story (its body, its persecution, its acts) | *Hulk*, *The Fly II* |

### Plots of action and investigation

| Prototype | The story | Core pattern | Examples |
|---|---|---|---|
| **The crusade** | a race against time for a cure | `discover`, `care` or `modify` (gene therapy) with purpose `heal`, on the genetic thread (trait `disease` or `by_heredity: yes`), `endorsed`; the motive of the agent, of its instigator or of the patient's parent is `love`, `compassion` or `obligation`; opponents `reject` or `halt`; success achieved or partly. The commonest positive story about genetics | *Lorenzo's Oil*, *Extraordinary Measures* |
| **The truth will out** | DNA reveals guilt, innocence or kinship | `discover{molecular_test}` with purpose `identify` → `reveal` → `rule` (verdict, custody) or `free` (exoneration) | *Conviction*, *The Third Twin* |
| **The enemy within** | a made or altered being passes as one of us and threatens us | a product or altered being whose nature is secret to those around it (`conceal`, `substitute`, `revealed_late`) and who `damage`s them; ended by a `discover` and a `damage` or `confine`. Human clones and designed humans count as well as hybrids | *Species*, *The X-Files* "Eve" |

### Worlds

| Prototype | The world | Core pattern | Examples |
|---|---|---|---|
| **Post-apocalyptic** | the application of biological science destroyed the world; we live in the ashes | an early action (often `backstory: yes`), by any technique, whose patient is humanity or the planet (`population`, `environment`) with `life` harm, and most later actions `caused_by` it. Any time setting | *I Am Legend*, *Resident Evil: Extinction*, *28 Days Later* |
| **Brave New World** | controlled reproduction controls society, openly and by force | an organisation (state, corporation) as agent or instigator of `create`, `prevent`, `rule` or `reject` with purpose `control` or `shape_heredity`, or `by_heredity: yes`, on a population; `regime: normalised`; the order is open and enforced (punishment, a ban) | *Brave New World*, *Code 46*, *GATTACA* (its world) |
| **The flawed utopia** | a society perfected by breeding hides its cost or its nature, until it is revealed | as Brave New World, but the organisation `conceal`s the cost or nature of the order from the population → `discover` and `reveal` → `halt` or `free` | Star Trek TNG "The Masterpiece Society", *Allegiant*, *The Island* |

## Open questions

- **Partial matches.** A work may have the shape without the ending (a golem that never escapes).
  Whether matches are all-or-nothing or scored is for the analysis to decide.
- **Missing prototypes.** The analysis reports the works no prototype covers, which is where new
  ones will show. Proposed in the test and not adopted for now: the creature turns on its maker (in
  the golem and Frankenstein), the changeling, the hunt, atonement, the rival products.
