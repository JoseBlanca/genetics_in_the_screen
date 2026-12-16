# Tags sheet (A)

You tag one work from its dossier: each tag below in `tag_list.json`'s `hand_coded_in_trial` (45) is `yes` or `no`. Write
`<imdb_id>.tags.json` as `coder_format.md` says (every tag once, one evidence line per `yes`,
`doubts`). Bracketed traces (`[T themes]`) are for the sheet's editors; skip them.
† = calibration only: derived from another pass in production. Code it here exactly like the others.

## 1. General rules

| # | Rule |
|---|---|
| G1 | **Default `no`.** A tag is `yes` only when its definition (§3) holds for the work as the dossier shows it. Dossier silent → `no`. [T principles] |
| G2 | **Central, not mentioned.** Theme: the element drives at least one event of the plot, or the story makes it an explicit subject (characters discuss it, the story is about it). Content: the element is central to the story (a main character, setting, antagonist or plot device), not a passing mention, a single shot or a line in a cast list. [T principles 4] |
| G3 | **Themes are about the genetics** of the work; **content tags are about the story** as a whole, genetic or not (a detective hunting a killer is `investigators` even if the genetics lies elsewhere). [T groups] |
| G4 | **Tags are independent.** One element can make several tags `yes`: a cloned dinosaur that breaks out of its park is `cloning`, `engineered_creatures`, `dinosaurs`, `escape`. Never drop a tag because another covers it. [T principles 1] |
| G5 | **Evidence** is the dossier only: what happens in the story and what the characters say and do, from any section. Never a critic's or reviewer's sentence, the work's reception, or a label with no source in the story. Based on real events: only sentences about the work, not about the real people. Never open `works/entries/` or another coder's output. [F evidence] |
| G6 | **Evidence line:** one line per `yes` tag: the dossier fact, or a short quote, that shows the element and its weight in the plot ("the hybrid escapes and kills the crew"), not just the word. [F evidence; format] |
| G7 | **A series entry is coded as one work.** A tag is `yes` if it holds, by G2, for the series' continuing story or for any genetic arc or stand-alone genetic episode the dossier describes; an episode named only in a list does not count. A procedural or anthology series is tagged from its format and the episodes the dossier describes (a forensic series: `investigators`). Episode entries are coded from their own dossier. [F units] |
| G8 | **Undecided** after the definition and §4: choose the closer reading, and write a doubt naming the tag and why. [format] |

## 2. Decision key (for each tag)

| Q | Question | Yes | No |
|---|---|---|---|
| 1 | Does the dossier show the element of the definition (§3, "yes when")? | Q2 | `no` |
| 2 | Is it central (G2)? | Q3 | `no` |
| 3 | Does the "not" column or a §4 pair exclude it? | `no` | `yes`, with its evidence line |

## 3. The tags

### Genetics themes (23) [T themes]

