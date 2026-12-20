import json
MOVES = ["being_made","being_altered","self_experiment","germ_made","breeding_plan","for_loved_one","warning_ignored","creation_loose","germ_loose","creation_harms","turns_on_maker","creation_used","creation_rejected","truth_out","origin_learnt","blood_tie_tested","character_on_trial","inherited_illness","cure_sought","project_destroyed","maker_falls","creation_dies","creation_free"]
D = "works/dossiers/"
def Y(why): return {"mark":"yes","why":why}
def U(why): return {"mark":"unsure","why":why}
def N(why): return {"mark":"no","why":why}

stories = []

# Omega Man
m = {
 "being_made": N("No being is made; the plague-changed Family are victims of a germ."),
 "being_altered": U(f"The Family were changed by a germ used deliberately in war, but the mutation is a side effect, not an aim: \"turns the survivors into nocturnal, albino mutants\" ({D}tt0067525.md)."),
 "self_experiment": Y(f"Neville injects himself with the experimental vaccine: \"injects himself with an experimental vaccine, rendering him immune\" ({D}tt0067525.md)."),
 "germ_made": Y(f"The plague is a germ-war weapon, invented by doctors: \"trying to find treatments for diseases that hadn't existed, till other doctors invented them\" ({D}tt0067525.enrichment.md)."),
 "breeding_plan": N("No one plans who is born."),
 "for_loved_one": N("Nothing is made or altered to save or replace a loved one."),
 "warning_ignored": N("Matthias condemns science only after the catastrophe; no warning precedes the germ work."),
 "creation_loose": N("No creation escapes or is freed."),
 "germ_loose": Y(f"The bio-war plague kills most people: \"the use of biological warfare that destroys most of the human race\" ({D}tt0067525.md)."),
 "creation_harms": U(f"If the plague-changed Family count as altered beings, they attack and kill: \"Matthias accuses Richie of spying and has him tortured and executed\" ({D}tt0067525.md)."),
 "turns_on_maker": N("The makers of the germ (the warring states) are not attacked by the Family."),
 "creation_used": U(f"Neville experimented on a captured Family member, if they count as creations: \"tried everything on the shelves\" ({D}tt0067525.enrichment.md)."),
 "creation_rejected": U(f"Neville hunts the Family as a class, if they count as creations: \"He spends his days patrolling a desolate Los Angeles to kill members of \\\"the Family,\\\"\" ({D}tt0067525.md)."),
 "truth_out": N("No deliberately hidden fact is revealed (Lisa's turning is not a concealment)."),
 "origin_learnt": N("No character learns they were made or what they carry genetically."),
 "blood_tie_tested": N("No kinship test or deduction."),
 "character_on_trial": N("The story does not ask whether conduct comes from genes or blood."),
 "inherited_illness": N("The plague is infectious, not inherited."),
 "cure_sought": Y(f"Neville uses his blood serum against the germ: \"The serum cures Richie\" ({D}tt0067525.md)."),
 "project_destroyed": Y(f"The Family burn Neville's laboratory: \"the Family sets his home and equipment on fire\" ({D}tt0067525.md)."),
 "maker_falls": N("The germ's makers are never shown; Neville is not its maker."),
 "creation_dies": U(f"Family members die (e.g. Zachary is shot), if they count as creations: \"returns to shoot Zachary\" ({D}tt0067525.md)."),
 "creation_free": N("Nothing made ends free or accepted."),
}
stories.append({"imdb_id":"tt0067525","title":"The Omega Man","story":"not_applicable","moves":m,
 "missing_plot":"",
 "order":["germ_made","germ_loose","self_experiment","cure_sought","project_destroyed"]})

