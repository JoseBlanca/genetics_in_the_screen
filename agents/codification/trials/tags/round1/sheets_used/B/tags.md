# Tags sheet (B, trial draft 1, 2026-12-16)

You tag one work from its dossier (`data/dossiers/<id>.md`). Output: `<imdb_id>.tags.json` as in
`coder_format.md`: every tag below `yes` or `no`, one evidence line per `yes`, `doubts` (or `[]`).
Sources: [TR] `tags_review.md` · [PS4] `pipeline_spec.md` §4 · [F-Ev] / [F-Un] `1_foundations.md`
Evidence / Units · [2§5] `2_facts.md` §5 · [Rub] the site rubric's theme rule · [Dr] the draft tag list.

## 1. Decision key (per tag, in the order of the tables)

| # | Question | If no |
|---|---|---|
| K1 | Does the work as the dossier shows it contain what the definition names (the Yes column)? | `no` |
| K2 | Does it pass the centrality test of its group (§2)? | `no` |
| K3 | Is it excluded by the Not column (the usual confusion, which goes to another tag)? | `yes` |
| K4 | Borderline after K1–K3: take the closer value and write one line in `doubts`. | |

Default `no`. Tags are independent: one fact may make several tags `yes` (a cloned dinosaur that
escapes: `cloning`, `engineered_creatures`, `dinosaurs`, `lab_escape`). Never add, rename or skip a tag.

## 2. General rules

| Rule | Text | Src |
|---|---|---|
| G1 Themes central | A theme is `yes` only if it **drives at least one event of the plot or is an explicit subject** of the work; implied, in a line of backstory or mentioned in passing is `no`. | [Rub] [TR] |
| G2 Content central | A content tag is `yes` only if the element is **central**: it acts in the main plot, is where the main action happens, or the plot turns on it; a cameo, a set dressing or a mention is `no`. Exception: `post_apocalyptic` may hold by the setting alone. | [TR] P4 |
| G3 Audience and format | `b_movie`, `children_family`, `teen` describe the work as made (budget, channel, intended audience), not its story. | [TR] |
| G4 As the work tells it | Tag what the story presents: a creature the work says was made by gene splicing is engineered, however impossible the science; do not correct the work. | [2§5] realism |
| G5 Evidence | One line per `yes`: a plot fact or a line of dialogue the dossier states, from any section, quoted or closely paraphrased. Never a critic's reading, a reception sentence or a label with no source in the story ("sinister", "a cautionary tale"). For works based on real events, only sentences about the work, not about the real people. For G3 tags: a production fact the dossier states (budget, studio, distributor, TV channel, direct-to-video, rating, target audience). | [F-Ev] |
| G6 Units | An entry is a film, a series or an episode, coded on its own dossier. A **series is coded as a whole**: a tag is `yes` if it holds, centrally, in the series' continuing story or in any arc or stand-alone episode the dossier describes. A procedural series: tag the standing premise (its detectives) and the episodes described. An **episode** is coded from its own story; the series' premise counts only as far as the episode stages it. | [F-Un] |
| G7 Calibration only | Tags marked **cal** will be derived from other passes in production; here they are coded by hand exactly like the others, to check the derivation. | [PS4] |
| G8 Blindness | Read only the dossier; never `data/titles/` or another coder's output. | [F-Ev] |

## 3. Genetics themes (23)

