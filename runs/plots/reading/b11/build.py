import json
MOVES = ["being_made","being_altered","self_experiment","germ_made","breeding_plan","for_loved_one",
"warning_ignored","creation_loose","germ_loose","creation_harms","turns_on_maker","creation_used",
"creation_rejected","truth_out","origin_learnt","blood_tie_tested","character_on_trial","inherited_illness",
"cure_sought","project_destroyed","maker_falls","creation_dies","creation_free"]

def story(iid, title, story, marks, missing, order):
    moves = {}
    for m in MOVES:
        if m in marks:
            mk, why = marks[m]
        else:
            mk, why = "no", NO.get(iid, {}).get(m, "Nothing in the texts shows this in the story.")
        moves[m] = {"mark": mk, "why": why}
    return {"imdb_id": iid, "title": title, "story": story, "moves": moves, "missing_plot": missing, "order": [m for m in order if moves[m]["mark"] == "yes"]}

NO = {}
S = []

# Molly
w = "works/sources/tt0143746/wikipedia_en.txt"; es = "works/sources/tt0143746/wikipedia_es.txt"; d = "cache/opus/texts/tt0143746.txt.gz"
S.append(story("tt0143746","Molly","not_applicable",{
 "being_altered": ("yes", f'The neurologist implants engineered cells in Molly\'s brain: "Using a probe, we transplant a set of genetically re-engineered cells" ({d}).'),
 "for_loved_one": ("unsure", f'Buck, who orders the operation, does it for his sister\'s better life rather than to save her life: "But it would give you a chance to have a better life." ({d}).'),
 "warning_ignored": ("yes", f'Buck objects to the risk and then consents: "While Buck initially balks at the suggestion, he finally consents to the surgery." ({w}).'),
 "creation_used": ("yes", f'After the graft Molly is put through further tests, which Buck likens to lab experiments: "Molly, are you ready for more tests?" and "drilling into people\'s heads like they\'re lab rats" ({d}).'),
 "creation_rejected": ("unsure", f'After her regression Buck first sends her away, though not for being altered: "Primero Buck rechaza a Molly y la envía a otra instituto psiquiátrico." ({es}).'),
 "cure_sought": ("yes", f'The surgery aims to treat her autism genetically, and when her body rejects the cells the doctors seek a remedy: "The problem is to identify a suppressant" ({d}).'),
 "creation_free": ("yes", f'Buck ends by accepting her as she is: "Near the end of the film, Buck accepts Molly\'s autism and vows to remain in her life" ({w}).'),
}, "", ["warning_ignored","being_altered","cure_sought","creation_used","creation_rejected","creation_free"]))
NO["tt0143746"] = {}

# Nemesis
w = "works/sources/tt0253754/wikipedia_en.txt"; d = "works/sources/tt0253754/dialogue/opus_en.txt"; f = "works/sources/tt0253754/fandom_1.txt"
S.append(story("tt0253754","Star Trek: Nemesis","not_applicable",{
 "being_made": ("yes", f'The Romulans cloned Picard: "Shinzon is a clone of Picard, secretly created by the Romulans to plant a high-ranking spy" ({w}).'),
 "creation_loose": ("unsure", f'Shinzon gets out of the mines where he was a slave, but the texts tell a rise to power rather than an escape or release: "I didn\'t see the sun or the stars again for nearly ten years." ({d}).'),
 "creation_harms": ("yes", f'Shinzon kills the Senate and attacks the Enterprise: "We supported you, Shinzon, when you assassinated the senate." ({d}).'),
 "turns_on_maker": ("yes", f'The clone kills the Senate of the Romulan state that made him: "the same radiation used to wipe out the Romulan Senate" ({w}).'),
 "creation_used": ("yes", f'The abandoned clone was made a slave in the mines: "I was condemned to an existence of unceasing labor and starvation under the brutal heel of the Romulan guards." ({d}).'),
 "creation_rejected": ("yes", f'The new government cast him out to die: "They sent me there to die." ({d}).'),
 "truth_out": ("yes", f'The secret cloning project and later Shinzon\'s hidden plan come out: "On arrival, they learn Shinzon is a clone of Picard, secretly created by the Romulans" ({w}).'),
 "origin_learnt": ("yes", f'Shinzon tells that as a child he learnt he carries a genetic family syndrome: "he diagnosed me with Shalaft" ({d}).'),
 "blood_tie_tested": ("yes", f'Crusher\'s blood analysis shows Shinzon is Picard\'s clone: "Right down to your regressive strain of Shalaft" ... "They probably used a hair follicle or a skin cell." ({d}).'),
 "character_on_trial": ("yes", f'Shinzon claims shared blood makes them the same man, Picard denies it: "The same noble Picard blood runs through our veins." ({d}).'),
 "inherited_illness": ("yes", f'Shalaft\'s Syndrome is a family genetic illness passed to the clone: "Apparently, all the male members of a family have it." ({d}).'),
 "cure_sought": ("unsure", f'Shinzon seizes Picard for a blood transfusion to stop his engineered decay; a transfusion is not clearly a genetic means: "the only thing that will save him is a complete blood transfusion from Picard" ({f}).'),
 "project_destroyed": ("yes", f'The cloning plan was abandoned in the backstory: "They decided to abandon the plan." ({d}).'),
 "maker_falls": ("unsure", f'The Romulan Senate is wiped out, but the makers were an earlier government and are never shown falling: "As happens frequently here on Romulus, a new government came to power." ({d}).'),
 "creation_dies": ("yes", f'Picard kills Shinzon: "kills him by impaling him on a metal strut" ({w}).'),
}, "", ["inherited_illness","being_made","project_destroyed","creation_rejected","creation_used","origin_learnt","creation_loose","creation_harms","turns_on_maker","truth_out","blood_tie_tested","character_on_trial","cure_sought","creation_dies"]))