# Night They Took Miss Beautiful
m = {k: N("Not in the story: a hijacking with a captured virus that is never released.") for k in MOVES}
m["being_made"] = N("No being is made.")
m["germ_made"] = Y(f"The virus was developed as a weapon: \"It was developed in an unfriendly nation.\" ({D}tt0076458.md).")
m["germ_loose"] = N("The cylinder is never opened; the virus infects no one.")
m["truth_out"] = Y(f"Faulkner reveals the secret cargo to O'Toole: \"what I'm about to tell you is so secret, I could go to jail for even thinking it\" ({D}tt0076458.enrichment.md).")
m["project_destroyed"] = Y(f"The sample is destroyed with the plane: \"the plane carrying the last hijacker and the cylinder crashes and explodes\" ({D}tt0076458.md).")
m["cure_sought"] = N("Research on anti-toxins is only the cargo's destination; no germ is loose and no cure is attempted in the story.")
m["warning_ignored"] = N("O'Toole objects to killing the hostages, not to the germ work.")
m["maker_falls"] = N("The makers (an unfriendly nation) are not shown.")
stories.append({"imdb_id":"tt0076458","title":"The Night They Took Miss Beautiful","story":"not_applicable","moves":m,
 "missing_plot":"The main plot step, a state agent willing to kill hostages to destroy a captured germ sample (containment against human lives), is not covered by any move.",
 "order":["germ_made","truth_out","project_destroyed"]})

# Rabid
m = {
 "being_made": N("Rose is altered, not made."),
 "being_altered": Y(f"Keloid treats Rose with experimental grafts and she mutates: \"Rose's procedure has caused her to mutate\" ({D}tt0076590.md)."),
 "self_experiment": N("Rose's final test is done on another man, not on herself; no one treats themselves."),
 "germ_made": N("The disease arises from Rose's mutation; no one makes it on purpose."),
 "breeding_plan": N("No one plans who is born."),
 "for_loved_one": N("Keloid treats a crash victim, not a loved one."),
 "warning_ignored": Y(f"Roxy objects before the operation and Keloid goes ahead: \"Neutral field grafts have never been used internally.\" ({D}tt0076590.enrichment.md)."),
 "creation_loose": Y(f"Rose leaves the clinic and spreads the disease: \"Rose escapes and hitchhikes to Montreal\" ({D}tt0076590.md)."),
 "germ_loose": Y(f"A rabies-like disease spreads through Montreal: \"Mindy watches a news broadcast about a rabies-like epidemic spreading in the city\" ({D}tt0076590.md)."),
 "creation_harms": Y(f"Rose feeds on and infects people: \"Rose returns to Mindy's apartment and feeds on her\" ({D}tt0076590.md)."),
 "turns_on_maker": Y(f"Keloid himself is infected by Rose: \"Dr. Keloid becomes infected by Rose's stinger\" ({D}tt0076590.md)."),
 "creation_used": N("Rose is monitored as a patient but not held, tested on or exploited."),
 "creation_rejected": N("Rose is not hunted or cast out; the shoot-to-kill policy targets the infected after attacks."),
 "truth_out": Y(f"Rose's hidden feeding is discovered: \"Hart finds Rose in the act and pleads with her to seek treatment\" ({D}tt0076590.md)."),
 "origin_learnt": U(f"Rose tests whether she carries the disease, but this is not genetic heredity: \"planning to test whether he becomes infected\" ({D}tt0076590.md)."),
 "blood_tie_tested": N("No kinship test or deduction."),
 "character_on_trial": N("The story does not ask whether conduct comes from genes or blood."),
 "inherited_illness": N("The disease is infectious, not inherited."),
 "cure_sought": Y(f"Keloid's morphogenetic grafts are meant to heal Rose's injuries, and rabies treatments are tried against the disease: \"rabies treatments failing\" ({D}tt0076590.md)."),
 "project_destroyed": N("The clinic's work is not shown being ended or destroyed."),
 "maker_falls": Y(f"Keloid is infected and turns rabid, restrained by police: \"this man as Dr. Daniel Keloid\" ({D}tt0076590.enrichment.md)."),
 "creation_dies": Y(f"Rose dies: \"Rose's body is found in an alley by NBC-suited soldiers\" ({D}tt0076590.md)."),
 "creation_free": N("Rose dies and is thrown in a garbage truck."),
}
stories.append({"imdb_id":"tt0076590","title":"Rabid","story":"not_applicable","moves":m,"missing_plot":"",
 "order":["warning_ignored","being_altered","cure_sought","creation_harms","germ_loose","creation_loose","turns_on_maker","maker_falls","truth_out","creation_dies"]})

