# Tags sheet (B, trial draft 1, 2026-12-16)

You tag one work from its dossier (the file your prompt lists). Output: `<imdb_id>.tags.json` as in
`tags_format.md`: every tag below `yes` or `no`, one evidence line per `yes`, `doubts` (or `[]`).
Sources: [TR] `tags_review.md` · [PS4] `pipeline_spec.md` §4 · [F-Ev] / [F-Un] `1_foundations.md`
Evidence / Units · [2§5] `2_facts.md` §5 · [Rub] the site rubric's theme rule · [Dr] the draft tag list.

The same list is used for every work, whichever fields drive its story (genetics, assisted reproduction,
medicine, psychiatry, psychology, the care of animals, the study of nature, applied knowledge of nature): a tag is about what the story contains, and
many works will have few tags [shared §1].

The definitions and examples below are guidance, not a closed list: judge each case in its context
and, when it is not obvious, give your reason in `doubts`.

## 1. Decision key (per tag, in the order of the tables)

| # | Question | If no |
|---|---|---|
| K1 | Does the work as the dossier shows it contain what the definition names (the Yes column)? | `no` |
| K2 | Does it pass the centrality test of its group (§2)? | `no` |
| K3 | Is it excluded by the Not column (the usual confusion, which goes to another tag)? | `yes` |
| K4 | Borderline after K1–K3: take the closer value and write one line in `doubts`. | |

Default `no`. Tags are independent: one fact may make several tags `yes` (a cloned dinosaur that
escapes: `cloning`, `engineered_creatures`, `dinosaurs`, `escape`). Never add, rename or skip a tag.

## 2. General rules

| Rule | Text | Src |
|---|---|---|
| G1 Themes central | A theme is `yes` only if it **drives at least one event of the plot or is an explicit subject** of the work; implied, in a line of backstory or mentioned in passing is `no`. | [Rub] [TR] |
| G2 Content central | A content tag is `yes` only if the element is **central**: it acts in the main plot, is where the main action happens, or the plot turns on it; a cameo, a set dressing or a mention is `no`. Exception: `post_apocalyptic` may hold by the setting alone. | [TR] P4 |
| G3 As the work tells it | Tag what the story presents: a creature the work says was made by gene splicing is engineered, however impossible the science; do not correct the work. | [2§5] realism |
| G4 Evidence | One line per `yes`: a plot fact or a line of dialogue the dossier states, from any section, quoted or closely paraphrased. Never a critic's reading, a reception sentence or a label with no source in the story ("sinister", "a cautionary tale"). For works based on real events, only sentences about the work, not about the real people. | [F-Ev] |
| G5 Units | An entry is a film, a series or an episode, coded on its own dossier. A **series is coded as a whole**: a tag is `yes` if it holds, centrally, in the series' continuing story or in any arc or stand-alone episode the dossier describes. A procedural series: tag the standing premise (its detectives) and the episodes described. An **episode** is coded from its own story; the series' premise counts only as far as the episode stages it. | [F-Un] |
| G6 Own judgement | Every tag is set by your own judgement on the dossier. Tags marked **cal** also have a derivation rule; in production it is shown to you as a guideline, and where your value differs from it an adjudicator looks again. Never follow the rule against what the story shows. | [PS4] [R 2026-12-18] |
| G8 Blindness | Read only the dossier; never `works/entries/` or another coder's output. | [F-Ev] |

## 3. Themes (32)

