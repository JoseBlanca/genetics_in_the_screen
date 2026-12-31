# Facts sheet: worked examples (read on demand)

Notation: `order. AGENT act{technique; trait} → PATIENT(role, consent; domain:valence:foresight) |
purpose | motive | success | instigator | beneficiary | caused_by`. Omitted slots take their
default (`facts_format.md`). `experimental` is `no` unless shown. The two worked films leave out
`field`: `genetic` for their genetic actions (`facts.md` §5.4), `none` for the rest. [2 §7]

## Jurassic Park (1993)

`central_conflict`: "A businessman's park of cloned dinosaurs escapes his control and kills, as a
scientist warned it would."

Participants: HA Hammond (human, single, authority, corporation, member_of IG, protagonist); WU Wu
(scientist, corporation, member_of IG); IG InGen (organisation, corporation); DN dinosaurs (animal,
population, sentient, origin cloned, genetic_status clone); MA Malcolm (scientist, academia); NE
Nedry (engineer, corporation); BS Biosyn (organisation); VI visitors and staff (human, group); EM
embryos (animal, population, unborn, cloned); PK the park (thing); ID "life cannot be contained"
(idea, natural_order, asserts, borne_out yes, built_to_test yes).

1. WU create{cloning, engineering; whole_genome, sex, fertility} expression contrary → DN(product; reproduction:benefit:unforeseen: made female and sterile, they breed through the frog DNA) | spectacle, contain | orders | achieved | IG | IG
2. IG confine → DN(affected, incapable no_one; liberty:harm:intended) | spectacle | wealth | achieved | none | IG | 1
3. MA argue stance for → HA(addressee), ID(topic) | protect | obligation | failed | none | VI
4. NE use → EM(affected, no_one) (stolen) | acquire | wealth | failed | BS | NE, BS
5. NE free → DN(affected; liberty:benefit:unforeseen), VI(affected; life:harm:unforeseen, after 6) | evade | wealth | achieved | BS | NE, BS | 4
6. DN damage → NE, VI(affected; life:harm) | agency instinctive, motive drive | 5
7. HA halt → PK | protect | obligation | achieved | none | VI | 6

`story_end`: NE `[{"action": 6, "fate": "death"}]`. Context: regime `exceptional`, access
`not_applicable`.

## The Bad Seed (1956)

`central_conflict`: "A mother finds that her little daughter is a murderer, and that the evil may
come from her own blood."

GM Bessie Denker; CH Christine (protagonist); RB Richard Bravo; RH Rhoda (child); FA Rhoda's father;
CL Claude (child); PU Rhoda's future victims (human, population); ID "evil is inherited" (idea,
mind, asserts, borne_out yes). Relations: GM genetic_parent_of CH (secret_to_one: CH does not know;
revealed_late yes); RB rearing_parent_of CH (secret_to_one); CH genetic_parent_of RH (known).

1. GM, not_stated transmit{natural_reproduction; behaviour} expression as_predicted → CH(product; genome:none) agency nonvolitional
2. RB conceal → CH(addressee; mind:harm:intended) (her origin) | protect | love | achieved | none | CH
3. CH, FA transmit{natural_reproduction; behaviour} expression as_predicted → RH(product; genome:none) agency nonvolitional
4. RH damage → CL(affected; life:harm:intended) | acquire | not_stated | achieved | none | RH
5. RB reveal → CH(addressee; mind:harm:unforeseen) (her origin) | inform | obligation | achieved | none | CH | revealed_late yes
6. RB argue stance against → CH(addressee), ID(topic) ("nurture, not nature") | protect | compassion | failed | none | CH
7. CH damage by_heredity yes → RH(affected) | protect | obligation, love | failed (no outcome: RH survives) | none | PU, RH | 4
8. (agent none) damage → RH(affected; life:harm) (lightning)

`story_end`: CL `[{"action": 4, "fate": "death"}]`; RH `[{"action": 8, "fate": "death"}]`. Action 4
is on the thread by S1 (b)/(c): Rhoda acts from the inherited nature the story turns on.

## Acts of the other fields (one line each, invented cases)