# The Visitor
m = {
 "being_made": Y(f"The group's intervention makes Barbara pregnant with the planned child: \"Barbara does get pregnant after the intervention\" ({D}tt0080100.enrichment.md)."),
 "being_altered": N("No existing being's genes are changed in the story; Zatine's mutation has no agent."),
 "self_experiment": N("No one treats themselves."),
 "germ_made": N("No germ."),
 "breeding_plan": Y(f"The group plans Barbara's children to carry Zatine's genes: \"Barbara must give birth to a brother for Katie.\" ({D}tt0080100.md)."),
 "for_loved_one": N("No loved one is saved or replaced."),
 "warning_ignored": N("Only Barbara (a victim) resists before the pregnancy; Colsowicz speaks after the fact."),
 "creation_loose": N("No creation escapes or is freed."),
 "germ_loose": N("No germ."),
 "creation_harms": U(f"Katie (born of Zatine's line, not made in the story) kills the group's enemies, but born-different beings count only for moves 12, 13, 23: \"Katy, who causes fatal accidents\" ({D}tt0080100.md)."),
 "turns_on_maker": N("The unborn child harms no one; Katie is not the group's creation."),
 "creation_used": U(f"The group uses Katie's powers for their aims, though the texts do not show her held or tested: \"her 8-year-old daughter Katy already has psychokinetic powers\" ({D}tt0080100.md)."),
 "creation_rejected": Y(f"Zatine's progeny are pursued as a class because of their heredity: \"Yaveth's descendants pursued the progeny of Zatine lest their contamination spread through the cosmos\" ({D}tt0080100.md)."),
 "truth_out": Y(f"The group reveals its hidden aim to Raymond: \"now, we feel compelled to reveal to you our real motive\" ({D}tt0080100.enrichment.md)."),
 "origin_learnt": U(f"Barbara is told she is pregnant through the group's act, but the texts do not show her learning she carries Zatine's genes: \"You are pregnant, Barbara.\" ({D}tt0080100.md)."),
 "blood_tie_tested": N("No kinship test or deduction."),
 "character_on_trial": Y(f"The story makes Katie's malice an inheritance from Zatine that can be removed: \"transmitting his wicked spirit and evil powers through new generations\" ({D}tt0080100.md)."),
 "inherited_illness": N("Evil powers are inherited, but not a disease."),
 "cure_sought": N("Katie's evil is removed by the visitor's powers, not by genetic means."),
 "project_destroyed": Y(f"The pregnancy is aborted and the group wiped out: \"the Satanists are found dead\" ({D}tt0080100.md)."),
 "maker_falls": Y(f"Raymond, who was to father the child, is killed: \"Colsowicz's doves kill Raymond\" ({D}tt0080100.md)."),
 "creation_dies": Y(f"The bred child is aborted: \"has her ex-husband Dr. Sam Collins abort the baby\" ({D}tt0080100.md)."),
 "creation_free": Y(f"Katie, of Zatine's line, is taken away and accepted by the visitors: \"Colsowicz takes Katy, now bald and cleansed of her malice\" ({D}tt0080100.md)."),
}
stories.append({"imdb_id":"tt0080100","title":"The Visitor","story":"not_applicable","moves":m,"missing_plot":"",
 "order":["creation_rejected","character_on_trial","breeding_plan","truth_out","being_made","creation_dies","maker_falls","project_destroyed","creation_free"]})

# Virus
m = {k: N("Not in the story.") for k in MOVES}
m.update({
 "germ_made": Y(f"MM-88 was made by genetic manipulation: \"an American geneticist developed this MM-88\" ({D}tt0080768.enrichment.md)."),
 "warning_ignored": Y(f"Virus creation was banned, yet the weapon work went on: \"IN 1981 ALL GENETIC ENGINEERING EXPERIMENTS TO CREATE NEW VIRUSES WERE BANNED INTERNATIONALLY. HOWEVER, THE NEXT YEAR...\" ({D}tt0080768.enrichment.md)."),
 "germ_loose": Y(f"The plane crash releases the virus and a pandemic follows: \"the containment capsule breaks, and MM88 is released\" ({D}tt0080768.md)."),
 "truth_out": Y(f"The President is told of the hidden programme and the theft: \"One strain, MM-88 was stolen and never recovered, and the president was never told about it.\" ({D}tt0080768.enrichment.md)."),
 "cure_sought": Y(f"Meyer and later Latour work on a vaccine: \"I believe, mind you, that I have developed a vaccine\" ({D}tt0080768.enrichment.md)."),
 "self_experiment": Y(f"Latour's own vaccine is injected into him and others: \"We've all had injections of my vaccine against the virus.\" ({D}tt0080768.enrichment.md)."),
 "maker_falls": Y(f"The makers (the US military programme) die in the pandemic: \"Avant de mourir à son tour, le général Garland\" (works/sources/tt0080768/wikipedia_fr.txt)."),
 "project_destroyed": U(f"The programme is not shown ended, though the US is wiped out; Meyer is interned to keep it secret: \"he is interned\" ({D}tt0080768.md)."),
 "being_made": N("No being is made; only a virus."),
 "creation_loose": N("No creation; the virus has its own move."),
})
stories.append({"imdb_id":"tt0080768","title":"Virus","story":"not_applicable","moves":m,
 "missing_plot":"The main plot step after the pandemic, stopping an automated nuclear war triggered by a predicted earthquake, is not covered by any move.",
 "order":["warning_ignored","germ_made","germ_loose","cure_sought","truth_out","maker_falls","self_experiment"]})