| Tag | cal | Yes | Not (most likely confusion) | Src |
|---|---|---|---|---|
| `nazi` | | Nazi scientists, Nazi eugenics or Nazi experiments act in the story or are its subject (*The Boys from Brazil*: Mengele's clones) | a villain merely compared to Nazis; a passing reference to the era → `no` (racial hygiene outside Nazism → `eugenics`) | [TR] |
| `eugenics` | cal | improving humans, a population or a race, by selection or control of reproduction: breeding programmes, sterilisation, who may marry or have children (*The Black Stork*, *Brave New World*) | a couple choosing its own embryo for its own child → `predictive_testing` only | [TR] [PS4] |
| `genetic_engineering` | cal | direct modification of genes or genomes, gene splicing, synthetic organisms (*Splice*) | copying a genome unchanged → `cloning`; mutation by accident or radiation → `mutants` | [TR] |
| `cloning` | cal | making a genetic copy of a being, including bringing back a lost kind (*Jurassic Park*, *The 6th Day*) | natural twins → `twins`; engineered new kind → `genetic_engineering` | [TR] |
| `engineered_creatures` | | animals or creatures made or modified genetically, hybrids and chimeras included, human-animal and human-alien hybrids too (*Splice*'s Dren, *Species*, *Deep Blue Sea*'s sharks) | engineered or cloned people who stay human in kind → `human_enhancement` / `cloning`; a natural animal or a mutant from radiation with no making → `mutants` | [TR] |
| `human_enhancement` | cal | people engineered or augmented beyond the normal: super-soldiers, made super-humans | a cure that restores health → `gene_therapy`; inborn mutant powers → `mutants` | [TR] |
| `mutants` | cal | mutants, or a mutation as the source of traits or powers (*X-Men*, *Hulk*); radiation only when the work frames it as genetic | deliberate design of the trait → `genetic_engineering` | [TR] [PS4] |
| `nature_nurture` | cal | the work sets heredity against upbringing or environment as the question of what makes someone (*Trading Places*, *Bedtime for Bonzo*, *The Bad Seed*) | inheritance with no counter-weight of environment → `heredity` only | [TR] |
| `heredity` | | classical inheritance as a plot element: a trait passed from parent to child, family resemblance, the blood tie and paternity (*The Bad Seed*'s inherited evil, *Like Father, Like Son*'s switched sons) | a DNA test used only to identify someone → `dna_identification` only | [TR] |
| `genetic_disease` | cal | an inherited or genetic disease drives the plot (*Lorenzo's Oil*, *Still Alice*, *Extraordinary Measures*) | an infectious disease → `pandemic` | [TR] [PS4] |
| `predictive_testing` | cal | genes read to predict or select: screening, embryo selection, predictive tests (*GATTACA*, *My Sister's Keeper*) | reading DNA to say who someone is → `dna_identification` | [TR] |
| `donor_conception` | cal | sperm, egg or embryo donation: donor-conceived children, their donors, the search between them (*Starbuck*) | cloning, surrogacy with the parents' own embryo → `no` | [TR] |
| `genetic_discrimination` | cal | people treated differently because of their genes or genetic status, by people or institutions (*GATTACA*'s in-valids) | prejudice by race, class or sex with no genetic claim in the story → `no` | [TR] |
| `dna_identification` | cal | identifying a person by DNA: forensics, paternity, relatives, remains | inheritance itself as the subject → `heredity` | [TR] |
| `gene_therapy` | cal | treating a patient by changing genes, or with a virus, enzyme or engineered cells | enhancement beyond health → `human_enhancement` | [PS4] |
| `engineered_pathogens` | cal | a virus or other pathogen engineered or made by people (*I Am Legend*: a virus engineered as a cancer cure) | a natural outbreak → `pandemic` only | [TR] |
| `bioweapon` | | a pathogen or organism used, or built to be used, as a weapon (*Outbreak*: the army keeps the virus as a weapon) | a pathogen made for another aim that kills by accident → `engineered_pathogens` | [TR] |
| `pandemic` | | an epidemic or outbreak spreading through a population, natural or not (*Contagion*, *Outbreak*) | one or a few people infected, no spread → `no` | [TR] |
| `gmo` | | engineered crops or animals made for food, farming or industry (organisms as products) | creatures made for research, war or show → `engineered_creatures` only | [TR] |
| `evolution` | cal | evolution, natural or accelerated, as a plot element or subject | a single mutation in one being → `mutants` | [TR] |
| `human_experimentation` | cal | research on people without valid consent (captive, deceived, coerced subjects) | a scientist experimenting on himself willingly (*The Fly*, *Junior*) → `no` | [TR] [PS4] |
| `animal_experimentation` | cal | cruel or ethically questioned experiments on animals (*The Island of Dr. Moreau*) | animal research the work shows as routine and unquestioned → `no` | [TR] [PS4] |
| `real_science` | | a biography, documentary or dramatisation of real research or real scientists (*Life Story*, *Lorenzo's Oil*) | a true story not about the science → `based_on_true_story` only; fiction with real names in a real frame (*The Boys from Brazil*) → `no` | [TR] |

## 4. Content (22)

| Tag | cal | Yes | Not (most likely confusion) | Src |
|---|---|---|---|---|
| `aliens` | | extraterrestrials, or alien DNA (*Species*) | a made creature with no alien origin → `engineered_creatures` | [TR] [Dr] |
| `apes` | | chimpanzees, gorillas, other primates (*Bedtime for Bonzo*) | ape-like monsters not presented as primates → `no` | [TR] [Dr] |
| `pets` | | dogs or cats | other domestic animals → `farm_animals` | [TR] |
| `farm_animals` | | sheep, pigs, cattle and other livestock | dogs, cats → `pets` | [TR] [Dr] |
| `wild_animals` | | bats, birds, sharks and sea creatures, reptiles, other wild animals (*Deep Blue Sea*) | primates → `apes`; insects → `insects_spiders`; prehistoric → `dinosaurs` | [TR] |
| `insects_spiders` | | insects, spiders, scorpions (*The Fly*) | | [TR] [Dr] |
| `dinosaurs` | | dinosaurs and other prehistoric animals (*Jurassic Park*) | | [TR] [Dr] |
| `plants` | | engineered or monstrous plants, crops | plants only as scenery → `no` | [TR] |
| `zombies` | | people turned into mindless, violent or undead hosts, usually by a pathogen (*Resident Evil*) | hosts the work calls vampires → `vampires_werewolves` | [TR] [Rub] |
| `vampires_werewolves` | | vampires or werewolves, by name or as the work presents them | mindless infected → `zombies` | [TR] |
| `military` | | the military as an actor that drives the plot: an army programme, soldiers who act on the main story (*Outbreak*) | one character who is a soldier, or troops in the background → `no` | [TR] |
| `investigators` | | detectives, police, journalists, forensic teams whose inquiry is part of the main plot (*GATTACA*'s murder inquiry) | a scientist investigating a disease → `no` (unless also one of these) | [TR] |
| `evil_corporation` | | a company as antagonist (*Resident Evil*'s Umbrella, *The Island*) | a company that only employs the scientist; a government agency → `no` | [TR] [Dr] |
| `pregnancy_babies` | | pregnancy, birth, babies, fertility clinics (*Junior*, *Godsend*) | children past infancy → `no` | [TR] [Dr] |
| `robots_ai` | | robots, androids, artificial intelligence | beings of flesh made by biology (clones, replicants) → `no` unless the work shows them as machines | [TR] |
| `twins` | | twins, or a same-age genetic double met as a twin (*Twins*; *The 6th Day*'s clone) | a clone born later as a child of its original (*Godsend*) → `no` | [TR] [Dr] |
| `outer_space` | | spaceships, space stations, other planets as where the story happens (*Moon*) | a mention of space → `no` | [TR] [Dr] |
| `post_apocalyptic` | | set after a catastrophe (war, plague, a genetic accident) that is the setting (*I Am Legend*) | a catastrophe that only threatens → `no` | [TR] [Rub] |
| `courtroom` | | trials or hearings as a central element (*My Sister's Keeper*) | a legal threat never heard → `no` | [TR] [Dr] |
| `lab_escape` | | a creation or organism escapes containment (*Jurassic Park*, *Species*) | a creature released on purpose → `no` (still `bioweapon` if a weapon) | [TR] |
| `dystopian_future` | cal | a future society with an oppressive order, genetic or not, imposed or normal, its access unequal or imposed (*GATTACA*, *Code 46*, *Divergent*) | a present-day secret programme → `no` | [PS4] [2§5] |
| `based_on_true_story` | cal | a real story dramatised (*Lorenzo's Oil*, *Decoding Annie Parker*) | fiction set in a real historical frame → `no` | [PS4] [2§5] |

## 5. Audience and format (coded here: 3; `anthology` and the six metadata tags are not coded)

| Tag | cal | Yes | Not (most likely confusion) | Src |
|---|---|---|---|---|
| `children_family` | cal | made for children or family audiences (*Pokémon: The First Movie*) | a story with child characters made for adults → `no` | [TR] [2§5] |
| `teen` | cal | aimed at teenagers (*Divergent*) | teenage characters in an adult work → `no` | [TR] [2§5] |
| `b_movie` | | a low-budget genre film: creature feature, made-for-TV or direct-to-video monster film | a studio-budget creature film (*Jurassic Park*, *Deep Blue Sea*) → `no` | [TR] |

## 6. Near-miss pairs (the hard boundaries)

| Boundary | This is A | This nearly identical case is B, because |
|---|---|---|
| `heredity` / `dna_identification` | *Like Father, Like Son*: the switch and the blood tie drive the story → `heredity` | a forensic team matches a suspect's DNA → `dna_identification` only: no inheritance is at issue |
| `bioweapon` / `pandemic` | *Outbreak*: the virus spreads and the army holds it as a weapon → both | *Contagion*: a natural virus spreads, no one makes or wields it → `pandemic` only |
| `real_science` / `based_on_true_story` | *Life Story*: the race for DNA's structure → `real_science` (and `based_on_true_story`) | a dramatised real crime solved by DNA → `based_on_true_story` only |
| `engineered_creatures` / `human_enhancement` | *Species*: human and alien DNA spliced into a new being → `engineered_creatures` | a soldier given engineered strength stays a person → `human_enhancement` |
| `twins` | *The 6th Day*: the hero meets his same-age clone → `twins` | *Godsend*: a dead child cloned as a new baby → `pregnancy_babies`, not `twins` |
