import json
from pathlib import Path

MOVES = ["being_made","being_altered","self_experiment","germ_made","breeding_plan","for_loved_one",
"warning_ignored","creation_loose","germ_loose","creation_harms","turns_on_maker","creation_used",
"creation_rejected","truth_out","origin_learnt","blood_tie_tested","character_on_trial",
"inherited_illness","cure_sought","project_destroyed","maker_falls","creation_dies","creation_free"]

D = "works/dossiers/"
E = "works/dossiers/episodes/"
H = D + "tt0813715.enrichment.md"

def y(why): return {"mark": "yes", "why": why}
def u(why): return {"mark": "unsure", "why": why}
def n(why): return {"mark": "no", "why": why}

stories = []

# ---------------- Heroes: Chandra's list
m = {
"being_made": n("No one makes a new being in this storyline; the people with abilities are born with the marker."),
"being_altered": n("Bennet denies the Company made anyone so, and the future 'treatment' is only announced, a fake meant to kill."),
"self_experiment": y(f'Sylar changes his own biology on purpose by taking others\' powers, framed as DNA change: "I think the infusion of so many alterations to your DNA has corrupted your mind." [{E}tt0902012.md]'),
"germ_made": n("The virus is not made or engineered in this storyline (that belongs to the Shanti story)."),
"breeding_plan": y(f'In the future Hiro visits, the state controls who may breed among people with abilities: "We\'ve outlawed their breeding." [{E}tt0988309.md]'),
"for_loved_one": n("No being is made or altered to save or replace a loved one here."),
"warning_ignored": y(f'Chandra\'s wife and colleague object to his genetic research and he goes on with it: "a fool\'s errand" [{H}]'),
"creation_loose": y(f'Sylar, held and drugged by Mohinder, gets free: "Sylar stops the bullet, breaks free" [{E}tt0966897.md]'),
"germ_loose": n("The virus that strikes Molly is left to the Shanti story; nothing germ-related drives this storyline."),
"creation_harms": y(f'Sylar, self-altered, kills people for their powers, starting with Brian Davis: "kills him with a paperweight" [{E}tt0879577.md]'),
"turns_on_maker": u(f'Sylar kills Chandra, whom he blames for what he became, but Chandra did not alter him: "Chandra made him this way" [{E}tt0849980.md]'),
"creation_used": y(f'Sylar (and Ted) are held in the Company\'s cells to be studied: "We\'re going to take you apart, Gabriel, like one of your little watches." [{E}tt0902012.md]'),
"creation_rejected": y(f'People with abilities are abducted and tagged by the Company for what they are: "a hero kidnapping men and women who are different" [{E}tt0902012.md]'),
"truth_out": y(f'Bennet\'s secret work for the Company is revealed to Claire and others: "Claire tells Matt and Ted that her father is not a paper salesman" [{E}tt0950189.md]'),
"origin_learnt": y(f'Claire learns she is adopted, and later who her birth parents are: "I\'m not your biological father. / You\'re adopted." [{H}]'),
"blood_tie_tested": n("Claire finds her birth parents through her father's arrangements and her own search, not through a test or deduction."),
"character_on_trial": y(f'The story asks whether Sylar\'s killing is a genetic destiny: "It\'s an evolutionary imperative." [{E}tt0879577.md]'),
"inherited_illness": u(f'Angela says Peter\'s father\'s depression may be inherited, a claim later doubtful: "the disorder can be hereditary" [{E}tt0849980.md]'),
"cure_sought": y(f'Mohinder works on a genetic inhibitor for the abilities: "an inhibitor, a chemical that\'ll isolate the genetic mutation that causes these abnormalities" [{H}]'),
"project_destroyed": y(f'Chandra\'s list on the computer is destroyed: "Sylar wakes to find the computer holding the list destroyed" [{E}tt0969430.md]'),
"maker_falls": u(f'If Chandra counts as Sylar\'s maker, he is dead by the start of the story: "has died in New York" [{H}]'),
"creation_dies": n("Sylar is run through at Kirby Plaza but a blood trail leads away; no creation is shown dead at the end."),
"creation_free": y(f'Claire, born different, ends free of the Company and accepted by her family: "Home is anywhere our family is together." [{E}tt0988307.md]'),
}
stories.append({"imdb_id":"tt0813715","title":"Heroes","story":"Chandra's list","moves":m,
"missing_plot":"The main step, using the genetic marker to trace and list the people with abilities and warn them, is not covered by any move.",
"order":["warning_ignored","creation_used","creation_rejected","origin_learnt","self_experiment","creation_harms","character_on_trial","truth_out","creation_loose","cure_sought","project_destroyed","breeding_plan","creation_free"]})

