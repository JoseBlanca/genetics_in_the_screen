import json, pathlib
here = pathlib.Path(__file__).parent
FZ = ["https://farzar.fandom.com/wiki/St._Pudchugger%27s_Day", "https://farzar.fandom.com/wiki/Renzo%27s_Sex_Clone", "https://en.wikipedia.org/wiki/Farzar"]
CL = ["https://en.wikipedia.org/wiki/Clifford_the_Big_Red_Dog_%28film%29"]
DV = ["https://dan-vs.fandom.com/wiki/The_Common_Cold_(episode)", "https://tv.apple.com/us/episode/the-common-cold/umc.cmc.1su7p25mp0u2fmy5u8y0oc9z2?showId=umc.cmc.68g8mcv5knaahjbtt6ub8nkmq", "https://en.wikipedia.org/wiki/Dan_Vs."]
BL = ["https://en.wikipedia.org/wiki/Berlin_%28The_Blacklist%29"]
ev = {
"tt20880778": {
 "practitioners": [
  {"name": "Barry Barris", "role": "creator", "research_purpose": ["not_stated"], "purpose_valence": "not_applicable", "framing": "neutral", "affiliation": ["government"],
   "rationale": "Dome City's top scientist made Renzo's sex clone with his cloning machine and refuses to rush a new one; the episode gives him no aim of his own and he is knocked out and later crushed, a butt of jokes rather than a moral figure. Affiliation: he serves the czar's regime."},
  {"name": "Czar Renzo", "role": "deployer", "research_purpose": ["personal"], "purpose_valence": "negative", "framing": "villain", "affiliation": ["government"],
   "rationale": "Renzo keeps a clone in a dungeon, lies to it and uses it to deceive his wife so he can skip their holiday sex, then knocks out Barry and runs the machine himself; the series' corrupt tyrant, his selfish use of clones is played for crude laughs."}
 ],
 "intervention_outcome": {"value": "negative", "rationale": "The cloning produces a disposable double used to deceive Flammy, misshapen failed clones, and two clones crushed by chandeliers, so Renzo's scheme collapses."},
 "overall_portrayal": {"value": "negative", "rationale": "Cloning appears as a grotesque, casual way to make throwaway copies of a person for a tyrant's deception, a copy replacing a person without his wife knowing; the tone is crude satire, with nothing admirable in the science or its users."},
 "themes": ["cloning"],
 "confidence": "medium",
 "sources": FZ,
 "amendments": []
},
"tt2397461": {
 "practitioners": [
  {"name": "Zac Tieran and Lyfegro", "role": "creator_and_deployer", "research_purpose": ["commercial"], "purpose_valence": "negative", "framing": "villain", "affiliation": ["corporation"],
   "rationale": "Lyfegro's founder pursues genetically engineered giant food, frets over the $400 million spent, lies to the police that he engineered Clifford, captures the dog to sequence his DNA and pitches him to investors; his talk of feeding the world is undercut by vanity and greed, and he ends fined and humiliated."}
 ],
 "intervention_outcome": {"value": "negative", "rationale": "Lyfegro's engineering yields only a two-headed goat, and its pursuit of Clifford's DNA brings a manhunt, the family's eviction, the dog's capture and a threatened experiment, all undone only by the heroes' rescue and Bridwell's magic."},
 "overall_portrayal": {"value": "negative", "rationale": "The only genetic practitioners are a greedy, lying biotech company that treats a beloved dog as a lab specimen; the film sides with love and magic against them and punishes Tieran at the end."},
 "themes": ["gmo", "genetic_engineering", "animal_experimentation"],
 "confidence": "high",
 "sources": CL,
 "amendments": []
},
"tt2616188": {
 "practitioners": [
  {"name": "Department of Controlling Diseases scientist", "role": "deployer", "research_purpose": ["revenge"], "purpose_valence": "negative", "framing": "villain", "affiliation": ["government"],
   "rationale": "After Dan insults him and steals his equipment, the scientist pretends to give him a cold cure and instead has him drink a deadly super-virus, gloating 'Now who's the geek?'; he reveals the antidote only when Chris pleads. A petty comic antagonist."},
  {"name": "Giselle Montgomery", "role": "deployer", "research_purpose": ["malevolent", "power"], "purpose_valence": "negative", "framing": "villain", "affiliation": ["criminal"],
   "rationale": "The bitter ex-supermodel steals the binary super-virus as a biological weapon to become 'a supervillain. With a supervirus'; a spy agency sends Elise to stop her, and she is defeated."}
 ],
 "intervention_outcome": {"value": "negative", "rationale": "The super-virus nearly kills Dan within the hour and is held by a would-be bioterrorist; he survives only because drinking the stolen counterpart cancels it."},
 "overall_portrayal": {"value": "negative", "rationale": "The disease lab's scientist uses a deadly virus for petty revenge and its stock is stolen for biological warfare; though played as farce, lab pathogens are dangerous weapons in careless or villainous hands."},
 "themes": ["bioweapon"],
 "confidence": "medium",
 "sources": DV,
 "amendments": []
},
"tt3276474": {
 "practitioners": [
  {"name": "Dr. Nikolaus Vogel", "role": "creator_and_deployer", "research_purpose": ["malevolent"], "purpose_valence": "negative", "framing": "villain", "affiliation": ["government", "criminal"],
   "rationale": "The CDC researcher works on the Cullen virus, altered so it kills only its host, and with its antidote blackmails five airport-linked workers to get Berlin into the country; the episode stages him as a cold extortionist who says only 'he's coming' until Keen turns his weapon on him."},
  {"name": "Elizabeth Keen", "role": "deployer", "research_purpose": ["benevolent"], "purpose_valence": "positive", "framing": "hero", "affiliation": ["government"],
   "rationale": "To stop the imminent attack, the FBI agent infects Vogel and threatens him in the same way until he names his victims; the episode presents it as the protagonist turning the tables on a villain."}
 ],
 "intervention_outcome": {"value": "negative", "rationale": "The altered virus kills the truck driver, terrorises five blackmailed people and serves Berlin's jailbreak plot, which ends with a prison plane shot down; its use against Vogel only extracts names."},
 "overall_portrayal": {"value": "negative", "rationale": "The engineered virus is presented as an outlawed, apocalyptic pathogen that only illegal work could produce, and its creator as an extortionist; the CDC response is routine, so the impression is of genetic manipulation as a criminal weapon."},
 "themes": ["engineered_pathogens", "bioweapon"],
 "confidence": "medium",
 "sources": BL,
 "amendments": []
},
}
G = []
def d(i, t, dec, add, groups, prom, nn, reason):
    G.append({"imdb_id": i, "title": t, "decision": dec, "added_id": add, "groups": groups, "prominence": prom, "nature_nurture": nn, "reason": reason})