| Tag | Yes when | Not (the likely confusion) |
|---|---|---|
| `nazi` | Nazi scientists, Nazi eugenics or Nazi experiments (also Nazis or their science surviving after the war: *The Boys from Brazil*) | modern racists or fascist-like regimes with no Nazi link → `eugenics` or `dystopia` |
| `eugenics` † | improving a people, race or population by selecting or controlling who reproduces (breeding programmes, sterilisation, marriage laws, a selected caste), with or without technology: a mate refused so as not to pass on a parent's traits, a birth banned for what the child would inherit | parents choosing for their own child only → `predictive_testing`; one man's super-soldier → `human_enhancement` |
| `genetic_engineering` † | direct modification of genes or genomes, or making synthetic organisms | breeding or selection only (`eugenics`, `heredity`); cloning alone (`cloning`); radiation accident (`mutants`) |
| `cloning` † | making a genetic copy of a being, including bringing back a lost kind or a dead person | natural twins (`twins`); a robot double (`robots_cyborgs_ai`) |
| `engineered_creatures` | animals or creatures made or changed by a genetic act: engineered, cloned, hybrids, chimeras, human-animal mixes (*Jurassic Park*, *Splice*, *The Island of Dr. Moreau*) | engineered people who stay human → `human_enhancement`; a natural animal grown huge by chance with no human act → `mutants` |
| `human_enhancement` † | people engineered or augmented beyond the normal: super-soldiers, designed abilities, enhancing serums | treatment of a disease → `gene_therapy`; powers from a natural mutation → `mutants` |
| `mutants` † | mutants, or a mutation (natural, induced, accidental or undesigned) as the source of traits or powers (*X-Men*) | a designed, intended change → `genetic_engineering`; species change over generations → `evolution` |
| `nature_nurture` † | the story argues or tests whether heredity or environment makes someone who they are (*The Boys from Brazil*, *Twins*, *The Bad Seed*) | heredity shown with no contest against upbringing → `heredity` |
| `heredity` | classical inheritance as a plot element: traits or "blood" passed on, family resemblance, who the father is, inherited curses or talents | a DNA test as the only genetic element → `dna_identification`; a clone's identity with its original → `cloning` |
| `hereditary_disease` † | a disease or condition the work presents as inherited or genetic, named as a disease or not (a "tainted blood"), carrier status or predicted risk affects a character (diagnosis, living with it, fear of passing it on); may go with `heredity` | infection → `pandemic`; a mutation giving powers → `mutants` |
| `predictive_testing` † | genes read to predict or select: screening, embryo selection, predictive tests, genetic profiles deciding a life (*GATTACA*) | a test that only identifies a person → `dna_identification` |
| `donor_conception` † | sperm, egg or embryo donation: donor-conceived children, their donors, the search between them (*Starbuck*) | ordinary pregnancy or IVF with the couple's own cells → `pregnancy_babies` |
| `genetic_discrimination` † | people treated differently because of their genes, or made or mutant beings treated as a group set apart (*GATTACA*, *X-Men*) | prejudice with no genetic basis; a lone monster hunted for what it does |
| `dna_identification` † | identifying a person by DNA: forensics, paternity or relative tests, remains (*CSI*) | fingerprints or blood type only; a test that predicts health → `predictive_testing` |
| `gene_therapy` † | genes of a patient changed or replaced to treat a disease | a drug, vaccine or diet against a genetic disease (*Lorenzo's Oil*) → `hereditary_disease`; enhancement of the healthy → `human_enhancement` |
| `engineered_pathogens` † | viruses, bacteria or other pathogens engineered or made by people | a natural outbreak (*Contagion*, *Outbreak*) → `pandemic` only |
| `bioweapon` | a pathogen, organism or made creature used, or built or kept to be used, as a weapon (*Outbreak*'s army holding the virus; a creature engineered for destruction) | an accident with no weapon aim → `escape`; an engineered soldier who is a person → `human_enhancement` |
| `pandemic` | an epidemic or outbreak spreads among people or animals, natural or not | one patient's infection; a contained single lab case |
| `gmo` | engineered crops, animals or organisms made for food, farming, industry or the environment (seeds engineered to absorb toxins) | monstrous plants with no such aim → `plants`; creatures made for show or war → `engineered_creatures` |
| `evolution` † | evolution as a plot element, including accelerated or directed evolution, devolution, the next step of humanity | one individual's mutation → `mutants` |
| `human_experimentation` † | research on people without valid consent (forced, deceived, the unable to consent, made beings used as subjects), shown as a wrong | a consented trial; treatment of a patient |
| `animal_experimentation` † | experiments on animals that are cruel or that the story questions | animals bred or used without the story questioning it |
| `real_science` | a biography, documentary or dramatisation of real research or real scientists (*Lorenzo's Oil*, *Decoding Annie Parker*) | fiction in a historical frame, a real person in an invented plot (*The Boys from Brazil*'s Mengele); a true story not about science → `based_on_true_story` only |

### Content (22) [T content; D]

| Tag | Yes when | Not |
|---|---|---|
| `aliens` | extraterrestrials, or alien DNA in a being (*Species*) | humans in space → `outer_space` |
| `apes` | chimpanzees, gorillas, other primates | humans' ape ancestry as a topic → `evolution` |
| `pets` | real dogs and cats | a creature adopted as a pet (it is not a dog);  other domestic animals → `farm_animals` |
| `farm_animals` | sheep, pigs, cattle, poultry and other livestock | pets |
| `wild_animals` | wild animals: bats, birds, sharks and sea creatures, reptiles, other wild mammals (*Deep Blue Sea*) | apes, insects, dinosaurs (own tags) |
| `insects_spiders` | insects, spiders, scorpions (*The Fly*) | |
| `dinosaurs` | dinosaurs and other prehistoric animals (*Jurassic Park*) | modern reptiles → `wild_animals` |
| `plants` | engineered or monstrous plants, crops, fungi as a plot element | food crops only as setting |
| `zombies` | the reanimated dead, or the infected turned into mindless predators (*Resident Evil*, *28 Days Later*) | a merely violent infected patient |
| `vampires_werewolves` | vampires, werewolves, other shape-shifting predators of folklore | engineered hybrids with no folklore figure → `engineered_creatures` |
| `military` | the military (army, generals, soldiers, defence projects) as an actor that drives the plot | a soldier as a private character; a police force → `investigators` |
| `investigators` | detectives, police, journalists or forensic teams whose inquiry drives the plot | a scientist investigating nature |
| `evil_corporation` | a company is an antagonist | a government agency or the army (`military`); a lone scientist |
| `pregnancy_babies` | pregnancy, birth, babies, fertility clinics as a plot element | grown children; a baby only as backstory |
| `robots_cyborgs_ai` | robots, androids, cyborgs, artificial intelligences as characters or plot devices | biological made beings (clones, replicants made of flesh) → `cloning` / `engineered_creatures` |
| `twins` | natural twins, triplets or quadruplets as a plot element | a clone and its original, even of the same age → `cloning` |
| `outer_space` | spaceships, space stations, other planets as setting | aliens visiting Earth only → `aliens` |
| `post_apocalyptic` | the world after a collapse of civilisation (plague, war, disaster) | a society that still works under tyranny → `dystopia` |
| `courtroom` | trials or hearings as a central element | a verdict mentioned in one line |
| `escape` | a creation or organism escapes containment (a lab, park, facility, ship or prison, anywhere) and that drives the plot | a pathogen released on purpose → `bioweapon` |
| `dystopia` † | an oppressive society, in any period (future, present or alternative past), where an order is imposed or normalised and access is unequal or imposed (*GATTACA*, *Brave New World*, *Never Let Me Go*) | a ruined world → `post_apocalyptic`; one secret lab |
| `based_on_true_story` † | the work dramatises a real story (real events, real people) | fiction in a real historical frame; documentary-style fiction |

### Audience and format (none coded here) [T audience]

`anthology`, `silent`, `short`, `tv_film`, `miniseries`, `animated`, `anime`: not coded here.

## 4. Near-miss pairs (hard boundaries)

| This | Nearly the same, but | because |
|---|---|---|
| A forensic DNA match names the killer: `dna_identification` | A paternity test reveals the hero's real father, who shapes the plot: `dna_identification` + `heredity` | the kinship itself drives events [T themes] |
| A natural virus sweeps a city (*Contagion*): `pandemic` | A lab-made virus is kept by the army as a weapon: `engineered_pathogens` + `bioweapon` (+ `pandemic` if it spreads) | made by people; held for war [T themes] |
| Parents select their own embryo (*GATTACA*'s parents): `predictive_testing` | A state ranks and breeds its people: `eugenics` (+ `predictive_testing` if by tests) | selection for a population [P §4] |
| A real scientist's research dramatised (*Lorenzo's Oil*): `real_science` + `based_on_true_story` | Mengele in an invented cloning plot (*The Boys from Brazil*): neither; `nazi` | the story and its science are invented [2 §5] |
| A human-animal hybrid grown in a lab (*Splice*'s Dren): `engineered_creatures` + `genetic_engineering` | Soldiers given animal genes who stay people: `human_enhancement` + `genetic_engineering` | creatures, not people who stay people [T themes] |