# ---------------- Heroes: Shanti virus
m = {
"being_made": u(f'Mohinder\'s explanation implies he was conceived as a saviour sibling for Shanti, but the texts only imply it: "A healthy baby with healthy antibodies." [{E}tt1000400.md]'),
"being_altered": y(f'The Company infects Sylar with a strain that removes his powers: "injected with a non-lethal strain of the virus by the Company" [{D}tt0813715.md]'),
"self_experiment": y(f'Sylar gives himself Claire\'s blood to get his powers back: "the wounded Sylar injects himself with Claire\'s blood, heals" [{E}tt1054832.md]'),
"germ_made": y(f'Pratt weaponised the virus on Company orders: "to manipulate the virus into a weapon" [{E}tt1054831.md]'),
"breeding_plan": n("No one decides who is born or may breed in this storyline."),
"for_loved_one": u(f'The saviour-sibling idea (a child born to save his sister) is only implied: "A healthy baby with healthy antibodies." [{E}tt1000400.md]'),
"warning_ignored": y(f'Pratt urges that the virus be destroyed and the founders keep it: "she urges him to shut down the program and destroy the virus, he says the other founders would never allow it" [{E}tt1054831.md]'),
"creation_loose": y(f'Sylar, altered by the Company\'s injection, gets away: "Sylar escapes after being injected" [{D}tt0813715.md]'),
"germ_loose": y(f'The virus infects and harms people (Shanti, Molly, Niki): "She is sick with a rare virus that is destroying her nervous system" [{E}tt1000400.md]'),
"creation_harms": y(f'The injected Sylar kills Alejandro and later shoots Maya: "Sylar kills him with a knife" [{E}tt1054831.md]'),
"turns_on_maker": n("Sylar does not attack the Company that injected him in this storyline; it is Elle who attacks him."),
"creation_used": y(f'Claire, born different, is wanted for her blood as a cure: "Claire\'s blood as a cure, and the Company\'s claim on it" [{E}tt1054852.md]'),
"creation_rejected": u(f'The Company wants to strip dangerous people of their abilities, but the targets (Maury) had attacked first and Monica is spared: "some abilities in this world... must be stopped at any cost" [{E}tt1054849.md]'),
"truth_out": y(f'The Company\'s hidden making of the virus is revealed: "The Company made that virus." [{H}]'),
"origin_learnt": y(f'Matt learns he carries his father\'s ability: "Bob tells Matt he has the same abilities as Maury" [{E}tt1054850.md]'),
"blood_tie_tested": n("No kinship is shown by a test or deduction in this storyline."),
"character_on_trial": u(f'Angela tells Matt he is his father, but the story does not really test it: "You are him." [{E}tt1054852.md]'),
"inherited_illness": u(f'An inherited mental disease is claimed only as Angela\'s cover story: "That disease has obviously been passed down." [{H}]'),
"cure_sought": y(f'Mohinder cures the virus with his antibodies, later reinforced with Claire\'s blood: "The antibodies in my blood are a cure for the virus" [{E}tt0988308.md]'),
"project_destroyed": y(f'Mohinder destroys the Company\'s virus samples, and strain 138 is later vaporised: "he destroys the cabinet holding the Company\'s virus samples" [{E}tt1054849.md]'),
"maker_falls": y(f'Pratt, who weaponised the virus, is killed: "Adam kills her" [{E}tt1054831.md]'),
"creation_dies": u(f'Niki, infected with the virus, is left in an exploding warehouse, her death not stated: "Niki frees Monica from a burning warehouse but is trapped inside as it explodes" [{E}tt1054832.md]'),
"creation_free": y(f'Sylar ends free with his powers restored: "I\'m back." [{E}tt1054832.md]'),
}
stories.append({"imdb_id":"tt0813715","title":"Heroes","story":"Shanti virus","moves":m,"missing_plot":"",
"order":["germ_loose","germ_made","warning_ignored","cure_sought","creation_used","being_altered","creation_loose","project_destroyed","origin_learnt","creation_harms","truth_out","maker_falls","self_experiment","creation_free"]})