na = "not_applicable"
d("tt20880778", "St. Pudchuggers Day (Farzar S1E4)", "added", "tt20880778", ["genetics"], "plot_theme", na, "Renzo's 'genetic clone' (fandom wiki), grown in Barry's cloning machine with 'DNA powder', and his failed attempt to make a replacement drive one of the episode's three storylines; cloning is not a recurring theme of Farzar, so the episode is added.")
d("tt1989208", "Run, Hank, Run (Royal Pains S3E8)", "doubt", "none", ["genetics"], "plot_theme", na, "A patient's inherited G6PD deficiency and Boris's VCP mutation (a 'variance of unknown significance', his symptoms being thallium poisoning) continue Boris's hereditary-disease subplot of seasons 1-3 of an 8-season series; same open series-or-episode question as Medusa (b039) and Fly Me to Kowloon (b085).")
d("tt2317337", "Vicky Donor", "doubt", "none", ["nature_nurture"], na, "both", "A sperm-donation comedy (reproductive technology alone does not count); heredity appears in jokes about 'Aryan DNA' and donor 'family background', donor children resembling Vicky, and the infertile couple adopting his donor daughter, but it is unclear that biological versus social parenthood is a main topic as in Delivery Man.")
d("tt2116842", "Angel", "rejected", "none", [], na, na, "A Russian coming-of-age drama about a boy and his great-grandfather; the hereditary-alcoholism remarks ('It's all genetics', 'I'll crush your genes') are a passing worry, not a main topic, and there is no genetic science.")
d("tt23842986", "Her and Him (Lessons in Chemistry S1E2)", "doubt", "none", ["genetics"], "mention", na, "Elizabeth and Calvin's research on de novo nucleotide synthesis to study abiogenesis ('DNA, not protein, is the basic foundation of life') is origin-of-life biochemistry; it is unclear whether it counts as genetic science under the scope.")
d("tt2397461", "Clifford the Big Red Dog", "added", "tt2397461", ["genetics"], "plot_theme", na, "The antagonist is Lyfegro, a genetic-engineering company chasing giant GM food, which falsely claims to have engineered Clifford, captures him and starts 'sequencing its DNA' (Wikipedia, dialogue); the dog's size itself is magic.")
d("tt2463208", "The Adam Project", "added", "tt2463208", ["genetics"], "mention", na, "The time jet is 'coded to its user's DNA', so injured future Adam needs his younger self's DNA to start it (dialogue); DNA-keyed technology counts, but it is incidental.")
d("tt2616188", "The Common Cold (Dan Vs. S3E6)", "added", "tt2616188", ["genetics"], "plot_theme", na, "Dan drinks a lab 'super-virus' at the Department of Controlling Diseases, and its binary antidote has been stolen by an ex-supermodel 'bent on biological warfare' (Apple TV synopsis, dialogue); a lab-held, weaponised pathogen drives the episode.")
d("tt27796557", "Big Freakin' Snake", "rejected", "none", [], na, na, "The snakes' gigantism and deformities are blamed on the chemical CT-4 mutating into CT-5 with a gas leak; chemical mutation is never framed in genetic terms (no genes, DNA or hybrids).")
d("tt28710596", "Rescue Mission (Upload S3E5)", "doubt", "none", ["genetics"], "plot_theme", na, "An AI is downloaded into a clone grown from an actor's DNA ('That's how we got his DNA'), part of the season 3-4 arc of downloading minds into grown bodies; unclear whether this makes cloning a recurring theme of Upload.")
d("tt3146258", "Avsnitt 10 (The Bridge S2E10)", "doubt", "none", ["genetics"], "plot_theme", na, "The finale of season 2's eco-terrorism arc: a pharmaceutical head of research has engineered a virus that 'mutates' in the blood and becomes airborne, to be spread at an EU summit; genetics is the arc of only one season of a four-season series, so whether to add anything is a doubt.")
d("tt3276474", "Berlin (No. 8) (The Blacklist S1E21)", "added", "tt3276474", ["genetics"], "plot_theme", na, "A CDC researcher's Cullen virus, 'intentionally mutated to contain itself in the original host', is used with its antidote to blackmail people for Berlin's jailbreak (Wikipedia, dialogue); The Blacklist's genetics episodes are entered individually.")
D = [
 {"imdb_id": "tt1989208", "title": "Run, Hank, Run", "year": 2011, "type": "episode", "series_title": "Royal Pains",
  "question": "Is Boris's hereditary VCP disease (seasons 1-3 and later returns) a recurring theme that makes Royal Pains a series entry, or should this episode with its inherited G6PD case be added on its own?",
  "suggestion": "add as series (tt1319735, genetics plot_theme)",
  "evidence": ["\"You have another hemolytic anemia called G6PD.\" ... \"You were born with it.\" ... \"And since it's inherited, Mary needs to be tested too.\" [dialogue]",
   "\"Boris, there's a phenomenon with the VCP gene that I want to discuss with Marisa. But certain changes can occur known as VOUS mutations.\" [dialogue]",
   "\"Are you suggesting that I may have inherited a mutation but not a disease?\" [dialogue]",
   "\"It is later discovered that Boris has a genetic disease that has affected, at least, the past three generations of his family.\" [https://en.wikipedia.org/wiki/List_of_Royal_Pains_characters]"],
  "summary": "Hank diagnoses a marathon-running new mother with inherited G6PD deficiency and has her baby tested, while Boris's symptoms turn out to be thallium poisoning rather than his family's genetic disease, raising the idea that his VCP variant may be of unknown significance and the 'curse' a poisoning conspiracy. Both are medical mysteries of the week tied to Boris's long hereditary-disease subplot."},
 {"imdb_id": "tt2317337", "title": "Vicky Donor", "year": 2012, "type": "film", "series_title": "not_applicable",
  "question": "Is biological versus social parenthood a main topic of this sperm-donor comedy, as in Delivery Man and Starbuck, or is it a film about the stigma of donation and infertility in which heredity is only joked about?",
  "suggestion": "add as nature_nurture (both)",
  "evidence": ["\"Such DNA belong only to the true Aryans... your a pure Aryan...\" [dialogue]",
   "\"One thing's for sure your children will become singers\" ... \"Genes, after all they will have an effect.\" [dialogue]",
   "\"That boy there in black his hair is like yours... That little foreigner girl's nose is like yours\" [dialogue]",
   "\"After death of the son they came to know that their grand daughter is a donor baby.\" ... \"the name of the child is Diya\" [dialogue]"],
  "summary": "A fertility doctor obsessed with 'good quality sperm' recruits Vicky as a star donor; his marriage breaks when his infertile wife learns of the dozens of donor children, and it is mended when she sees the children who resemble him and they adopt Diya, an orphaned donor child. Heredity is present through donor selection jokes and resemblance, but the film is mainly about the taboo of donation."},
 {"imdb_id": "tt23842986", "title": "Her and Him", "year": 2023, "type": "episode", "series_title": "Lessons in Chemistry",
  "question": "Does Elizabeth and Calvin's 1950s research on nucleotide synthesis and abiogenesis, arguing that DNA rather than protein is the foundation of life, count as genetic science?",
  "suggestion": "reject",
  "evidence": ["\"Dr. Evans and I have been investigating de novo nucleotide synthesis as a way of better understanding early biochemical evolution and abiogenesis.\" [dialogue]",
   "\"Unlike the aminos study group, we are starting with the basic assumption that DNA, not protein, is the basic foundation of life.\" [dialogue]",
   "\"Even if you have managed to synthesize nucleotides, we here at Hastings believe that DNA will eventually prove to be a dead end.\" [dialogue]",
   "\"Are you ready to extract DNA from a strawberry?\" [dialogue]"],
  "summary": "The episode follows Elizabeth Zott and Calvin Evans becoming partners in love and in research; their joint proposal on synthesising nucleotides to understand the origin of life is dismissed by the institute's board because she is a woman lab tech. The science is biochemistry of the origin of life with a DNA-versus-protein debate, not heredity or genetic technology."},
 {"imdb_id": "tt28710596", "title": "Rescue Mission", "year": 2023, "type": "episode", "series_title": "Upload",
  "question": "Are grown clone bodies (Nathan's downloaded body, AI Guy's clone, Ingrid's prepared body) a recurring theme of Upload's seasons 3-4 that makes the series an entry, or a minor device?",
  "suggestion": "reject",
  "evidence": ["\"It's a clone of the actor we based AI Guy on. Never eat on a set. That's how we got his DNA.\" [dialogue]",
   "\"You're downloading the AI into a clone? Won't his head explode?\" [dialogue]",
   "\"Oh, no worries. We've got more clones.\" [dialogue]",
   "\"Someone cloned me. Isn't that crazy?\" [dialogue]"],
  "summary": "Horizen secretly downloads its AI Guy into a clone body grown from the actor's DNA and has Aleesha guide it through New York; the clone is a comic subplot, and the main 'clone' in the episode is a digital copy of Nathan. Downloading into grown bodies runs through seasons 3-4, but the series' subject is the digital afterlife."},
 {"imdb_id": "tt3146258", "title": "Avsnitt 10", "year": 2013, "type": "episode", "series_title": "The Bridge",
  "question": "Should the climax of The Bridge's season 2 arc (a pharmaceutical scientist's engineered virus to be released at an EU summit) be added as an episode, given that the genetics is confined to one season of a four-season series?",
  "suggestion": "add as episode (genetics plot_theme)",
  "evidence": ["\"My colleagues found that the virus permeates the cell membrane, and gets into the red blood cells, where it reacts with the hemoglobin and mutates.\" [dialogue]",
   "\"Ramon and Julian were biological weapons. Before the virus mutates, it's neither dangerous nor contagious.\" [dialogue]",
   "\"Someone with access to a top-notch lab. A head of research at a pharmaceutical company?\" [dialogue]",
   "\"Saga and Martin guess that Gertrud has developed the virus and infected Viktoria with the intent of spreading it at the EU conference.\" [https://en.wikipedia.org/wiki/The_Bridge_%282011_TV_series%29]"],
  "summary": "In season 2's finale the police learn that Medisonus's chief scientist Gertrud developed a virus that turns airborne once the victim bleeds and infected the dying Viktoria to spread it at a climate conference; Pernille is infected and kills herself. The bioweapon is the arc's endgame, after earlier pneumonic-plague and poisoning attacks."},
]
(here / "evaluation.json").write_text(json.dumps(ev, indent=1, ensure_ascii=False))
(here / "decisions.json").write_text(json.dumps(G, indent=1, ensure_ascii=False))
(here / "doubts.json").write_text(json.dumps(D, indent=1, ensure_ascii=False))
(here / "leads.json").write_text("[]\n")
for f in ("evaluation.json", "decisions.json", "doubts.json", "leads.json"): json.loads((here / f).read_text())
print("ok", len(G), len(D))
