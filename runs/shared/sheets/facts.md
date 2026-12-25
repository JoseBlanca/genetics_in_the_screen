# Facts sheet

You record **what happens** in one work, with no judgement of it, and write `<imdb_id>.facts.json`
as `facts_format.md` says (a slot left at its default may be omitted; the validator writes it in). Evidence: the dossier,
the file your prompt lists. Worked examples, when you need them: `facts_appendix_examples.md`.
Later passes and scripts read your values by name: use only the listed values.
- Keys run top to bottom; the first yes wins. Examples illustrate; the rules decide. Where a rule
  cannot draw a sharp line it says so: judge, code the closest value, write a doubt.
- Traces (`[2 §2.3]`) are for the sheet's editors; skip them. `2` `2_facts.md` · `F`
  `1_foundations.md` · `R` `docs/rulings.md` · `J` `3_judgements.md` · `new` a rule added here ·
  `shared` the shared rules for all fields.

## 0. Ground rules
| # | Rule |
|---|---|
| G1 | Facts, not judgements. Never code a label: victim, villain, monster, mad scientist, hubris, mutant, clone, zombie are results of the analysis. "The creature turns on its maker" is a `damage` whose agent is the product and whose patient its maker. [F principle 4] |
| G2 | Only listed values. Nothing fits → the closest value, and a `proposals` entry (slot, term, definition, the dossier sentence); a proposed term never goes in a slot. [F principle 4] |
| G3 | No empty slot, no `null`. Sentinels: `none` (coded, nothing there) · `not_stated` (the dossier does not say) · `not_applicable` (cannot apply, by rule). Every slot takes them, even where its list does not show them. [F principle 6] |
| G4 | Code only what the dossier states. Plot facts and dialogue count from any section; never a critic's reading, the reception, or an unsourced characterisation ("sinister", "obsessive"); for real events, never a sentence about the real person. [F evidence] |
| G5 | Each action and relation quotes the dossier sentence it is coded from (`evidence`); a slot taken from another sentence quotes it in `evidence_extra`. [F evidence] |
| G6 | Story-world order: traits from a participant's first appearance in the story world; actions in the order they happen in the story, not in the telling. [2 §1] [2 S2] |
| G7 | Blind: never open `works/entries/`, another coder's output, or `source_data/`. [F evidence] |
| G8 | Every place where a rule did not decide → one `doubts` entry (where, chosen, alternative, why). |

## 1. Order of work
1. **Read the dossier once, then write `central_conflict`** (§2), before anything else; never revise it. [R 2026-12-10] [J §6]
2. Decide which fields drive the story (§2.1), then: the whole work, **units**, or `anthology` (§2.2).
3. Find the thread of each field that drives it and segment it (§3).
4. Participants and traits (§4). 5. Actions (§5), then each participant's `story_end` (§4.3).
6. Relations (§6), context (§7), coding notes (§8). Check that every id and `order` you cite exists.

## 2. Fields, central_conflict and units
### 2.1 The fields [shared §2–3]
What the story presents decides, not scientific realism: an impossible operation done to cure a patient is medicine, as a
dinosaur clone is genetics. The fields are equals; each is coded by the same rules.

| Field (id) | What belongs to it |
|---|---|
| `genetic` | genetic science or technology and its products, laboratory-made or weaponised germs, heredity acted on or tested; exactly the genetic actions of §5.4 |
| `reproductive` | bringing about a pregnancy or a birth by technical means: IVF, insemination, egg and sperm donation, frozen or exchanged embryos, artificial wombs and hatcheries (without cloning); the technique used decides, never its purpose or outcome: insemination done for a cruel experiment is `reproductive` as much as a couple's treatment |
| `medical` | diagnosing, treating, operating on, nursing or testing treatments on a living human patient, or deciding not to; developing a drug or vaccine; fighting a natural epidemic; reviving a patient who has just died, as a doctor does; abortion, contraception and ordinary births |
| `psychiatric` | a psychiatrist or a psychiatric institution assessing, treating or confining a person for their mind; brain surgery done to change the mind |
| `psychological` | a psychologist, a psychoanalyst without a medical role, a therapist or a counsellor assessing or treating a person's mind; an experiment on people's minds or behaviour |
| `mind_not_stated` | as the two above, when the story does not say which profession it is: never guess |
| `veterinary` | diagnosing, treating, operating on or putting down an animal as its carer |

| Rule | |
|---|---|
| several fields in one act | choosing an embryo by its genes: `genetic`, `reproductive`; gene therapy: `genetic`, `medical`; cloning: `genetic` only, never `reproductive`, also when the story shows the pregnancy or an artificial womb; ordinary IVF: `reproductive` only (never also `medical`, although doctors do it); psychiatry and psychology are never also `medical` |
| not in any field | autopsies and the work of police doctors (no living patient); a psychologist who only helps the police catch someone, unless they also treat or experiment on someone; magic and prayer; making a being from corpses or raising the dead: not `medical`, unless the person is trying to cure a patient (assembling a being is `genetic`, §5.4); impregnation by an alien or a supernatural being, unless a human doctor or laboratory uses the technique; surrogacy, medical or not: a contested social practice, not assisted reproduction (IVF or another technique that itself drives the story still counts when a surrogate also appears); a doctor's acts outside the work (a love affair, a murder with a gun). A murder by a false prescription is `medical`. A folk healer or a quack counts when the story presents the act as a treatment |
| an experiment on an animal | not `veterinary`: it takes the field it is done for, and `animal_experiment: yes` (§5.5) |
| `fields` | every field with an act in the story, with its `relevance`: `central` (the story is about it: without it there is no story) · `relevant` (a storyline, a recurring element or a turning point: without it part of the plot changes; so is at least a field whose act created the premise) · `mention` (a line, a scene, a background detail: noted, its thread not coded). A field **drives** the story when it is `central` or `relevant`; several may drive one story. In units, one record per unit. When your prompt gives the work's settled fields, use them, and write a doubt if the files contradict them |
| `identification` | on the `genetic` record: `yes` only when the settled fields say so: identifying a person by DNA is then itself the genetic practice the story is about, and its acts are on the thread (S1 (a)). Else `no` |