# ---------------- Heroes: The formula
m = {
"being_made": u(f'Zimmerman says he created the triplets, but the texts mostly describe infants given abilities rather than beings made: "I created you." [{H}]'),
"being_altered": y(f'Zimmerman altered the triplets (and Nathan) as infants, and the formula is given to a Marine: "DNA manipulation. A formula that would make you incredible." [{E}tt1185914.md]'),
"self_experiment": y(f'Mohinder injects himself with his formula (Ando and Peter later do too): "I injected myself with an unstable formula." [{E}tt1185917.md]'),
"germ_made": n("No microbe is made in this storyline."),
"breeding_plan": u(f'Pinehearst means to choose who gets which power, manufactured rather than bred, and Arthur relied on Nathan\'s lineage: "We get to choose who gets what power." [{E}tt1054833.md]'),
"for_loved_one": n("No one is made or altered to save or replace a loved one."),
"warning_ignored": y(f'Angela warns the formula leads to disaster and Pinehearst completes it anyway: "It can turn people like you into people like us." [{H}]'),
"creation_loose": y(f'Tracy and Nathan, engineered beings strapped down in Mohinder\'s lab, escape: "frees Nathan, and they escape" [{E}tt1185916.md]'),
"germ_loose": n("No germ is released."),
"creation_harms": y(f'Tracy, engineered, has killed a reporter, and the mutating Mohinder cocoons victims: "Tracy confesses to Nathan that she killed a reporter" [{E}tt1185915.md]'),
"turns_on_maker": y(f'Tracy attacks Zimmerman, who made her: "Tracy nearly kills him by freezing his arms" [{E}tt1185914.md]'),
"creation_used": y(f'Mohinder straps down and experiments on Tracy and Nathan: "So you knock us out? / You experiment on us?" [{E}tt1185917.md]'),
"creation_rejected": u(f'Flint and Knox wreck the lab so others will not get powers and Knox kills the injected Marine, but in a fight over the formula: "we ain\'t so special no more" [{E}tt1054834.md]'),
"truth_out": y(f'Angela reveals the Company\'s hidden programme of synthetic abilities given to infants, Nathan among them: "instrumental in the company\'s development of synthetic abilities" [{E}tt1185915.md]'),
"origin_learnt": y(f'Tracy learns she was engineered (and Nathan that his ability was given): "I created you." [{E}tt1185913.md]'),
"blood_tie_tested": y(f'Micah cross-references hospital records and shows Tracy and Niki are sisters: "Same doctor too." [{E}tt1185913.md]'),
"character_on_trial": y(f'The storyline asks whether Sylar\'s killing hunger is his nature, given his parentage: "Does the hero or the villain inside us / Win the day?" [{E}tt1185913.md]'),
"inherited_illness": n("No inherited disease appears; Daphne's cerebral palsy is not said to be inherited."),
"cure_sought": y(f'Mohinder seeks a cure for his formula-made mutation, by the formula itself: "It\'ll be the cure." [{E}tt1054834.md]'),
"project_destroyed": y(f'The Pinehearst lab and the formula are destroyed: "Peter and Flint destroy the lab" [{H}]'),
"maker_falls": y(f'Arthur, who drove the formula and authorised Nathan\'s alteration, is killed: "sends the bullet through Arthur\'s head, killing him" [{E}tt1054833.md]'),
"creation_dies": y(f'Niki, one of the engineered triplets, is dead and buried, and the injected Marine is killed: "meets Niki\'s orphaned son Micah at the funeral" [{E}tt1185913.md]'),
"creation_free": y(f'Ando, made special by the formula, ends free using his new power: "his touch magnifies Matt\'s telepathy" [{E}tt1054834.md]'),
}
stories.append({"imdb_id":"tt0813715","title":"Heroes","story":"The formula","moves":m,"missing_plot":"",
"order":["being_altered","creation_dies","self_experiment","blood_tie_tested","origin_learnt","character_on_trial","warning_ignored","creation_harms","turns_on_maker","truth_out","creation_used","creation_loose","cure_sought","maker_falls","project_destroyed","creation_free"]})