| Tag | cal | Yes | Not (most likely confusion) | Src |
|---|---|---|---|---|
| `nazi` | | Nazi scientists, Nazi eugenics or Nazi experiments act in the story or are its subject (*The Boys from Brazil*: Mengele's clones) | a villain merely compared to Nazis; a passing reference to the era → `no` (racial hygiene outside Nazism → `eugenics`) | [TR] |
| `eugenics` | cal | a plan or discussion at the level of society to control who reproduces, by judging people or groups hereditarily better or worse: breeding programmes, sterilisation, segregation, who may marry or have children, with or without technology (*The Black Stork*, *Brave New World*); what counts is that the plan governs a population's or a people's reproduction, whoever runs it (a state, a cult over its followers, a ruling family over its subjects, aliens over humanity), carried out or only discussed; the plan must mark out a group as worse: excluded, sterilised, culled or ruled over (a breeding plan that does so → both this and `eugenic_enhancement`) | one person's choice of a mate for their children's sake → `heredity`; designing or breeding future people to improve them, with no group marked out as worse → `eugenic_enhancement` only; a couple choosing its own embryo for its own child → `predictive_testing` only | [TR] [PS4] [R 2026-12-18] |
| `eugenic_enhancement` | | a plan to improve future people by designing or breeding what they inherit: designer embryos, germline editing, selective breeding for a superior kind, the making of a new or better human kind (*GATTACA*'s designed children) | people changed in their own lifetime → `human_enhancement`; an embryo chosen only to avoid a disease → `predictive_testing` | [R 2026-12-18] |
| `genetic_engineering` | cal | direct modification of genes or genomes, gene splicing, synthetic organisms (*Splice*) | copying a genome unchanged → `cloning`; mutation by accident or radiation → `mutants`; a germ made with no genetic method told → `engineered_pathogens` only; deliberate mutation plus breeding → `mutants` + `engineered_creatures` (curator, 2026-12-22) | [TR] |
| `cloning` | cal | making a genetic copy of a being, including bringing back a lost kind (*Jurassic Park*, *The 6th Day*) | natural twins → `twins`; engineered new kind → `genetic_engineering` | [TR] |
| `engineered_creatures` | | animals or creatures made or modified genetically, hybrids and chimeras included, human-animal and human-alien hybrids too (*Splice*'s Dren, *Species*, *Deep Blue Sea*'s sharks) | engineered or cloned people who stay human in kind → `human_enhancement` / `cloning`; a natural animal or a mutant from radiation with no making → `mutants` | [TR] |
| `human_enhancement` | cal | people engineered or augmented beyond the normal: super-soldiers, made super-humans | a cure that restores health → `gene_therapy`; inborn mutant powers → `mutants`; designing what future people inherit → `eugenic_enhancement` | [TR] |
| `mutants` | cal | mutants, or a mutation (accidental or undesigned included) as the source of traits or powers (*X-Men*, *Hulk*); radiation only when the work frames it as genetic | deliberate design of the trait → `genetic_engineering` | [TR] [PS4] |
| `nature_nurture` | cal | the work sets heredity against upbringing, environment or the person's will as the question of what makes someone, and heredity wins or loses (*Trading Places*, *Bedtime for Bonzo*, *The Bad Seed*); clones can pose it (clones nothing like their originals) | heredity simply asserted, with nothing set against it → `heredity` only | [TR] |
| `heredity` | | classical inheritance as a plot element: a trait passed from parent to child, family resemblance, the blood tie and paternity (*The Bad Seed*'s inherited evil, *Like Father, Like Son*'s switched sons); a clone's tie to its original when the work uses it to ask what makes a person | a DNA test used only to identify someone → `dna_identification` only | [TR] |
| `hereditary_disease` | cal | an illness or disorder the work presents as inherited, named as a disease or not (a "tainted blood"), drives the plot; may go with `heredity` (*Lorenzo's Oil*, *Still Alice*, *Extraordinary Measures*) | an infection, natural or made → `pandemic` / `engineered_pathogens`; a power, or a behaviour the work presents as inherited but not as an illness → `heredity` | [TR] [PS4] |
| `predictive_testing` | cal | genes read to predict or select: screening, embryo selection, predictive tests (*GATTACA*, *My Sister's Keeper*) | reading DNA to say who someone is → `dna_identification` | [TR] |
| `donor_conception` | cal | sperm, egg or embryo donation: donor-conceived children, their donors, the search between them (*Starbuck*) | cloning, surrogacy with the parents' own embryo → `no` | [TR] |
| `genetic_discrimination` | cal | people treated differently because of their genes or genetic status, by people or institutions (*GATTACA*'s in-valids) | prejudice by race, class or sex with no genetic claim in the story → `no` | [TR] |
| `dna_identification` | cal | identifying a person by DNA: forensics, paternity, relatives, remains | inheritance itself as the subject → `heredity` | [TR] |
| `gene_therapy` | cal | treating a patient by changing genes, or with a virus, enzyme or engineered cells | enhancement beyond health → `human_enhancement` | [PS4] |
| `engineered_pathogens` | cal | a virus or other pathogen engineered or made by people (*I Am Legend*: a virus engineered as a cancer cure) | a natural outbreak → `pandemic` only | [TR] |
| `bioweapon` | | a pathogen, organism or made creature used, or built to be used, as a weapon (*Outbreak*: the army keeps the virus as a weapon; a creature engineered for destruction); the aim of the making decides, however it is released; a person engineered to be a soldier counts (a lab super-soldier) | a pathogen made for another aim that kills by accident, or only called a weapon by a character → `engineered_pathogens` | [TR] |
| `pandemic` | | an epidemic or outbreak spreading through a population, natural or not (*Contagion*, *Outbreak*) | one or a few people infected, no spread → `no` | [TR] |
| `gmo` | | engineered crops, animals or organisms made for food, farming, industry or the environment (seeds engineered to absorb toxins) | creatures made for research, war or show → `engineered_creatures` only | [TR] |
| `evolution` | cal | evolution, natural or accelerated, as a plot element or subject | a single mutation in one being → `mutants` | [TR] |
| `human_experimentation` | cal | research on people without valid consent (captive, deceived, coerced subjects): tested, changed or watched to learn something, a weapon tried on unwitting people included; captives held with no study → `no` (curator, 2026-12-22); in any field: a drug, an operation or a psychological test tried on people who did not agree to it counts, when it is done to learn or to test it; an untested cure tried only to save the patient does not | a scientist experimenting on himself willingly (*The Fly*, *Junior*) → `no` | [TR] [PS4] |
| `animal_experimentation` | cal | cruel or ethically questioned experiments on animals (*The Island of Dr. Moreau*) | animal research the work shows as routine and unquestioned → `no` | [TR] [PS4] |
| `real_science` | | a biography, documentary or dramatisation of real research or real scientists, doctors included when it is about their science (*Life Story*, *Lorenzo's Oil*) | a true story not about the science → `based_on_true_story` only; fiction with real names in a real frame (*The Boys from Brazil*) → `no` | [TR] |
| `help_to_die` | | someone asks for help to die, or is helped to; a mercy killing; the right to end or refuse treatment at the end of life, as an issue | a murder → `no`; a patient who dies of the illness → `no` | [curator 2026-12-26] |
| `medical_error` | | a wrong diagnosis, a mistake or neglect by those who treat harms a patient or moves the plot | a side effect or a death that proper care could not prevent → `no`; harm done knowingly → `medical_fraud` or `forced_treatment` | [curator 2026-12-26] |
| `care_refused` | | someone with power over the care (a doctor, an official, a relative, a captor) refuses, withholds or blocks it for a person who needs it | the patient declines it → `no`; money, insurance, waiting lists or shortage → `health_system` | [curator 2026-12-26] |
| `health_system` | | someone is not treated, or is treated late or badly, because of how health care is organised or paid for: no money or insurance, waiting lists, no hospital or medicine within reach, rules of who is entitled | one person's decision against this patient → `care_refused` (both when that person applies the system's rule) | [curator 2026-12-26] |
| `transplant` | | an organ or tissue transplant, or the search for a donor | a transfusion → `no` | [curator 2026-12-26] |
| `mental_illness` | | a mental illness, or its treatment, drives the plot or is its subject | a villain merely called mad → `no` | [curator 2026-12-26] |
| `forced_treatment` | | treatment or confinement for a condition imposed on someone against their will, for their good or to control them | an experiment on unwilling people → `human_experimentation`; a captivity with no treatment → `no` | [curator 2026-12-26] |
| `medical_fraud` | | those who treat, or pass for it, deceive for gain or advantage: false cures, invented illnesses, false credentials, secret use of a patient's body | an honest mistake → `medical_error` | [curator 2026-12-26] |

## 4. Content (22)

| Tag | cal | Yes | Not (most likely confusion) | Src |
|---|---|---|---|---|
| `aliens` | | extraterrestrials, or alien DNA (*Species*) | a made creature with no alien origin → `engineered_creatures` | [TR] [Dr] |
| `apes` | | chimpanzees, gorillas, other primates (*Bedtime for Bonzo*) | ape-like monsters not presented as primates → `no` | [TR] [Dr] |
| `pets` | | real dogs or cats | a creature adopted as a pet → `no`;  other domestic animals → `farm_animals` | [TR] |
| `farm_animals` | | sheep, pigs, cattle and other livestock | dogs, cats → `pets` | [TR] [Dr] |
| `wild_animals` | | bats, birds, sharks and sea creatures, reptiles, other wild animals (*Deep Blue Sea*) | primates → `apes`; insects → `insects_spiders`; prehistoric → `dinosaurs` | [TR] |
| `insects_spiders` | | insects, spiders, scorpions (*The Fly*) | | [TR] [Dr] |
| `dinosaurs` | | dinosaurs and other prehistoric animals (*Jurassic Park*) | | [TR] [Dr] |
| `plants` | | engineered or monstrous plants, crops | plants only as scenery → `no` | [TR] |
| `zombies` | | people turned into mindless, violent or undead hosts, usually by a pathogen (*Resident Evil*) | hosts the work calls vampires → `vampires_werewolves` | [TR] [Rub] |
| `vampires_werewolves` | | vampires or werewolves, by name or as the work presents them | mindless infected → `zombies` | [TR] |
| `military` | | the armed forces as an actor that drives the plot: an army programme, soldiers or a strike that act on the main story, a body that wants engineered soldiers for war (*Outbreak*) | one character who is a soldier, or troops in the background; an intelligence, police or civilian agency; a military plan only announced → `no` | [TR] |
| `investigators` | | detectives, police, journalists, forensic teams whose inquiry is part of the main plot (*GATTACA*'s murder inquiry) | a scientist investigating a disease → `no` (unless also one of these) | [TR] |
| `evil_corporation` | | a company as antagonist (*Resident Evil*'s Umbrella, *The Island*) | a company that only employs the scientist; a government agency → `no` | [TR] [Dr] |
| `pregnancy_babies` | | pregnancy, birth, babies, fertility clinics (*Junior*, *Godsend*) | children past infancy → `no` | [TR] [Dr] |
| `robots_cyborgs_ai` | | robots, androids, cyborgs, artificial intelligence | beings of flesh made by biology (clones, replicants) → `no` unless the work shows them as machines | [TR] |
| `twins` | | natural twins, triplets or quadruplets (*Twins*) | a clone, even of the same age as its original (*The 6th Day*) → `no` (`cloning`) | [TR] [Dr] |
| `outer_space` | | spaceships, space stations, other planets as where the story happens (*Moon*) | a mention of space → `no` | [TR] [Dr] |
| `post_apocalyptic` | | set after a catastrophe (war, plague, a genetic accident) that is the setting (*I Am Legend*) | a catastrophe that only threatens → `no` | [TR] [Rub] |
| `courtroom` | | trials or hearings as a central element (*My Sister's Keeper*) | a legal threat never heard → `no` | [TR] [Dr] |
| `escape` | | a creation or organism escapes containment, from a lab or anywhere else (*Jurassic Park*, *Species*): a creature or person held by its makers or researchers gets out against their will, alone or freed by others (curator, 2026-12-22) | a creature released on purpose → `no` (still `bioweapon` if a weapon) | [TR] |
| `dystopia` | cal | a society in any period (future, present or alternative past) with an oppressive order, genetic or not, imposed or normal, its access unequal or imposed (*GATTACA*, *Code 46*, *Never Let Me Go*) | one secret programme in an otherwise free society → `no` | [PS4] [2§5] |
| `based_on_true_story` | cal | a real story dramatised (*Lorenzo's Oil*, *Decoding Annie Parker*) | fiction set in a real historical frame → `no` | [PS4] [2§5] |

## 5. Audience and format

None coded here: `anthology` and the six metadata tags are derived.

## 6. Near-miss pairs (the hard boundaries)

| Boundary | This is A | This nearly identical case is B, because |
|---|---|---|
| `heredity` / `dna_identification` | *Like Father, Like Son*: the switch and the blood tie drive the story → `heredity` | a forensic team matches a suspect's DNA → `dna_identification` only: no inheritance is at issue |
| `bioweapon` / `pandemic` | *Outbreak*: the virus spreads and the army holds it as a weapon → both | *Contagion*: a natural virus spreads, no one makes or wields it → `pandemic` only |
| `real_science` / `based_on_true_story` | *Life Story*: the race for DNA's structure → `real_science` (and `based_on_true_story`) | a dramatised real crime solved by DNA → `based_on_true_story` only |
| `engineered_creatures` / `human_enhancement` | *Species*: human and alien DNA spliced into a new being → `engineered_creatures` | a soldier given engineered strength stays a person → `human_enhancement` |
| `medical_error` / `medical_fraud` | a surgeon misreads a test and operates for nothing → `medical_error` | he knew it was needless and wanted the fee → `medical_fraud`: he deceives |
| `care_refused` / `health_system` | a doctor or an official turns a dying child away → `care_refused` | the child is not treated because the parents cannot pay or the list is too long → `health_system` |
| `twins` / `cloning` | natural twins separated at birth → `twins` | *The 6th Day*: the hero meets his same-age clone → `cloning`, not `twins` |