### 2.2 central_conflict and units [F units] [J §6]
Below, a story is **on a field** when that field drives it.

| Item | Rule |
|---|---|
| `central_conflict` | One sentence, your own words: the conflict at the heart of the story, written on first reading, before coding and without any list of tensions; never revised. None → say so ("no conflict: a procedural investigation"). The one free-text slot, never a value. Form: "A businessman's park of cloned dinosaurs escapes his control and kills, as a scientist warned it would." |
| whole work | A film, an episode, or a series whose story on its fields is one continuing story: one arc; `units: []`; every `unit` `not_applicable`. |
| anthology | A procedural or anthology series with no continuing story on a field (CSI): `coding_basis: anthology`, context only, no actions. |
| units | A series entry with **more than one story on a field**: each continuing arc (short label: `"Egghead"`) and each stand-alone episode on a field the dossier describes is a unit, listed in `units` with its `kind` (`arc` · `episode`) and its own `central_conflict`, written with the work's. [R after stage 2] |
| storylines | A unit is a **storyline**. *Arc:* a story that continues across episodes is one storyline, all its episodes in it, for as long as its central conflict continues (the same beings, project or threat, the same struggle unsettled); when that conflict ends and a new one starts, it is a new storyline, even with the same characters (*Heroes*, a new threat each season: one storyline per season). A season break, a new villain, or a change of sides or of aim does not start a new storyline while the same threat or project is unsettled (curator, 2026-12-22). *Episode:* a stand-alone episode is a storyline of its own when an act of a field, or a claim about it, drives its plot, so that without it the episode would tell another story; a scene or a line is not enough. A germ that is made or developed, or a natural germ that is developed, held or deployed as a weapon, is a genetic act here too, even when no gene is mentioned (§5.4); a natural outbreak is not [R 2026-12-22]. Similar stand-alone episodes (a villain of the week) are never grouped into one unit. *The X-Files*: the mythology episodes are one storyline; each stand-alone monster episode with a genetic plot is its own. A hospital series: a case that runs over several episodes is an arc; an episode built on one case is a storyline of its own [shared §3]. [new: storylines] |
| settled split | When your prompt gives the work's settled storylines, they are your units: use their labels and kinds, and do not split again. An episode listed in two storylines carries actions of both: code each action in the storyline it moves (curator, 2026-12-22). Write a doubt if the files contradict them. [new: storylines] |
| in units | Every action has `unit`; every participant lists its `units`; `narrative_role` is given per unit. Backstory shared by units is coded once, in the first unit it serves, and cited by `caused_by` from the others; `order` runs on across units. [new: notes F2] |
| setting only | A storyline (arc or episode) in which the fields are only the background: no action passes S1, because no act of a field moves it, nothing in it is made or altered by a genetic act and nothing ties its acts to a natural kind's genetics (S1 (b)). It is not a unit; say in a doubt which storyline was left out and why. A made or altered cause in the background is not setting only: what follows from it is on the thread (an engineered virus behind a zombie world: S1 (b), (e)). |
| thin series | Very many episodes and a one-paragraph dossier: one arc, `coding_basis: thin`, a doubt. |
| serial part | Part I of a serial may read the next part's dossier, if it exists, for the resolution, quoting it with its id. |

