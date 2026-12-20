import gzip, json, re
from pathlib import Path
R = Path("/Users/jose/analyses/film_and_genetics")
D = R / "runs/plots/hand_check/round2"
MOVES = re.findall(r"^\d+\. (\w+):", (D / "definitions.md").read_text(), re.M)
assert len(MOVES) == 23
# value: (mark, reason[, quote, file])
W = "works/sources/"
GC = W + "tt2122656/enrich_1.txt"
CAT = "cache/opus/texts/tt0065761.txt.gz"
ZW, Z1, Z2 = (W + "tt0067669/" + f for f in ("wikipedia_en.txt", "enrich_1.txt", "enrich_2.txt"))
TD, T1, TW = W + "tt0092070/dialogue/opus_en.txt", W + "tt0092070/web_1.txt", W + "tt0092070/wikipedia_en.txt"
CE, CW = W + "tt0220107/enrich_1.txt", W + "tt0220107/wikipedia_en.txt"
G = W + "tt2122656/"
NB = "No being is made or altered in this story."
M = {}
M["tt0065761"] = ({
 "being_made": ("no", NB), "being_altered": ("no", NB),
 "self_experiment": ("no", "Casoni is only tested and swaps his record; he does not change his biology."),
 "germ_made": ("no", "There is no germ."),
 "breeding_plan": ("unsure", "The Institute sells premarital genetic examinations to the rich, a service in the background of the plot; nobody is shown deciding a birth, and the idea of isolating XYY children is not about breeding.", "who want to keep their offspring of high quality", CAT),
 "for_loved_one": ("no", NB),
 "warning_ignored": ("no", "Nobody is found objecting to the genetic work itself; the threats are against the murder inquiry."),
 "creation_loose": ("no", NB), "germ_loose": ("no", "There is no germ."), "creation_harms": ("no", "The killer was born XYY; he is not a creation, and this move does not extend to those born different."),
 "turns_on_maker": ("no", NB), "creation_used": ("no", "Casoni, born XYY, is tested along with everyone else but not held or exploited."),
 "creation_rejected": ("no", "Casoni only fears ruin if his XYY is known; he is hunted for the murders."),
 "truth_out": ("yes", "Casoni hides his positive test and the murders, and is found out at the end.", "I broke into the lab and replaced my report sheet with a negative one.", CAT),
 "origin_learnt": ("yes", "Casoni learned from the Institute's test what he carries, which is the motive of the crimes (told as backstory).", "Calabresi was the only one who knew I had the X-Y-Y triad.", CAT),
 "blood_tie_tested": ("no", "The reporter finds an adoption decree showing Anna is not Terzi's daughter by blood; it is a document, not a test or deduction of a hidden kinship."),
 "character_on_trial": ("yes", "The film rests on whether the XYY pattern makes criminals, and the murderer turns out to carry it.", "So what you're saying is, this X-Y-Y pattern indicates a tendency toward violence.", CAT),
 "inherited_illness": ("no", "XYY is treated as a criminal tendency, not as an inherited disease, and hereditary diseases are only mentioned as the target of a drug."),
 "cure_sought": ("unsure", "The Institute is developing a drug for hereditary diseases, but it is a side project, no patient is treated and the means are not stated.", "we're well on our way to developing a new wonder drug", CAT),
 "project_destroyed": ("no", "Nothing says that the Institute or its research ends."),
 "maker_falls": ("no", "Casoni dies, but he made no creation or germ."), "creation_dies": ("no", NB), "creation_free": ("no", NB)},
 "A scientist kills repeatedly to conceal his own genetic test result, and investigators track him down: the murder to hide a genetic secret is only partly covered by truth_out.")