# ---------------- Heroes: Fugitives
m = {
"being_made": n("No being is made in this storyline."),
"being_altered": y(f'Nathan\'s ability was given to him as an infant, as he says himself: "My abilities were given to me." [{E}tt1054838.md]'),
"self_experiment": y(f'Sylar keeps changing his own DNA by taking abilities and shape-shifting: "I\'m shifting and reassembling my DNA so much" [{E}tt1385195.md]'),
"germ_made": n("No germ appears."),
"breeding_plan": n("No one plans who will be born or may breed; the round-up is about confinement."),
"for_loved_one": n("No being is made or altered for a loved one."),
"warning_ignored": u(f'Mohinder refuses Nathan\'s plan to have science eliminate the abilities, but the plan never really goes ahead: "That\'s not gonna happen." [{E}tt1054838.md]'),
"creation_loose": y(f'Tracy, an engineered being held by the agency, escapes: "when Tracy escapes and freezes a man to death" [{E}tt1054837.md]'),
"germ_loose": n("No germ appears."),
"creation_harms": y(f'Sylar, self-altered, kills Nathan: "Sylar slits his throat" [{E}tt1394706.md]'),
"turns_on_maker": n("Neither Tracy nor Sylar harms their own maker in this storyline."),
"creation_used": y(f'People with abilities are held drugged in Building 26: "prisoners with abilities lie sedated under heat lamps" [{E}tt1054842.md]'),
"creation_rejected": y(f'People with abilities are hunted as a class: "redesignated \'terrorists\'" [{E}tt1054836.md]'),
"truth_out": y(f'Nathan\'s hidden ability is found out by Danko: "Nathan flies, in Danko\'s sight" [{E}tt1054840.md]'),
"origin_learnt": y(f'Sylar learns that Martin Gray is not his father and finds his biological father: "You were given to me." [{E}tt1054835.md]'),
"blood_tie_tested": y(f'Sylar\'s lie-detecting power shows Martin is not his father: "not the son of a man / Who repairs watches" [{E}tt1054835.md]'),
"character_on_trial": y(f'Sylar\'s father tells him killing is his inherited nature: "You have to kill. It\'s who you are." [{E}tt1054840.md]'),
"inherited_illness": n("Samson's cancer is not said to be inherited."),
"cure_sought": u(f'Nathan wants scientists to eliminate the abilities, but no attempt is shown: "Get the best team of scientists, and we find a way to eliminate these abilities forever." [{E}tt1054838.md]'),
"project_destroyed": y(f'The round-up programme is closed at the end: "the President has shut Building 26" [{E}tt1394706.md]'),
"maker_falls": u(f'Sylar, his own maker, ends with his identity overwritten as Nathan, which may count as losing everything: "You\'re no longer Sylar. / No longer Gabriel Gray." [{E}tt1394706.md]'),
"creation_dies": y(f'Nathan, whose ability was given to him, is killed: "Sylar slits his throat" [{E}tt1394706.md]'),
"creation_free": y(f'Hiro and Ando free the prisoners and the facility is shut: "free the prisoners" [{E}tt1394706.md]'),
}
stories.append({"imdb_id":"tt0813715","title":"Heroes","story":"Fugitives","moves":m,"missing_plot":"",
"order":["being_altered","self_experiment","creation_rejected","creation_used","origin_learnt","blood_tie_tested","creation_loose","creation_harms","character_on_trial","truth_out","creation_free","creation_dies","project_destroyed"]})

# ---------------- Monster from Green Hell
W = "works/sources/tt0050723/wikipedia_en.txt"
m = {
"being_made": n("The giant wasps arise by accident from radiation; no one makes them on purpose."),
"being_altered": n("The wasps were sent up to test survival, and the mutation was not intended."),
"self_experiment": n("No one changes their own biology."),
"germ_made": n("No germ appears."),
"breeding_plan": n("No one plans who is born."),
"for_loved_one": n("Nothing is done for a loved one."),
"warning_ignored": n("Doubts are voiced about Brady's theory, not warnings against the work going ahead."),
"creation_loose": y(f'The rocket with the wasps goes astray and lands in Africa: "After one of their rockets carrying wasps malfunctions and goes off course" [{W}]'),
"germ_loose": n("No germ appears."),
"creation_harms": y(f'The giant wasps kill natives and Dr. Lorentz: "Lorentz has been killed by a monster" [{W}]'),
"turns_on_maker": u(f'The wasps pursue the party of the scientists whose programme sent them up, though no one altered them on purpose: "Lorna and the men are pursued by one of the wasps" [{W}]'),
"creation_used": u(f'The wasps were test subjects sent into space, but before they became mutants: "sends various animals and insects into space to test their survival rates" [{W}]'),
"creation_rejected": n("The wasps are attacked only after they have killed people."),
"truth_out": n("Nothing hidden is revealed; Brady's theory is doubted, not concealed."),
"origin_learnt": n("No character learns their own origin."),
"blood_tie_tested": n("No kinship is tested."),
"character_on_trial": n("No question of character from genes."),
"inherited_illness": n("No inherited disease."),
"cure_sought": n("No cure is sought."),
"project_destroyed": n("The space test programme is not ended in the story."),
"maker_falls": n("There is no deliberate maker, and Brady and Morgan survive."),
"creation_dies": y(f'The volcano kills all the wasps: "spewing massive lava flows that destroy all the wasps" [{W}]'),
"creation_free": n("The wasps all die."),
}
stories.append({"imdb_id":"tt0050723","title":"Monster from Green Hell","story":"not_applicable","moves":m,"missing_plot":"",
"order":["creation_loose","creation_harms","creation_dies"]})