## 3. The thread and segmentation [2 §3]
Each field that drives the story has its thread, followed by the same rules; one action can be on several.
| # | Rule |
|---|---|
| S1 | Code an action only if **(a)** it is an act of a field that drives the story (§2.1; genetic: §5.4); or **(b)** an agent or patient is a genetic product (exists through a genetic act: made, cloned, engineered, changed) and the act comes from its making (made nature, powers or purpose, or how its status leads others to treat it), even if the making came before the story; not ordinary life it lives; you judge (Stitch's engineered destruction: on; a clone's ordinary jealousy, Ruth in *Never Let Me Go*: off). Ordinary conception makes no product unless the being was conceived for a genetic purpose (a donor for a sibling, a eugenic breeding); or an agent or patient has another `genetic_status` and the dossier names it as a reason for the act (for a natural inborn kind, such as people born with powers, only where the story ties the act to the kind's genetics at that point: a gene test or DNA record, breeding, a cure, an experiment or a programme to change the kind, an argument about heredity the story takes up; a label the work gave the kind elsewhere is not enough: a lynching of a man born with a power is off unless it is); or the being was conceived by assisted reproduction, and the act comes from that making (on that field's thread only). **A person who has been treated is not a product:** their later acts are on the thread only when they come from the treatment, its failure or what it did to them (a patient left without speech by an operation who attacks the surgeon: on; a cured patient's divorce: off) [shared §3]; **(c)** it is one `caused_by` step from an (a) or (b) action, causing it or following directly; **(d)** it ends the story of a participant central to the thread (S9); **(e)** in a pathogen work (a made germ on the `genetic` thread, a natural epidemic on the `medical` one), the pathogen's spread and the acts that fight, exploit or lie about it. Nothing further: a thriller that follows from one act of a field is not coded whole. [R trial round 2] |
| S2 | Backstory goes where it happened in the story world (`backstory: yes`). |
| S3 | A new action when the agent, the act or the purpose changes. The same act on several patients at once is one action; repeated identical acts, one action on the group; two agents on opposite sides, two actions. |
| S4, S5 | Preparation merges into the act it prepares, except the making of a germ: making a virus or other microbe is always its own `create`, the microbe its `product`, even when it is made only to be used at once (an engineered virus inside an injection); making beings is not an exception [new: pending 6]. Consequences are outcomes of the act that caused them, unless a participant acts anew or a non-volitional process reaches new patients. |
| S6 | One participant per will. Every named scientist or clinician performing an act of a field is a participant (`member_of` the organisation); a named assistant who takes part is a co-agent and `works_under` whom they answer to; an unnamed performer ("the programme's scientists") is a group of the right expertise. A member acting for its group: the group is co-agent; individual products are `member_of` their population. |
| S7 | Speech is an action when it moves a fact about the thread (`reveal`, `conceal`) or urges a course or voices an idea about it (`argue`). Narration or title cards stating a view: `argue` by `the_work`. |
| S8 | Aim at about 15 actions per film, 10 per episode, 15 per serial (in units: per unit; a storyline over more than one season: about 15 per season, curator 2026-12-22), merging minor steps: a target, never a cap, counting only unprotected actions. In a hospital story with many patients, code the cases that drive the story and leave out the passing ones [shared §3]. **Never drop:** ends of stories; acts testing an idea the work is built to test; the maker's acts against its product and the product's against its maker; the `discover` or `reveal` of a central being's origin. Over target → a doubt. |
| S9 | For each participant central to the thread, code the action that ends its story if the dossier states it, and record it in `story_end` (§4.3). |
| S10 | `transmit`: agents are the parent(s) the story names as the variant's source (unnamed: `not_stated`); the child is the `product`; agency `nonvolitional`, or `intentional` when the parents knew the risk. |
| S11 | No field drives the story, they are only mentioned: only the acts of the fields, acts done because of a genetic status, and ends of beings with one; `coding_basis: minor`. |

## 4. Participants [2 §1]
Anything in a coded action (agent, patient, instigator, beneficiary) or relation; characters in none
are left out. Agentless causes (a spontaneous mutation, lightning) are not participants: agent
`none`. A named beneficiary not yet listed ("future patients") becomes a population participant.
### 4.1 Traits of concrete participants
| Trait | Values and key |
|---|---|
| `kind` (several) | `human` · `animal` · `plant` · `microbe` · `alien` · `machine` · `supernatural` · `environment` (ecosystem, crops, planet) · `thing` (sample, serum, record, lab, project; embryos are beings) · `contested` + candidates (Deckard: `contested`, `human`, `machine`). Several for a being of several kinds (Dren: `human`, `animal`) |
| `hybrid` | `yes` (genome presented as a mix of species; one transgene is not enough) · `no` · `not_applicable` |
| `collectivity` | `single` · `group` (a few, distinguishable) · `organisation` (one will: company, army, state) · `population` (not distinguishable: the clones, the infected, humanity) |
| `origin` | `natural` (never changed by people) · `assisted` · `selected` · `cloned` · `engineered` (designed from the start) · `altered` (began as nature made it, then a person's act changed its body or genome, on purpose or by accident: a mutagen, a serum, an engineered plague, bomb tests, radiation; whether on purpose is coded on the act. Only a change of its genetics, also when the story does not name the genes: a mutation, a transformation by a serum or a made germ. Not technology or surgery: an implant or a cyborg's parts, a transplant, a sex change, a sterilisation; nor a drug, or being shrunk or grown faster. A being that inherits the change, and shows it, is `altered` too; one changed back to normal stays `altered`) · `assembled` (body parts joined, reanimated) · `contested` · `not_stated` · `not_applicable`. Always coded; a member of a made population takes its origin. A being changed by nature alone (a natural mutant) stays `natural`: never `altered`. As every trait, coded at its first appearance (G6): altered before the story → `altered`; altered in the story → `natural`, with a `changes` record to `altered` [new: pending 5] |
| `genetic_status` (several) | `clone` (made as a copy, by any means) · `identical_twin` · `disease_variant` (hereditary disease, carrier, predicted risk) · `trait_variant` (power, talent, temperament, designed trait) · `lineage` (a line treated as heritably distinct: royal blood, a cursed family, a "race" in hereditarian films) · `none` · `not_applicable` |
| `variant_origin` | variants only: `inherited` · `new_mutation` (natural: the X-Men) · `induced` · `not_stated` · `not_applicable` |
| `knows_origin` | beings whose origin or status is an issue (clones, products, switched or donor-conceived children, carriers): `yes` · `no` · `not_applicable`; no → yes is the turn of many stories |
| `mind` | `person` · `sentient` (feels, does not reason) · `non_sentient` · `contested` · `not_applicable` |
| `life_stage` | `unborn` · `child` · `adolescent` · `adult` · `mixed` · `not_applicable`, as the story presents it |
| `sex`, `gender` | `female` · `male` · `intersex` · `mixed` · `not_stated` · `not_applicable`. `gender` only when it differs from sex or is at issue: `woman` · `man` · `other` · `mixed`; else `not_applicable` |
| `expertise` (several) | `scientist` · `clinician` (psychiatrists, psychologists, nurses and vets included) · `investigator` · `authority` · `operative` · `legal` · `engineer` (machines) · `lay` · `not_applicable`. Treats or tests patients → `clinician`; shown doing research → add `scientist`; runs the organisation → add `authority` |
| `profession` (several) | of a `clinician`, as the story presents them: `doctor` (someone the story shows treating patients: a scientist who makes beings or raises the dead is not one because of that) · `nurse_midwife` · `psychiatrist` · `psychologist` (psychoanalysts and counsellors without a medical role included) · `therapist_not_stated` (treats minds, the story does not say as which) · `vet` · `healer` (folk healer, quack) · `other`; everyone else `not_applicable` [shared §2] |
| `affiliation` | the organisation it acts for: `independent` (professional on own account) · `family` (a family acting as a body: a family firm, parents commissioning a child) · `corporation` · `military` · `civil_government` (incl. intelligence) · `academia` · `medical_institution` (hospital, clinic, asylum, practice) · `criminal` · `religious` · `community` · `unknown` (exists, unnamed) · `not_applicable` (acts for none: most lay people, children, animals, things) |
| `narrative_role` | `protagonist` (several allowed) · `antagonist` · `supporting` · `minor` · `not_applicable` (things, abstract); a place in the structure, not a judgement; can change. In units: a list `[{"unit", "value"}]` [new: notes F2] |

How a scientist or clinician is portrayed (attitude to the work, warmth, fixation, mental state, manner, practical sense, life outside work, method) is not coded here: the practitioners step codes it [new: pending 1]. A trait that does not apply takes `not_applicable`. **Changes:** one `changes` record per new value:
`trait`, `value`, `after` (the `order` of the last action before it: when, not why), `because_of`
(contributing `order`s, and/or `development`, or `not_stated`); name one action only when the
dossier points to it (Brundle: `kind` human → human, animal; Don: protagonist → antagonist).
### 4.2 Abstract participants and ideas [2 §1.2]
| Item | Rule |
|---|---|
| `abstract` | `knowledge` (known or sought: the secret of life, the truth about an origin) · `idea` (a claim about heredity: evil is inherited; or about what a field's practice can or may do: minds can be cured by force) · `practice` (a technique as a whole, coded when something is done to it as a whole, **and always** when the world has a genetic regime, §7: the registry of *GATTACA*) |
| ideas | An idea voiced is the `topic` of the speech act. The **ideas the work is built to test** are listed even when no action names them (`built_to_test: yes`; *Trading Places*: "breeding decides"). A tested question of heredity is **one** idea in its asserting form, "heredity decides X"; characters' positions are `argue` with `stance` (*Alraune*'s experimenter argues against it). One idea voiced by two characters about one person stays one idea |
| `claim` | `health` · `body` (appearance, abilities, lifespan) · `mind` (character, intelligence, behaviour, criminality, insanity; a made being's nature resurfacing) · `group` (worth of races, classes, bloodlines; purity; eugenic improvement) · `identity` · `natural_order` (meddling with heredity, or with life and death, is wrong, cannot be controlled) · `practice` (a field's practice does what it claims, or may be used so) [shared §1] |
| `polarity` | `asserts` (heredity decides) · `denies`. `natural_order`: `asserts` = meddling wrong or uncontrollable; `denies` = it may be mastered. `practice`: `asserts` = it works or is right; `denies` = it does not, or is wrong. From the work's view, never by whether it is good science |
| `borne_out` | do story-world events bear it out? `yes` · `no` · `mixed` · `open` · `not_tested`. When `no`/`mixed`, `decided_by` (several): `upbringing` · `circumstances` · `will` · `chance` · `not_stated`; else `not_applicable`. *Trading Places*: `no`, `circumstances`; *GATTACA* "genes decide what one can achieve": `no`, `will`; *The Bad Seed*: `yes` |
### 4.3 story_end: the action that ends a participant's story [2 S9] [new: notes F1]
For each concrete participant central to the thread whose story the dossier ends with a significant
outcome: `action` (the `order` of the ending action; the participant is its patient with that
outcome, or its agent gaining or losing by it) and `fate`: `death` · `transformation` (body, genome
or mind changed for good) · `captivity` · `freedom` (escape, release) · `gain` (a bond, standing,
wealth or health won) · `loss` (bonds, standing or wealth lost: ruin, exile). One record per unit in
which its story ends. `[]` when the ending is not significant, not stated, or the participant not
central: your judgement (the hero who survives unchanged: `[]`; the clone who dies on the operating
table: `death`). A stated ending always has its action (S9). Write `story_end` for every concrete
participant, `[]` included: it has no default.

## 5. Actions [2 §2]
> An **agent** does an **act** to a **patient**, with or without **consent**, for a **purpose** (out of a
> **motive**), with more or less **success**; the action has **outcomes** for each patient.

Every act takes its `field` (§5.4). Name the act by the **change in the patient**; intention goes in purpose and foresight (Nedry
disables the fences to escape: `free`, purpose `evade`, `unforeseen`). Only for `damage`/`care` does
the intention for the body decide.
### 5.1 Act: the key [2 §2.3]
| # | Question | Act |
|---|---|---|
| A1 | A new being begins to exist? | by ordinary descent with an inherited variant the story cares about → `transmit`; otherwise (clone, engineer, IVF, insemination; a new being assembled from bodies; a virus, vaccine, enzyme or new drug made in a lab) → `create`. Kept from being conceived, born or reproducing (sterilisation, abortion, destroying embryos, a ban on breeding) → `prevent` |
| A2 | An existing genome changes? | `modify` (engineering, gene therapy, serum, mutagen, spontaneous mutation; a pathogen that transforms its host: technique `contagion`; one that only sickens or kills: `damage`) |
| A3 | Its lot changes, genome unchanged? | intended worse, or worsened without intent → `damage` (injure, kill, ruin, frame); better or safer → `care` (drug, vaccine, operation, therapy, nursing, birth attended, a dead person brought back as themselves, guarding, rescue from danger). A killing is always `damage`, a mercy killing too (purpose `relieve`, consent coded) |
| A4 | What someone knows changes? | own inquiry, test, overhearing → `discover`; told → `reveal`; hidden or falsified → `conceal`; an identity occupied → `substitute`; a course urged or idea voiced → `argue` (testimony of a fact: `reveal`) |
| A5 | Who holds it changes? | made to serve another's ends (organs, eggs, DNA taken; labour, surrogacy, display, experiment) → `use`; held as an end (prison, quarantine, asylum, zoo) → `confine`; released, escaped, a pathogen let out → `free` |
| A6 | Status, bonds, upbringing? | a state, court or law decides → `rule`; upbringing arranged → `raise`; bond formed → `accept`; bond broken, job refused, excluded, persecuted → `reject` |
| A7 | A project, samples, records or an institution of a field? | ended, destroyed, renounced → `halt` (it takes the `technique` and `trait` of the project it ends) |
### 5.2 Hard cases [2 §2.3] [R after the pilot, stage 1, 1b, stopped stage 2]
| Case | Code |
|---|---|
| a test and its telling | two actions: `discover` by the tester (tested being `source`), `reveal` to whoever is told; the harm of learning sits on the `reveal` |
| what a being is vs an intervention | diagnosis, DNA test, forensic match → `discover`; a trial or self-test of a treatment, an experiment on people (one `use`, its parts as outcomes) → `use`, purpose `know`, `experimental: yes`; when the experiment changes the subjects' genes, two actions: the `use` and a `modify` (the change, `caused_by` the use, `experimental: yes`), so the subjects become `altered` (curator, 2026-12-22) |
| a treatment that harms | meant to better the patient, whatever it does → `care`, with the harm as its outcome (`unforeseen` or `foreseen`) and `success` against its purpose; done to punish, subdue or be rid of the person → `damage` or `confine`, though called a treatment [shared §5] |
| the illness itself | not an outcome of the treatment: an illness that kills despite proper care is a `damage` with agent `none` (or the germ; an inherited one stays with its `transmit`), the `care` `failed` [shared §5] |
| an assessment | an examination, a diagnosis, a judgement that someone is sane or insane → `discover` (a wrong one: `failed`); telling it → `reveal`; the commitment that follows → `confine` |
| talking therapy | one `care` for the course of treatment; a new action where it turns (a breakthrough that is a `reveal`, a breach of trust, an end) |
| putting down an animal | `damage`, purpose `relieve` when done for its sake (A3) |
| donating eggs or sperm, carrying a child for others | `use` of the donor or carrier, by whoever takes or commissions: a donor's is `reproductive`, a surrogate's `field: none` with technique_reproduction `surrogacy`; a conception by IVF or insemination is a `create`, its child `origin: assisted` |
| **declining** a test, treatment or help; leaving in peril someone one could help | the act declined, decliner as agent, `success: stopped`, keeping the **technique, trait and purpose of what is declined**: a gene therapy refused, or its funding or trial place refused, is `care` {`engineering`; `disease`}, purpose `heal`, stopped. A doctor deciding not to treat (*The Black Stork*): `care` stopped, the death its outcome. Never `reject` (bonds, jobs, memberships) nor `by_omission` [new: notes F4] |
| a refusal later reversed | not coded: it is the consent of the act that happens (`agreed`, or `coerced` if threatened) |
| a moral hesitation over one's own act ("Have I the right?") | `argue` by that agent, stance `against`, even when the act goes ahead; practical second thoughts are not |
| forgoing children so as not to pass on a hereditary trait | `prevent`, `by_heredity: yes`, technique `none` (*Married in Name Only*); other reasons: not coded. Contraception, sterilisation or an abortion by medical means: `prevent`, field `medical` (also `genetic` when `by_heredity`) |
| a condition built into a product (sterility, kill switch) | an outcome of the `create` |
| donor overuse (533 children) | the `create`, donor `source` (consent on the extent of use); a donor paid is also an agent, with his motive |
| sex the thread turns on | mutual → `accept`; imposed → `use`; consent coded |
| a product, sample or project seized, stolen or shut down by others | the previous holder is also an `affected` patient, outcome `wealth` or `standing` |
| the maker against its product, after the making | refusing its request about its life, body or bonds → `reject` (the request: `argue`); trying to destroy or disable it → `damage` (`prevent` if it stops reproduction), coded even when it fails |
| a released pathogen or organism | `free`, the exposed population as patient, with its outcomes, also when it only sickens or kills. A made germ's release is genetic (technique `biologic`); a made creature's release is not (technique `not_applicable`: the making was genetic, as *Jurassic Park*'s escape is not) (curator, 2026-12-22) |
| an accident | an intentional act with an `unforeseen` outcome, on that act (an infection from a spill); later spread host to host: the pathogen as agent |
| plans never carried out | not coded |
### 5.3 Agent and agency [2 §2.2]
`agents`: whom the story holds responsible; several only when they act together; a subordinate who
only executes (henchman, set-on dog) is not coded, unless it is a being people made or altered (`origin`
`assisted`, `selected`, `cloned`, `engineered`, `altered` or `assembled`): then it is a co-agent beside whoever ordered the act (a made giant sent to crush a
parliament; altered convicts sent to attack) [new: pending 7]. `the_work` (narration or title cards stating a
view: only `argue`, `reveal`; `intentional`, motive `belief`) · `contested` + candidates ·
`not_stated` · `none` (no cause). A contagion's agent is the pathogen, not the host.
`agency` key: a cause? no → `none`; pursues a goal? no → `nonvolitional`; deliberates? no →
`instinctive`; else `intentional`; also `not_stated`, `contested` (accident or not left open).
`instinctive` (animals, zombies, programmed creatures): purpose, success, foresight
`not_applicable`, motive `drive`. `nonvolitional` (a pathogen; parents passing on a variant
unknowingly) and `none`: purpose, motive, success, foresight `not_applicable`.
### 5.4 Field, technique, trait [2 §2.4–2.5]
| Item | Rule |
|---|---|
| `field` (several) | the fields the act belongs to (§2.1), or `none`. An act belongs to a field when it does, orders, declines, ends, tells or hides the field's practice, whether or not that field drives the story. `genetic` exactly when the next rows make it a genetic action. `none` for an `argue` (the idea or practice it is about has its own `field`) and for acts on the thread by ordinary means (a rescue, a chase, a killing) [shared §4] |
| genetic action | act `create` (drugs, ordinary medicine and ordinary IVF apart: next rows; a being assembled from bodies is one, technique `none`, and never `medical` because of that), `transmit`, `modify`; a `prevent` by a genetic technique, on a product, or `by_heredity`; a `discover`/`reveal`/`conceal` of a genetic fact (`trait` not `none`); a `use` taking DNA or genetic material for its genes (blood only when taken for its genes); a `care`/`damage` with a biological agent; any act `by_heredity: yes`. An abortion for social reasons is not genetic (`medical`). An `argue` is never genetic: technique `not_applicable`, trait `none`; the idea it voices carries the claim |
| biological agent or drug | a virus, vaccine, enzyme, antibody, engineered cells: making it is `create`, treating or harming with it is genetic, technique `biologic`, **only when the story makes it genetic**: made by genetic engineering, changing or repairing genes, presented as genetic, or current genetics in ordinary medicine shown as such (a genetic test or diagnosis, embryo screening). Otherwise a vaccine, serum, transfusion, stem cells or antibodies are ordinary medicine: `not_applicable` (a vaccine against a natural virus; a serum from a survivor's blood; a stem-cell transplant the story never calls genetic) [R 2026-12-18]. Harming with a made pathogen stays genetic. A **made pathogen** includes one the story says was developed, even with no method named, and a natural germ that researchers develop, hold or deploy as a weapon: its making or development is a `create` (technique `not_stated` when unexplained), and its release, spread and use are genetic. Origin: developed or made → `engineered`; a natural strain only turned into a weapon keeps `natural` [R 2026-12-22, after *Pandemic*]. Only a natural outbreak with no lab or weapons involvement is not genetic (`medical`). A cure, vaccine or serum against a made germ is judged by itself: ordinary medicine (`not_applicable`) unless the story makes the cure genetic (engineered, or its genes discussed); it is still coded as an act fighting the pathogen (S1 e) [R 2026-12-22]. A drug, oil, poison, chemical: not genetic, even made in a lab (*Lorenzo's Oil*). An unclear remedy ("a serum"): biological words (strain, antibodies, gene, DNA) → biological; else a drug [R after stage 2] |
| `technique` (several) | the genetic technique, and the scripts' marker of a genetic action. Non-genetic → `not_applicable`; genetic, method not given → `not_stated`; genetic by its patient, product or reason, no genetic method (explosives on incubators, bodies from corpses, a job refused by genotype) → `none`. Values: `natural_reproduction` · `assisted_reproduction` · `selection` · `cloning` · `engineering` · `mutagenesis` (radiation only when framed genetically) · `contagion` · `spontaneous` (one natural mutation) · `recombination` (a natural gene exchange making a new organism) · `evolution` · `upbringing` · `swap` (nurture done `by_heredity`) · `molecular_test` · `inference` (records, resemblance, symptoms) · `biologic` · `unexplained` · `none` · `not_stated` A `create` by `assisted_reproduction` alone (ordinary IVF or insemination to have a child: no selection, gene test or change, not `by_heredity`) is not genetic: `not_applicable`, field `reproductive` [R 2026-12-18]; what the child inherits stays a `transmit`. |
| `technique_reproduction` (several) | field `reproductive`: `ivf` · `insemination` · `donation` · `surrogacy` (only marks that a surrogate carries the child: written on any act that shows it, whatever its field, and never by itself a reason for `reproductive`) · `freezing` (freezing or storage) · `embryo_choice` · `artificial_womb` · `none` (of the field, no technique used: a secret kept, a clinic closed) · `not_stated`; other acts `not_applicable` [shared §4] |
| `technique_care` (several) | fields `medical` and `veterinary`: `surgery` · `transplant` · `drug` · `vaccine` · `examination` (examination or test) · `nursing` (nursing or basic care, a birth attended) · `device` (implant or device) · `reanimation` (reviving a patient who has just died; raising the dead otherwise is not of the field) · `putting_down` · `other` · `none` · `not_stated`; other acts `not_applicable` [shared §4] |
| `technique_mind` (several) | fields `psychiatric`, `psychological`, `mind_not_stated`: `talking_therapy` · `hypnosis` · `drug` · `shock` · `brain_surgery` · `confinement` · `assessment` · `experiment` · `other` · `none` · `not_stated`; other acts `not_applicable` [shared §4] |
| by the operation, whoever does it | a `create` whose product is a genetic copy of an existing being (`genetic_status: clone`) takes `cloning`, whether a lab, an alien force or magic makes it (the doubles of *Annihilation*), plus `unexplained` if no mechanism is given. `evolution` for change the work frames as evolution: over generations, or accelerated or reversed in a body ("atavism, evolution in reverse", "the next step of evolution"). `unexplained` alone only when neither the operation nor its result is named [new: notes F3, F5] |
| `trait` (several) | genetic actions: `disease` · `intelligence` · `ability` (strength, senses, powers) · `behaviour` (temperament, criminality, morality) · `sexuality` · `appearance` · `sex` · `ancestry` (descent from a people, a line or a species) · `kinship` (a family tie: parentage, siblings) · `lifespan` · `fertility` · `identity` (who someone is: an impostor, a clone) · `whole_genome` (no feature is the point) · `origin` (whether something was made, changed or is natural: a lab-made virus kept secret, the reveal that a being was engineered; only on `discover`, `reveal`, `conceal`) [R 2026-12-22] · `none` · `not_stated`. Non-genetic: `none` |
### 5.5 Further slots of the act [2 §2.4–2.5]
| Slot | Rule |
|---|---|
| `by_heredity` | `yes` · `no`: done **because of** what the patient inherits (genotype, origin, lineage, status, a designed nature; or the agent's own heredity), or **to test, reproduce or counter** it, also as one reason among several (GATTACA's job refusal; the Dukes' swap; a eugenic upbringing, *My Daughter Hildegart*: `raise`, technique `upbringing`). Not: kinship as mere leverage (a hostage taken as someone's son); a far-fetched inherited property (ancestral memories in the genes) |
| `by_omission` | `yes` only when the dossier makes the agent's failure to do what it should the cause of the outcome (skimped containment); named by its effect; `no` on every other action. A deliberate refusal to help is a declined help |
| `defies` (several) | actions with an intentional agent, genetic or not: `warning` (warned or objected to beforehand, by anyone; or after the work began, when the work then goes on: marked on the act that continues, and a continuation that would merge into the first act under S3 is then its own action [new: pending 8]) · `ban` (law, court, institution's rules, employer) · `refusal` (the patient's, or the agent's own earlier one) · `none` (default) · `not_stated` (mentioned, unclear if defied); other agencies `not_applicable` |
| `expression` | `create`, `modify`, `transmit`: does the trait show as the **agent** designed or predicted? `as_predicted` · `partly` · `contrary` · `not_shown` (Hanna, engineered to feel no pity, is kind: `contrary`; Rhoda's inherited evil: `as_predicted`); else `not_applicable` |
| `stance` | `argue`, `reveal` whose topic is an idea or practice: `for` · `against` (urging that testing stop: `against` the practice); else `not_applicable` |
| `experimental` | `yes` when the act tries an untested or unapproved intervention on a living patient, or uses one as a research subject (a trial, an experiment, samples or flesh taken to study it, embryos tried in an artificial womb, unapproved drugs given to IVF patients); else `no`. Research and a making in one act (cloning embryos to test a theory): the `create` is `experimental`, the beings used are `source` or `affected` patients with consent. Add purpose `know` when knowing is an aim (a taste test of the product) [new: notes F6] |
| `animal_experiment` | `yes` when the act tries something on an animal, or uses one, to learn from it or to test a product, in whatever field; else `no`. Treating a sick animal is not one, unless an untested treatment is tried on it to learn from it [shared §2, §4] |
| `practice_status` | acts that carry out, order, decline or end a practice of a field: how established is the practice **in the story's world, when the act is done**? `established` (ordinary practitioners do it as a matter of course) · `new` (known, but recent, rare or still being tried) · `unheard_of` (nobody is known to have done it before, or people did not think it possible) · `not_stated`. Judge it from the story, not from the technique's real history, and apart from three neighbours: whether it is legal or secret (`regime`), whether it is an untested treatment tried on a patient (`experimental`), whether it is realistic (`realism`). Victor Frankenstein's creature: `unheard_of`; a routine appendix operation: `established`; ordinary abortions done in secret where they are banned: `established`. `reveal`, `conceal`, `argue`, `transmit`, acts with no human agent and acts of no field: `not_applicable` [shared §4] |
### 5.6 Patients, consent [2 §2.6–2.7]
| `role` (first that fits; once per action) | `affected` (existed, is changed; bystanders too) · `product` (begins to exist: `create`, `transmit`) · `source` (its body or genome is the material: original, donor, tested person) · `prevented` (would have existed: a population) · `carrier` (gestates a being not its own genetically) · `addressee` (told, warned, deceived) · `topic` (the knowledge, idea or practice the act is about) |
|---|---|
| who is listed | every `discover`, `reveal`, `conceal`, `argue` has exactly one `topic`, and an `addressee` only when named; a `damage`, `free`, `care` lists every named participant it changes; an unnamed crowd is one population; the agent is also a patient when changed by its own act or gaining or losing by it (self-experiment, escape, fame) |
| `consent`: where | only for a patient whose body, genome, life or liberty the act takes or changes (`affected` in such an act, `source`, `carrier`, `prevented`; the person tested, also by a covert DNA test), in acts of a field, `use`, `confine`, medical `care`, `free` of an organism or pathogen, sex, `damage` with purpose `relieve`. `not_applicable` for `addressee`, `topic` and `product`, on `reject`, `rule`, `raise`, `argue`, `reveal`, `conceal`, and for things and abstract participants; `not_stated` when not said (not counted as missing) |
| `consent`: key | could it decide (mind and life stage in the story; adolescents capable unless the story makes it the parents' decision)? **no** → `proxy` (a guardian decided, informed) · `proxy_deceived` (misled) · `no_one`. The agent and its instigator are never proxy for their own act (an owner experimenting on its animals: `no_one`), except a parent acting for its own child's benefit. An owner who agrees to a vet treating their animal is its `proxy`. **yes** → a false account? `deceived` → knew? no `unaware` → agreed? no `overridden` → freely? no `coerced` (threat, captivity, a need it could not refuse; payment only if refusing means serious hardship) → `agreed` |
### 5.7 Outcomes (per patient, several) [2 §2.8]
| Slot | Values |
|---|---|
| `domain` | `life` (death, life saved) · `body` (health, injury, ability, transformation) · `genome` (altered, variant received; valence may be `none`) · `mind` (memory, sanity, sense of self, knowing one's origin) · `liberty` · `standing` (rights, status, reputation) · `bonds` · `reproduction` · `wealth` |
| `valence` | `harm` · `benefit` · `none`, from the patient's side |
| `foresight` | intentional agents, else `not_applicable`: `intended` (sought, or the chosen means) · `foreseen` (knew the risk, was warned) · `unforeseen` · `contested` · `not_stated` |
| `after` | for an outcome later than its act: the `order` of the last action before it |
| rules | Coming into existence is never a harm or benefit; a product's outcomes are only conditions built into it, valence `none` unless shown suffered or welcomed. An outcome is what **this act** changed (a failed killing has no `life` outcome; a death from the illness is not an outcome of the treatment that failed to stop it; the onset of an inherited disease belongs to the `transmit`). Unintended effects are outcomes of the act. Abstract participants have none |
### 5.8 Purpose, motive, success, sequence [2 §2.1, §2.9–2.10]
| Slot | Rule |
|---|---|
| `purpose` (several) | intentional agents; what the act is meant to change: `heal` · `enhance` (above the norm) · `relieve` · `reproduce` · `replicate` (copy or bring back a being or kind) · `shape_heredity` · `spare_parts` · `labour` · `food` · `spectacle` · `material` · `weapon` (make or deploy a means of harm) · `control` (power over people) · `protect` · `punish` · `reward` · `reform` · `bond` · `mastery` (create life, end death, surpass the species) · `contain` · `know` · `identify` (who, kin, guilt, status, predicting it) · `inform` · `acquire` · `preserve` · `evade` · `prove`. The immediate use (cloning to harvest organs: `spare_parts`); a hero killing a zombie `protect`; killing for a prize `acquire`, for revenge `punish`, to keep a programme going `preserve`; `argue`: what it urges for |
| `motive` (several) | whose good the agent seeks, from the plot only (never a critic's "greedy"); `not_stated` is often right: `wealth` · `power` · `ambition` · `curiosity` · `pleasure` · `self_preservation` · `reputation` · `liberty` · `love` · `jealousy` · `redress` · `cruelty` · `compassion` · `belief` · `orders` (obeying a superior) · `obligation` (professional duty) · `conscience` · `drive` (instinctive only) |
| `success` | against the purpose, never the outcomes (Hammond's dinosaurs: `achieved`): `achieved` · `partly` · `failed` (done, purpose unmet) · `stopped` (prevented, abandoned, declined) · `unresolved` · `not_stated` · `not_applicable` |
| `order`, `caused_by`, `backstory` | story-world place, unique in the work; the earlier `order`s it responds to or follows from (`[]`); `yes` if before the first scene as told |
| `instigator` | who the dossier says ordered or paid for **this** act without doing it; the person before the organisation; a funder instigates the founding act, not every later act nor an employee's own initiative; a client is a `beneficiary`; else `none` |
| `beneficiary` | every action with an intentional agent: whom it is meant to benefit (the agent may be its own: Rhoda kills for the medal), `none`, `not_stated` |
| `revealed_late`, `unit` | `yes` only when the dossier calls the fact, agent or motive a late reveal or twist; the unit label or `not_applicable` |

## 6. Relations [2 §4]
> **A** is the **\<relation\>** of **B**, known or secret at the start.

| Slot | Values |
|---|---|
| `relation` | `genetic_parent_of` · `genetic_sibling_of` · `genetic_source_of` (original, donor) · `shares_genome_with` (clone, identical twin) · `continues` (A is made, raised or presented to stand for B, who died or was copied) · `rearing_parent_of` · `rearing_sibling_of` · `partner_of` · `rival_of` · `member_of` · `works_under` (answers to B: assistant, employee, captive scientist, a product kept to serve; coded for everyone acting on another's orders in a coded action) |
| `known_at_start` | `known` · `secret_to_one` (say which in `evidence`) · `secret_to_both` · `secret_to_others` (A and B know; others the story cares about do not) · `not_stated` · `not_applicable` (secrecy not at issue). An existing bond or job: `known` unless hidden. One beginning in the story: as of its beginning |
| `revealed_late`, `changes` | as for actions; `changes`: `status` (`begins` · `ends`), `after`, `because_of` |
| rules | Genetic relations always coded, also when an action makes them; `rearing_*` only when they differ from the genetic relation or the rearing is at issue; a `conceal`/`reveal` only when someone acts to hide or disclose the relation |

## 7. Context [2 §5]
Year, type, country, genre, scope, prominence and work sets are joined from the data, not coded.

`regime`, `access` and `realism` take one value; when several fields drive the story, one per field [shared §1].

| Facet | Values and key |
|---|---|
| `based_on_real_events` | `fiction` · `dramatised_real` (*Lorenzo's Oil*) · `real_setting` (fiction in a real historical frame) |
| `time` | `past` · `contemporary` · `near_future` · `far_future` · `other_world`, relative to the production year |
| `regime` | the field's intervention the story turns on (tests included): none by humans → `natural_only`; secret or against law, employer or rules → `clandestine`; open but confined to one lab or project → `exceptional`; else → `normalised` (met through ordinary institutions) |
| `access` | done to people who cannot refuse it (sterilised, registered, harvested, made or bred for it)? → `imposed`, even when its benefits reach all (*Never Let Me Go*); else some get it, by money or selection → `unequal` (*GATTACA*); else all → `universal`; no intervention ordinary people meet → `not_applicable` [new: notes F7] |
| several societies | when the story contrasts societies (*Brave New World*), `regime` and `access` take one value per society, tagged with the participant standing for it |
| `realism` | the field's central act by today's science: `real` · `extrapolated` · `impossible` · `supernatural` |
| `register` (several) | `dramatic` · `comic` · `satirical` · `didactic`, from what the story does |
| `social_axis` (several) | the distinction the story ties to heredity, or to who is treated and how: `race_ethnicity` · `class` · `sex_gender` · `disability_health` · `minority_allegory` (made or mutant beings shown as a group set apart) · `none` |

## 8. Coding notes [2 §6]
| Field | Values |
|---|---|
| `coding_basis` | `complete` · `thin` (no resolution stated, or fewer than 3 actions codable) · `anthology` · `minor` (S11) |
| `amendments` | where the dossier's Synopsis (`plot`) or Genetic content (`genetics_summary`) is wrong, misleading or misses something important for the fields that drive the story (the enrichment's corrections are the usual source): field, problem, dossier sentence, replacement; `[]` if none |
| `proposals`, `doubts` | G2, G8 |