M["tt2122656"] = ({
 "being_made": ("yes", "Inori was made as a body for Mana before this part, and the part tells it; Gai is also resurrected in it.", "She's later revealed to be created by Da'ath to become the vessel of Mana", G+"enrich_2.txt"),
 "being_altered": ("yes", "Keido experimented on children, Gai among them, to make a mate for Mana (told in the diary).", "experimenting on children with the Apocalypse Virus", GC),
 "self_experiment": ("yes", "Shu injects himself with the last Void Genome.", "injects the Void Genome into his body", GC),
 "germ_made": ("yes", "The virus came with a meteorite, but Keido's experiments used an engineered form of it (fan wiki on this backstory).", "artificially-enhanced samples of the Apocalypse Virus", G+"enrich_10.txt"),
 "breeding_plan": ("yes", "Da'ath chooses a mate for Mana to found a new race and forbids the abortion of Shu for that reason.", "since Mana chose Shu as her mate to start a new race after the Apocalypse", GC),
 "for_loved_one": ("yes", "Haruka helps to resurrect Gai to protect her stepson Shu from the king's power.", "celle-ci craignait en effet que son pouvoir du roi ne finisse par détruire Shū", G+"wikipedia_fr.txt"),
 "warning_ignored": ("yes", "Haruka warns Shu against the Void Genome and he injects it.", "Haruka urges him to not use the vial", GC),
 "creation_loose": ("yes", "Inori gets away with Shu from Gai's forces, and the boy Gai had run away from Keido's experiments.", "Inori escapes with Shu", GC),
 "germ_loose": ("yes", "Mana spreads the virus worldwide, and it kills during the quarantine.", "spreading the Apocalypse Virus throughout the entire world", GC),
 "creation_harms": ("yes", "Inori, with Mana surfacing in her, wounds Arisa and kills students; the resurrected Gai cuts off Shu's arm.", "cumulating with her killing two other students and stabbing Arisa through the hand", G+"enrich_2.txt"),
 "turns_on_maker": ("yes", "Inori fights and destroys the Anti-Bodies' machines sent by Da'ath's side, which made her; she attacks the maker's people, not the maker in person.", "Despite destroying the Endlaves, Inori is captured by Gai.", GC),
 "creation_used": ("yes", "Inori is captured, her memories are erased and her body is used for Mana's rebirth.", "Gai prepares to get rid of Inori's memories before Mana can take over her body", GC),
 "creation_rejected": ("yes", "Inori is hunted by the Anti-Bodies for what she is, the vessel, and not for the harm she did.", "but is now trying to capture Inori", GC),
 "truth_out": ("yes", "Keido's murder of Kurosu, the origin of the virus and the cult behind GHQ come out.", "after confessing that he was the one who killed Kurosu", GC),
 "origin_learnt": ("yes", "Inori finds out that she was made as a vessel, and Shu reads in the diary why his birth was imposed.", "Inori, after finding out she was meant as a vessel for Mana, starts to wonder if her feelings and heart were real.", G+"enrich_9.txt"),
 "blood_tie_tested": ("no", "Keido is revealed as Haruka's brother, but by plain statement, without a test or deduction."),
 "character_on_trial": ("unsure", "Whether Inori, made as a vessel, is a monster or doll or a person is argued and tested by her conduct, but the question is her making, not genes or blood by name.", "Shu tells Yu that Inori is a human being", GC),
 "inherited_illness": ("no", "The virus is an infection; it is not passed down as a hereditary disease."),
 "cure_sought": ("yes", "Kurosu creates the Void Genome as a cure, and Shu draws the virus out of his friends.", "Kurosu managed to find a cure for the virus by creating the Void Genome", GC),
 "project_destroyed": ("yes", "The plan is defeated, the virus disappears and the headquarters collapses.", "manage to escape GHQ Headquarters before it collapses", GC),
 "maker_falls": ("yes", "Keido, cornered, kills himself.", "who commits suicide by injecting the virus into himself while admitting defeat", GC),
 "creation_dies": ("yes", "Inori dies to save Shu, and Gai dies too.", "Inori sacrifices herself to save Shu's life", GC),
 "creation_free": ("unsure", "Shu accepts Inori as human and one source says she gets her freedom back, but she dies and remains only as a soul.", "rendra sa liberté à Inori", G+"wikipedia_fr.txt")},
 "The boy's tyranny over his schoolmates through a ranking of their measured powers is the main step of the first half of this part and is not covered by any move.")