# Accidental Spy
w = "works/sources/tt0271946/wikipedia_en.txt"; d = "works/sources/tt0271946/dialogue/opus_en.txt"
S.append(story("tt0271946","The Accidental Spy","not_applicable",{
 "germ_made": ("yes", f'A biochemist engineered a worse anthrax: "an American biochemist came up... with an even more dangerous version of Anthrax" ({d}).'),
 "germ_loose": ("yes", f'It was tested on a region and killed many: "Anthrax II, a biological weapon deadlier than anthrax and has already killed many people in Anatolia" ({w}).'),
 "truth_out": ("yes", f'Yuen finds out the whole adventure was staged: "he learns from Liu that his entire adventure was actually a CIA mission" ({w}).'),
 "origin_learnt": ("unsure", f'The orphan Yuen learns only that Park is not his father, not whose child he is: "He\'s not my father" ({d}).'),
 "blood_tie_tested": ("unsure", f'A deduction from his orphanage records claims he may be Park\'s son, as a ruse: "The orphanage took you in on August 16" ... "Close to what my client wants" ({d}).'),
 "cure_sought": ("yes", f'Scientists are sent to fight the outbreak: "many people have seemingly died of pneumonia while a team of scientists try to find a cure" ({w}).'),
 "maker_falls": ("yes", f'A scientist who worked on the weapon is killed: "One we know worked on Anthrax II" ... "The locals killed him for revenge and to seize the toxin" ({d}).'),
}, "", ["germ_made","germ_loose","cure_sought","maker_falls","blood_tie_tested","origin_learnt","truth_out"]))

# Earth vs the Spider
w = "works/sources/tt0282178/wikipedia_en.txt"; d = "cache/opus/texts/tt0282178.txt.gz"
S.append(story("tt0282178","Earth vs. the Spider","not_applicable",{
 "self_experiment": ("yes", f'Quentin injects himself with the lab\'s spider serum: "he injects himself with an experimental serum derived from spiders" ({w}).'),
 "creation_harms": ("yes", f'The spider-man kills people: "Quentin is overwhelmed by hunger and ventures out, murdering two young men" ({w}).'),
 "truth_out": ("yes", f'The detective uncovers the lab\'s classified spider work and that Quentin took it: "He discovers that scientists were working on a way to transfer properties from spiders into humans." ({w}).'),
 "maker_falls": ("yes", f'Quentin, who altered himself, is shot dead: "forcing Frank to open fire on him" ({w}).'),
 "creation_dies": ("yes", f'Quentin dies at the end: "Stephanie thanks Quentin for saving her before he dies." ({w}).'),
}, "", ["self_experiment","creation_harms","truth_out","maker_falls","creation_dies"]))