| Case | Code |
|---|---|
| a surgeon removes a tumour with an operation done every day; the patient recovers | `care`, `medical`, {surgery}, `heal`, `achieved`, `practice_status: established` |
| the same operation is done well and the patient dies of the tumour | `care` `failed`; the death is the illness's `damage`, agent `none` |
| a surgeon operates drunk and the patient dies | `care`, outcome `life:harm`; not a `damage` (the aim was to heal) |
| a doctor gives a dying woman a drug tried on nobody; she wakes, then relapses | `care`, {drug}, `experimental: yes`, `practice_status: new`, `partly` |
| a couple have a child by IVF at an ordinary clinic | `create`, `reproductive`, {ivf}, technique `not_applicable`, `established`; the child `origin: assisted` |
| the clinic uses the doctor's own sperm and tells nobody | the `create` {insemination, donation}, the mother `source`, `deceived`; a `conceal`, `reproductive` and `genetic` (`trait: kinship`) |
| a scientist inseminates a woman to see what kind of child is born | `create`, `reproductive`, {insemination}, `know`, `experimental: yes`; `genetic` too when it is done to test heredity (`by_heredity: yes`) |
| children are grown in a hatchery, with no cloning | `create`, `reproductive`, {artificial_womb}; `genetic` too when they are selected or designed |
| a clone is grown in a woman or in an artificial womb | `create`, `genetic`, {cloning}; never `reproductive`, technique_reproduction `not_applicable` |
| an alien makes a woman pregnant | field `none`; a human laboratory that fertilises her with alien sperm: `create`, `reproductive` {insemination} |
| a sister offers an egg to a couple, and they call it off | `use` of the donor, `reproductive`, {donation}, `stopped`, when the plot turns on it |
| a grown child looks for the sperm donor and finds him | `discover`, `reproductive`, technique_reproduction {none}; the insemination, before the story, a `create` {insemination, donation}, `backstory: yes` |
| a scientist makes human embryos to study them | `create`, `reproductive` and `medical_research`, {ivf}, `know`, `experimental: yes` |
| a couple pick the embryo without the family's disease | `create`, `reproductive` and `genetic`: {ivf, embryo_choice} and {assisted_reproduction, selection; disease} |
| a psychiatrist signs a sane woman into an asylum at her husband's request | `discover` {assessment} `failed`; `confine` {confinement}, `psychiatric`, instigator the husband, `overridden` |
| a psychiatrist's drug lets a man leave the hospital and go back to work | `care`, `psychiatric`, {drug}, `achieved` |
| a therapist, profession not told, listens to a widower for months; he goes on as before | `care`, `mind_not_stated`, {talking_therapy}, `failed` or `unresolved` |
| a psychologist helps a boy who will not speak to say what he saw | `care`, `psychological`, {talking_therapy}, `achieved`; the telling a `reveal` by the boy |
| a psychologist frightens volunteers to see how long they obey | `use`, `psychological`, {experiment}, `know`, `experimental: yes` |
| a vet saves a farmer's cow, and puts down another | `care` {surgery}; `damage` {putting_down}, `relieve`, the owner `proxy`; both `veterinary` |
| a laboratory gives monkeys a new vaccine to see if it works | `use`, `medical_research`, {vaccine}, `know`, `experimental: yes`, `animal_experiment: yes` |
| a doctor looks in a laboratory for the cause of a disease, with no patient | `discover`, `medical_research`, {examination}, `know` |
| a doctor treats a sick man with a drug under trial, to cure him and to see if it works | `care`, `medical` and `medical_research`, {drug}, `heal` and `know`, `experimental: yes` |
| an army doctor injects healthy soldiers to make them stronger | `use`, `medical_research`, {drug}, `enhance` and `know`, `experimental: yes` |
| a doctor starts the heart of a patient who has just died on the table | `care`, `medical`, {reanimation}, `heal` |
| a scientist puts a being together from corpses and brings it to life | `create`, `medical_research`, technique `not_applicable`; `genetic` only if the story puts it in genetic terms; not `medical`, and the scientist no `profession: doctor` because of it |
| a scientist raises a dead man to prove that it can be done | `care`, field `none` (`genetic` when the story puts it in genetic terms) |
| a woman agrees to carry a couple's child | `use`, field `none`, technique_reproduction {surrogacy}, consent coded; the IVF before it, if it drives the story, is a `create`, `reproductive`, {ivf} |
| a zoologist follows gorillas for years, counting and drawing them | `discover`, `nature_study`, `know`, the gorillas `source`, `animal_experiment: no`, `cost_to_animal: none` |
| she imitates their sounds to see whether they let her near | `use`, `nature_study`, `know`, `experimental: yes`, `animal_experiment: yes`, `none` |
| a collector shoots rare birds for a museum | `damage`, `nature_study`, `know` or `acquire`, `animal_experiment: no`, `injury_or_death` |
| a botanist waters seedlings with sea water to see which live | `use`, `nature_study`, `plant_experiment: yes`, `cost_to_animal: not_applicable` |
| a shark kills a bather; the expert opens a caught shark and says that it is not the one | `damage`, agent the shark, `instinctive`, field `none`; `discover`, `nature_study`, `not_applicable` (found dead); `reveal`, `nature_study` |
| growers have a plague in the vineyards sprayed by a hired crew | `damage`, `nature_practice`, `pest_control`, purpose `protect` or `preserve`, `injury_or_death` |
| a girl teaches orphaned geese their migration with an aircraft | `care`, `nature_practice`, `one_animal`, `disturbance` or `none` as the story shows |
| a doctor helps a dying man to die, as he has asked | `damage`, `medical`, purpose `relieve`, consent `agreed` |
| a police doctor opens a corpse; a profiler describes the killer | `discover`, field `none` |