M["tt0067669"] = ({
 "being_made": ("yes", "The secret hospital grows bodies from the senator's DNA.", "These somas are bodies artificially grown from his own DNA.", ZW),
 "being_altered": ("no", "Wheeler gets transplanted organs to save his life; his genes or nature are not changed."),
 "self_experiment": ("no", "The transplant was done to Wheeler while he was near death, not at his request."),
 "germ_made": ("no", "There is no germ."),
 "breeding_plan": ("no", "Copies are grown for organs, not to improve or control heredity."),
 "for_loved_one": ("no", "The Committee saves Wheeler for political use, not out of love."),
 "warning_ignored": ("yes", "Wheeler objects to the process and threatens to expose it, and the Committee goes on to its next client.", "Wheeler refuses to cooperate and threatens to turn the whole operation in.", ZW),
 "creation_loose": ("yes", "Walsh takes a soma out of the facility, believing it is the senator.", "Thinking it to be the senator, he breaks it out", ZW),
 "germ_loose": ("no", "There is no germ."), "creation_harms": ("no", "The somas are mindless and attack nobody; the crash is due to Walsh's driving."),
 "turns_on_maker": ("no", "The somas attack nobody."),
 "creation_used": ("yes", "The somas are harvested for organs.", "utilizing organs harvested from \"somas\"", ZW),
 "creation_rejected": ("unsure", "The somas, who harmed nobody, are killed after use, but this is the harvesting itself rather than hunting or casting out.", "are then killed afterwards", Z1),
 "truth_out": ("yes", "The hospital denies the senator was admitted, and Walsh and Wheeler uncover the secret operation.", "Wheeler learns that his life was saved by a top secret cloning process", Z2),
 "origin_learnt": ("no", "Wheeler learns how he was saved and that copies of him exist, not that he himself is a copy; one source calls the ending unclear on who survives."),
 "blood_tie_tested": ("no", "No kinship is in question."), "character_on_trial": ("no", "Nobody's character is traced to genes."),
 "inherited_illness": ("no", "Wheeler's injuries come from a car accident."),
 "cure_sought": ("yes", "Wheeler's fatal injuries are healed with organs from copies grown from his DNA.", "harvested for organ transplants without fear of tissue rejection", Z1),
 "project_destroyed": ("no", "The operation goes on to a new client."), "maker_falls": ("no", "Fielding and Redding are still at work at the end."),
 "creation_dies": ("yes", "The somas are killed after the harvest.", "are then killed afterwards", Z1),
 "creation_free": ("no", "The fate of the soma that Walsh takes out is not told.")},
 "The senator is blackmailed with the treatment that saved him (political obedience as the fee), which no move covers.")
M["tt0092070"] = ({
 "being_made": ("yes", "The Doctor made the boy Mati.", "the sinister doctor (Jürgen Prochnow) who cloned him", TW),
 "being_altered": ("unsure", "The Doctor tried to transplant memories into Mati, but this seems to be part of making him in the matrix rather than altering an existing person.", "That's what he tried to do to Mati:\ntransplant memories.", TD),
 "self_experiment": ("no", "Nobody alters themselves."), "germ_made": ("no", "There is no germ."),
 "breeding_plan": ("unsure", "Sir decides how many Matis to make and which traits they must lack, but it is an order for manufactured people more than a plan of heredity.", "We'll need ten or 20 Matis to begin.", TD),
 "for_loved_one": ("no", "Mati is made for Sir's project, not for love."),
 "warning_ignored": ("no", "No warning or objection to the making of people is found; Sir's doubts are about the Doctor's competence."),
 "creation_loose": ("no", "Mati refuses to leave Terminus with the Doctor, but no escape or release is told."),
 "germ_loose": ("no", "There is no germ."), "creation_harms": ("no", "Mati attacks nobody."),
 "turns_on_maker": ("unsure", "Mati works against the Doctor and threatens to expose Sir, but no attack or harm is told.", "Or I'll tell you who Sir is and you'll all be dead.", TD),
 "creation_used": ("yes", "Mati is tested as a guinea pig for the Little Brother project.", "You're nothing but a guinea pig.", TD),
 "creation_rejected": ("unsure", "The Doctor discards Mati as outdated and leaves him behind as doomed, though Mati himself refuses to go.", "You're part of my research that's already out of date.", TD),
 "truth_out": ("yes", "The race hides a secret laboratory and a second truck, and Mati and the inspectors find out.", "And that there's a secret laboratory here.", TD),
 "origin_learnt": ("yes", "The Doctor tells Mati what he is.", "Use the brain I gave you.\nYou want to know the truth?", TD),
 "blood_tie_tested": ("unsure", "One review says Stump works out that Princess is Mati's sister; the dialogue never says it and how he finds out is not told.", "Stump discovers that Princess is Mati’s sister", T1),
 "character_on_trial": ("no", "Sir wants copies without the 'human side', but nobody's conduct is tested as coming from genes."),
 "inherited_illness": ("no", "No inherited disease appears."), "cure_sought": ("no", "Nobody seeks a cure by genetic means."),
 "project_destroyed": ("no", "The Doctor evacuates the laboratory, but no source says that the project ends."),
 "maker_falls": ("no", "No source gives the fate of the Doctor or Sir."), "creation_dies": ("no", "Mati's death is not told."),
 "creation_free": ("unsure", "The last lines suggest that Mati is joined by Stump and Princess and has won, but no source gives the outcome.", "I think we won anyway.", TD)},
 "The truck race itself, a cover for the secret project, is only touched by truth_out.")