# Anna
m = {
 "being_made": Y(f"Clones of Zimmerman are made: \"They took the genetic information from cells in Anna Zimmerman's body and implanted them\" ({D}tt0085169.enrichment.md)."),
 "being_altered": N("No existing being is altered."),
 "self_experiment": N("No one treats themselves."),
 "germ_made": N("No germ."),
 "breeding_plan": U(f"The project chose the clones' wombs and families, but to reproduce one person, not a line: \"implanted them into unfertilized eggs in the wombs of certain... chosen women\" ({D}tt0085169.enrichment.md)."),
 "for_loved_one": N("The cloning is to recover Zimmerman's work, not a loved one."),
 "warning_ignored": Y(f"Anna's father opposed it and her mother forged his signature: \"was so opposed to the idea, even in theory\" ({D}tt0085169.enrichment.md)."),
 "creation_loose": U(f"Anna gets out of her locked room and Parkhurst had been hidden from the project, but neither is clearly an escape: \"She manages to block the lock on her door\" ({D}tt0085169.md)."),
 "germ_loose": N("No germ."),
 "creation_harms": N("No clone attacks anyone."),
 "turns_on_maker": U(f"The clone Parkhurst turns the tables on Jelliff with blackmail, not an attack: \"Parkhurst turns the tables on him\" ({D}tt0085169.md)."),
 "creation_used": Y(f"Anna is held and evaluated at the facility: \"she is locked in\" ({D}tt0085169.md)."),
 "creation_rejected": Y(f"The project hunted the first clone and killed her parents: \"you murdered my parents when they refused to tell you where I was hidden\" ({D}tt0085169.enrichment.md)."),
 "truth_out": Y(f"Michaela's secret identity is revealed: \"Michaela reveals herself as Anna Parkhurst\" ({D}tt0085169.md)."),
 "origin_learnt": Y(f"Anna learns she is a clone: \"Anna discovers she was part of a cloning experiment\" ({D}tt0085169.md)."),
 "blood_tie_tested": Y(f"Anna deduces her double is her genetic sister: \"Anna Smithson and I are sisters!\" ({D}tt0085169.enrichment.md)."),
 "character_on_trial": Y(f"Whether Anna's mind is Zimmerman's by genes is tested, and she proves to be individualizing: \"The consensus is that you are individualizing.\" ({D}tt0085169.enrichment.md)."),
 "inherited_illness": N("Kleptomania and headaches are traced to Zimmerman's life, not presented as an inherited disease."),
 "cure_sought": N("No cure is sought."),
 "project_destroyed": N("Jelliff keeps grooming another Anna; the project is not ended."),
 "maker_falls": N("The film ends with Jelliff considering Parkhurst's offer."),
 "creation_dies": N("The planned killing of the Annas does not happen."),
 "creation_free": U(f"Parkhurst demands freedom for all the Annas, but the end is open: \"The movie ends with Jelliff considering her offer.\" ({D}tt0085169.md)."),
}
stories.append({"imdb_id":"tt0085169","title":"Anna to the Infinite Power","story":"not_applicable","moves":m,"missing_plot":"",
 "order":["warning_ignored","being_made","creation_rejected","character_on_trial","blood_tie_tested","origin_learnt","creation_used","truth_out"]})

json.dump(stories, open("runs/plots/reading/b09/marks.json","w"), ensure_ascii=False, indent=1)