## Near misses (one per hard boundary)

| Case | Code | Nearly identical case | Code |
|---|---|---|---|
| a clinic runs a DNA test on a man to see if he is the father | `discover`{molecular_test; identity}, the man `source` | a company gives a man an untested gene treatment to see if it works | `use`{engineering; …}, purpose `know`, `experimental: yes` |
| a doctor tells a family their son will die without the operation, and they refuse it | `care` declined by the family, success `stopped` | a doctor's hospital fires him for refusing to falsify results | `reject`, outcome `wealth` |
| an insurer refuses to pay for a gene therapy a girl needs | `care`{engineering; disease}, purpose `heal`, success `stopped` (a declined help) | a company refuses a man a job because of his genome (*GATTACA*) | `reject`, `by_heredity: yes`, technique `none` |
| a lab clones a sheep from an udder cell | `create`{cloning} | an alien force copies a soldier who walked into it, mechanism unknown | `create`{cloning, unexplained}, the double `genetic_status: clone` |
| a radiation leak mutates the townspeople, "evolution in reverse" | `modify`{mutagenesis, evolution} | a breeder selects calmer foxes over twenty generations | `create`{selection, evolution} |
| a virus that turns its hosts into zombies | `modify`{contagion} | a lab virus that only kills | `damage` by the virus (agency `nonvolitional`); its release a `free` with the exposed population as patient |
| an enzyme treatment saves the children (*Extraordinary Measures*) | `care`{biologic}, genetic | an oil treatment slows the disease (*Lorenzo's Oil*) | `care`, not genetic, technique `not_applicable` |
| the state sterilises "unfit" people | `prevent`{selection or none}, `by_heredity: yes`; context access `imposed` | rich parents buy designed embryos at a clinic (*GATTACA*) | `create`{assisted_reproduction, selection}; access `unequal` |
| clones are raised and harvested for organs while everyone else gets transplants (*Never Let Me Go*) | access `imposed` (done to people who cannot refuse) | every citizen may have a free gene screen | access `universal` |
| a mother kills her daughter because she believes her evil inherited (*The Bad Seed*) | `damage`, `by_heredity: yes` | a villain kidnaps a scientist's son to force him to work | `confine`, `by_heredity: no` (kinship as leverage) |
| the made creature kills its maker's bride, from its made fury (*Frankenstein*) | on the thread, S1 (b) | a clone girl is jealous of her friend's boyfriend (*Never Let Me Go*) | off the thread (ordinary life it lives) |
| a scientist says "Have I the right?" and then destroys the incubators | `argue` by him, stance `against`, plus the act | he wonders whether the charges will go off in time | no `argue` (a practical doubt) |
| a guard leaves the cage open, the animal escapes | `free`, `by_omission: yes` | a guard decides not to help a trapped colleague | `free` declined, success `stopped`, `by_omission: no` |

## story_end: who gets one

| Participant | `story_end` |
|---|---|
| the creature who dies in the burning mill | `[{"action": n, "fate": "death"}]` |
| the scientist turned into a fly-hybrid by his own experiment, who then dies | the death, the later action; the transformation is a trait change (`kind`, `hybrid`) |
| the replicant who escapes with the detective | `freedom` |
| the clone who learns her origin and goes on with her life, unchanged | `[]` (no significant ending), the learning a `knows_origin` change |
| the company stripped of its programme by a court | `loss` (an organisation can have one when central) |
| a visitor eaten in one scene who matters for nothing else | `[]` (not central) |

## A work in units (shape only)

A series with the arcs "Egghead" and "Asgard" and one stand-alone episode "Home": `units` lists the
three (`arc`, `arc`, `episode`), each with its own `central_conflict`. A scientist in both arcs has
`units: ["Egghead", "Asgard"]` and `narrative_role: [{"unit": "Egghead", "value": "protagonist"},
{"unit": "Asgard", "value": "minor"}]`; each action carries its unit; the backstory cloning both arcs
rest on is coded once in "Egghead" and cited by `caused_by` from "Asgard".