M["tt0220107"] = ({
 "being_made": ("no", NB),
 "being_altered": ("unsure", "The state has the parents sterilised, which changes their bodies by surgery but not their genes; Alice's operation is stopped.", "her parents have already been sterilized", CE),
 "self_experiment": ("no", "The parents accept sterilisation under pressure, to keep their welfare; it is not an experiment or treatment they seek."),
 "germ_made": ("no", "There is no germ."),
 "breeding_plan": ("yes", "The state decides that the Masons may not have children, to end their line.", "their family's corrupt bloodline must end", CW),
 "for_loved_one": ("no", NB),
 "warning_ignored": ("yes", "Dr. Brooks and Jim object in court to the eugenic order and it goes ahead.", "testifies on Alice's behalf, but it doesn't change the court's decision", CW),
 "creation_loose": ("no", "There is no creation; Alice's flight from the officials is not the escape of one."),
 "germ_loose": ("no", "There is no germ."), "creation_harms": ("no", NB), "turns_on_maker": ("no", NB),
 "creation_used": ("no", "Alice is neither made nor born genetically different."),
 "creation_rejected": ("no", "Alice is seized because of her supposed blood, but she is a healthy ordinary woman, not a creation or a mutant."),
 "truth_out": ("yes", "The Masons have kept silent that Alice is not theirs, and the drunken mother reveals it.", "she becomes so drunk that she reveals that Alice was a foundling the Masons took in", CW),
 "origin_learnt": ("unsure", "Alice's origin is revealed while she is under anaesthetic; no source says that she herself is told.", "Mason's mother confesses that Mason is not her biological child", CE),
 "blood_tie_tested": ("unsure", "The absence of a blood tie decides the plot, but it comes from a confession and not from a test or a deduction.", "so she actually is not of their blood", CW),
 "character_on_trial": ("yes", "The film sets good Alice against the family whose defects the state takes to be in the blood.", "The film follows the nature vs. nurture story of Alice Mason", CW),
 "inherited_illness": ("yes", "The family's illnesses and disabilities are held to be passed down.", "a family with a history of alcoholism, mental illnesses, and physical disabilities, traits that they considered biologically determined", CE),
 "cure_sought": ("no", "Nobody tries to heal anything by genetic means."),
 "project_destroyed": ("no", "Only Alice's operation is stopped; the sterilisation programme goes on."),
 "maker_falls": ("no", NB), "creation_dies": ("no", NB), "creation_free": ("no", "Alice ends free and married, but she is not a creation.")},
 "")
norm = lambda s: " ".join(s.split())
def text(f):
    p = R / f
    return norm(gzip.open(p, "rt", errors="replace").read() if f.endswith(".gz") else p.read_text(errors="replace"))
out, bad = [], 0
for s in json.loads((D / "stories.json").read_text()):
    if s["reader"] != "r1":
        continue
    marks, missing = M[s["imdb_id"]]
    assert set(marks) == set(MOVES), set(marks) ^ set(MOVES)
    moves = {}
    for m in MOVES:
        v = marks[m]
        why = v[1]
        assert (len(v) == 4) == (v[0] != "no"), (s["title"], m)
        if len(v) == 4:
            if norm(v[2]) not in text(v[3]):
                bad += 1
                print("QUOTE NOT FOUND", s["title"], m, v[2])
            why = f'{why.rstrip(".")}: "{norm(v[2])}" ({v[3]}).'
        moves[m] = {"mark": v[0], "why": why}
    out.append({k: s[k] for k in ("imdb_id", "title", "story")} | {"moves": moves, "missing_plot": missing})
(D / "s1/marks.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
chk = json.loads((D / "s1/marks.json").read_text())
assert len(chk) == 5 and all(list(o["moves"]) == MOVES for o in chk)
print("bad quotes", bad)
for o in chk:
    print(o["title"], *[(k, [m for m in MOVES if o["moves"][m]["mark"] == k]) for k in ("yes", "unsure")], sep="\n  ")