# ---------------- She Demons
SD = D + "tt0052187.md"; SE = D + "tt0052187.enrichment.md"; SI = "works/sources/tt0052187/wikipedia_it.txt"; SG = "cache/opus/texts/tt0052187.txt.gz"
m = {
"being_made": n("Osler alters kidnapped women; he makes no new being."),
"being_altered": y(f'Osler exchanges gene substance between the captive girls, animals and his wife: "those poor girls are being injected with gene cells" [{SD}]'),
"self_experiment": n("Osler does not treat himself, and Mona is his subject, not the author of the treatment."),
"germ_made": n("No germ appears."),
"breeding_plan": u(f'Osler says his wartime work served a master race, but nothing about breeding is shown: "developing a master race" [{SE}]'),
"for_loved_one": y(f'The experiments are to restore his burned wife\'s beauty: "I vowed to spend the rest of my life to make her beautiful again" [{SE}]'),
"warning_ignored": u(f'Jerrie and Fred object to the experiments and Osler prepares to go on with Jerrie, but they are also his prisoners: "You\'re mad! Completely insane!" [{SD}]'),
"creation_loose": y(f'Some of the she demons have escaped into the jungle: "The escaped demons are out there." [{SG}]'),
"germ_loose": n("No germ appears."),
"creation_harms": y(f'A she demon kills Kris at the camp: "Kris viene brutalmente assassinato" [{SI}]'),
"turns_on_maker": y(f'The caged women kill Osler\'s henchman Igor: "nella gabbia ove sono prigioniere alcune donne mostruose che si avventano su di esso uccidendolo" [{SI}]'),
"creation_used": y(f'The girls are caged and used again and again: "that way I can use them over and over again" [{SD}]'),
"creation_rejected": u(f'A recaptured escapee is beaten and others threatened, though the escapees may be the ones who killed Kris: "Try to escape again I give you some of the same." [{SG}]'),
"truth_out": y(f'The survivors find out that the she demons are the girls who vanished years before: "Would those be the girls who disappeared from the island of Portenese about ten years ago?" [{SG}]'),
"origin_learnt": n("No character learns their own origin."),
"blood_tie_tested": n("No kinship is tested."),
"character_on_trial": u(f'Osler claims genes give both looks and character, and the girls gain animal instincts, but the story does not test anyone\'s character: "a chemical quality composed of genes that gives us our personal appearance our our individual character" [{SD}]'),
"inherited_illness": n("No inherited disease."),
"cure_sought": y(f'Osler tries to heal Mona\'s burns by the gene exchange: "Soon you will be beautiful again, my dear" [{SE}]'),
"project_destroyed": y(f'The bombs and the volcano bring down the laboratory: "provocando il crollo di parte del laboratorio" [{SI}]'),
"maker_falls": y(f'Osler is killed by lava: "un getto di lava uccide Osler" [{SI}]'),
"creation_dies": y(f'A she demon is found dead after the attack on the camp: "A woman\'s body with the face of a demon!" [{SG}]'),
"creation_free": n("The texts do not say what happens to the captive girls; Mona stays to die."),
}
stories.append({"imdb_id":"tt0052187","title":"She Demons","story":"not_applicable","moves":m,"missing_plot":"",
"order":["for_loved_one","cure_sought","being_altered","creation_used","creation_loose","creation_harms","creation_dies","turns_on_maker","truth_out","project_destroyed","maker_falls"]})

for s in stories:
    assert list(s["moves"]) == MOVES, s["story"]
Path("runs/plots/reading/b05/marks.json").write_text(json.dumps(stories, indent=1, ensure_ascii=False))