# No Ordinary Baby
w = "works/sources/tt0289658/wikipedia_en.txt"; nl = "works/sources/tt0289658/wikipedia_nl.txt"; d = "works/sources/tt0289658/dialogue/opus_en.txt"
S.append(story("tt0289658","No Ordinary Baby","not_applicable",{
 "being_made": ("yes", f'Dr. Gordon clones the dead daughter: "the identity of the couple having the world\'s first cloned baby has been a well-guarded secret" ({d}).'),
 "breeding_plan": ("yes", f'In the backstory the couple came to have their embryo screened to avoid an inherited disease: "they could screen even the tiniest embryo for genetic defects, including cystic fibrosis" ({d}).'),
 "for_loved_one": ("yes", f'The clone is made to replace the dead child: "Bring her back again." ({d}).'),
 "warning_ignored": ("yes", f'University colleagues object, and the pregnancy goes on: "you have completely ignored the review process of your colleagues" ({d}).'),
 "creation_rejected": ("unsure", f'Opponents protest and send death threats, aimed at the family carrying the clone rather than the baby: "er doodsbedreigingen via de telefoon en e-mail binnenkomen" ({nl}).'),
 "truth_out": ("yes", f'A nurse leaks the secret cloning, which Gordon had denied: "We are not cloning human beings." ({d}).'),
 "character_on_trial": ("yes", f'The story argues whether the clone will be the same person as Katie: "a clone is much more than a copy of its original." ... "It\'s its own unique being with a personality and character." ({d}).'),
 "inherited_illness": ("yes", f'Virginia\'s family carries a genetic disease: "There was a problem in my family\'s genetic history" ({d}).'),
 "project_destroyed": ("yes", f'The university stops the work and Gordon later quits the centre: "there will be no further stem-cell or cloning research" ({d}).'),
 "maker_falls": ("unsure", f'Gordon is arrested and suspended but her prosecution is set aside and she only quits the centre: "The justice department has temporarily put aside our prosecution" ({d}).'),
 "creation_dies": ("yes", f'The cloned baby dies: "At 2:15 this morning, Amy hytner died of respiratory failure." ({d}).'),
}, "", ["inherited_illness","breeding_plan","for_loved_one","being_made","truth_out","warning_ignored","creation_rejected","character_on_trial","project_destroyed","maker_falls","creation_dies"]))

# Brilliant
d = "cache/opus/texts/tt0396514.txt.gz"
S.append(story("tt0396514","Brilliant","not_applicable",{
 "being_altered": ("unsure", f'A lab animal gets the treatment, but the text calls it injections of the substance, not of the gene: "He gets direct injections of hyper-dopamine." ({d}).'),
 "self_experiment": ("yes", f'Elizabeth has the gene therapy injected into her own brain: "It was your idea to apply the technique to a human being." ({d}).'),
 "warning_ignored": ("yes", f'The friend objects to the injection and then does it: "But don\'t you think that\'s a little bit radical, Elizabeth?" ({d}).'),
 "creation_used": ("yes", f'After the treatment Joel hypnotises her again to extract the full sequence: "Let\'s see if your new treatment can help you remember the complete genone sequence, okay?" ({d}).'),
 "truth_out": ("yes", f'The theft and finally the real thief are revealed: "It was me, not Ricki." ({d}).'),
 "origin_learnt": ("unsure", f'She knows her memory comes from overproducing a gene product, but it is not shown as something she learns in the story: "you produce hyper- dopamine in larger quantities" ({d}).'),
 "cure_sought": ("yes", f'She takes the gene therapy to recover her stolen week of memory: "That\'s how I can find out what happened." ({d}).'),
 "maker_falls": ("unsure", f'The person who gave her the injection is apparently killed, though Elizabeth herself asked for it: "We have to get rid of the body." ({d}).'),
 "creation_free": ("unsure", f'She is accepted back and given the residency, but is still under Joel\'s hypnosis: "The residency in neurosurgery is yours" ({d}).'),
}, "The main plot step, the theft of a gene sequence from a person's memory by drugs and hypnosis (industrial espionage over a gene patent), is not covered by any move.", ["being_altered","warning_ignored","self_experiment","cure_sought","truth_out","creation_used","maker_falls","creation_free"]))

json.dump(S, open("/Users/jose/analyses/film_and_genetics/runs/plots/reading/b11/marks.json","w"), indent=1, ensure_ascii=False)
