import json
MOVES = ["being_made","being_altered","self_experiment","germ_made","breeding_plan","for_loved_one","warning_ignored","creation_loose","germ_loose","creation_harms","turns_on_maker","creation_used","creation_rejected","truth_out","origin_learnt","blood_tie_tested","character_on_trial","inherited_illness","cure_sought","project_destroyed","maker_falls","creation_dies","creation_free"]
E = "works/dossiers/episodes/"
PJ = "works/dossiers/tt0866432.enrichment.md"
def story(imdb, title, st, marks, order, missing=""):
    moves = {}
    for m in MOVES:
        if m in marks:
            moves[m] = {"mark": marks[m][0], "why": marks[m][1]}
        else:
            moves[m] = {"mark": "no", "why": "Nothing in the texts of this storyline shows it."}
    return {"imdb_id": imdb, "title": title, "story": st, "moves": moves, "missing_plot": missing, "order": order}

BORN = "The Neuros of this storyline are born genetically different (cause left open), so this move does not apply to them."
out = []
out.append(story("tt0866432", "Painkiller Jane", "Neuros", {
 "being_made": ("no", "In this storyline the aberration's cause is left open ('genetic, environmental, chemical'); the making belongs to the Vonotek storyline."),
 "being_altered": ("unsure", "In 'The League' a Neuro gives his friends powers, \"made them better\" (" + E + "tt0970081.md), a biological change on purpose, but a premise episode and not called genetic."),
 "warning_ignored": ("unsure", "Team members object to chipping, e.g. Jane \"argues that he has committed no crime\" (" + E + "tt0959174.md), and the chipping goes ahead; unclear whether the hunt counts as the genetic work."),
 "creation_loose": ("no", BORN),
 "creation_harms": ("no", BORN),
 "turns_on_maker": ("no", "No maker in this storyline."),
 "creation_used": ("yes", "Neuros are interned at NICO and studied: \"The others go straight to the lab.\" (" + E + "tt0940247.md)."),
 "creation_rejected": ("yes", "Neuros are hunted and chipped as a class: \"The mandate is to identify and contain neurological aberrants\" (" + E + "tt0886997.md)."),
 "truth_out": ("yes", "What NICO did to the inmates was hidden and comes out; Andre: \"until very recently, I had no idea what was going on at this place\" (" + E + "tt1082518.md)."),
 "origin_learnt": ("unsure", "A Neuro twin learns her parentage: \"Just before my mother died, she told me I was adopted.\" (" + PJ + "), told rather than about her genes."),
 "character_on_trial": ("yes", "The pilot claims \"the aberration interferes with the brain's ability to distinguish right from wrong\" (" + E + "tt0886997.md), and later episodes question whether being different makes them dangerous."),
 "inherited_illness": ("unsure", "Only incidental: a corpse died \"from complications due to an hereditary cardiovascular condition\" (" + E + "tt0943738.md)."),
 "cure_sought": ("no", "The chip suppresses powers but is not a genetic cure; no germ."),
 "creation_dies": ("no", BORN),
 "creation_free": ("unsure", "Some Neuros are spared: Andre \"fires a blank instead\" and lets Simon die at home under watch (" + E + "tt0959178.md); the hunt goes on."),
}, ["creation_rejected", "character_on_trial", "creation_used", "truth_out"]))

out.append(story("tt0866432", "Painkiller Jane", "Vonotek", {
 "being_made": ("unsure", "Jane: \"He created me. I'm part of a second generation.\" (" + E + "tt1082519.md); whether she was engineered before birth or altered later is not said."),
 "being_altered": ("yes", "Roberts experimented on trial subjects: \"many of the original subjects did turn out to be freaks\" (" + E + "tt1065036.md)."),
 "self_experiment": ("yes", "Roberts counts himself among his results: \"You and Randall and I are the result of my success.\" (" + E + "tt1065036.md)."),
 "germ_made": ("unsure", "Only the German article says the bar transmits \"the Neurovirus\" (" + PJ + "); the dialogue speaks only of enhancement."),
 "breeding_plan": ("unsure", "Roberts aims at \"improving the species\" (" + E + "tt1065036.md), but by experiments on people, not by choosing who is born."),
 "warning_ignored": ("yes", "Vonotek \"continued them without approval after its extension was refused\" (" + E + "tt1065036.md)."),
 "creation_loose": ("yes", "Neuros break out of NICO: \"six have escaped\" (" + E + "tt1083346.md)."),
 "creation_harms": ("yes", "\"Escaped red-sector Neuros kill guards and staff\" (" + E + "tt1082519.md)."),
 "turns_on_maker": ("no", "Jane only plans to work against Roberts as a double agent; no creation harms him or his people."),
 "creation_used": ("yes", "Roberts keeps failures whose \"biological functions have been dialed down\" and controls Jane (\"Get her ready.\") (" + E + "tt1065036.md)."),
 "creation_rejected": ("yes", "The Neuros, his failed subjects, are hunted as a class: \"The mandate is to identify and contain neurological aberrants\" (" + E + "tt0886997.md)."),
 "truth_out": ("yes", "The non-existent floor is found: \"there is a hidden floor 113\" (" + E + "tt1065036.md), and Roberts's experiments are revealed."),
 "origin_learnt": ("yes", "Jane learns what she is: \"He created me.\" (" + E + "tt1082519.md)."),
 "blood_tie_tested": ("unsure", "DNA comparison: \"The patterns are identical\" between Jane and Baumgartner (" + E + "tt1082519.md), who calls her family only figuratively."),
 "character_on_trial": ("unsure", "NICO's doctor says \"the aberration itself does not cause anti-social behavior\" (" + E + "tt1083346.md), and Jane's acts turn out to be control, not her nature."),
 "cure_sought": ("yes", "Roberts's programme: \"empower its cellular structure to fight disease, to regenerate, to heal\" (" + E + "tt1065036.md); he was said to have ALS and now walks."),
 "project_destroyed": ("unsure", "The escapees \"burn the records room\" (" + E + "tt1082519.md) and NICO's rogue experiments are stopped, but the attempt to destroy NICO fails and Vonotek goes on."),
 "maker_falls": ("no", "Roberts ends free, launching the Vono-Bar."),
 "creation_dies": ("yes", "Helios subjects are dead, \"whose participants (among them Simon Connolly) are dead\" (" + E + "tt1065036.md), and Simon dies on screen."),
 "creation_free": ("yes", "Freed from Roberts's control, Jane is kept by the team: \"Andre makes her a double agent\" (" + E + "tt1082519.md)."),
}, ["being_altered", "warning_ignored", "self_experiment", "cure_sought", "creation_used", "creation_rejected", "creation_dies", "truth_out", "creation_loose", "creation_harms", "origin_learnt", "creation_free"]))

out.append(story("tt0866432", "Painkiller Jane", "The Amazing Howie", {
 "warning_ignored": ("unsure", "Riley objects to sending Howie on, \"Then you better chip me, too\" (" + E + "tt1062180.md), and the transfer goes ahead, but the objection is to the hunt, not genetic work."),
 "creation_used": ("yes", "Howie is chipped and \"Andre rules that Howie goes to NICO\" (" + E + "tt1062180.md)."),
 "creation_rejected": ("yes", "A harmless man is hunted for his genes: \"If you have a genetic anomaly, it needs to be dealt with\" (" + E + "tt1062180.md)."),
 "truth_out": ("yes", "Seth kept Jane's results back; \"Seth admits, after Jane confronts him, that her IQ has risen 35 points\" (" + E + "tt1062180.md)."),
 "origin_learnt": ("yes", "Howie learns what he carries: \"You have a genetic mutation and that's what gives you your power.\" (" + E + "tt1062180.md)."),
 "character_on_trial": ("unsure", "Riley: \"every Neuro is potentially dangerous\" against Howie's \"I'm not dangerous.\" (" + E + "tt1062180.md); whether this is about genes making conduct is implicit."),
 "inherited_illness": ("no", "Howie thinks his gift came with his father's wand; Riley denies it; no inherited disease."),
 "creation_free": ("yes", "Riley disrupts the chip and \"Howie, with his father's wand, vanishes\" (" + E + "tt1062180.md)."),
}, ["truth_out", "origin_learnt", "creation_rejected", "creation_used", "creation_free"]))

out.append(story("tt0866432", "Painkiller Jane", "The Beast of Bolnar", {
 "creation_harms": ("no", "Kristoff is born different, so this move does not apply to him."),
 "creation_used": ("yes", "His mother is interned as a Neuro: \"I've been here for ten years\" (" + E + "tt1082517.md)."),
 "creation_rejected": ("yes", "Gabriella, who harmed no one, is suspected and \"Connor and Andre interrogate her roughly\" (" + E + "tt1082517.md)."),
 "truth_out": ("unsure", "Kristoff hides his mistreatment, fearing \"the mister\" will send him back (" + E + "tt1082517.md); it comes out only in the doctor's explanation."),
 "origin_learnt": ("yes", "The boy is reunited with his mother once identified: \"There's nothing better than being with your mother.\" (" + E + "tt1082517.md)."),
 "blood_tie_tested": ("yes", "Newman: \"I've confirmed that with dna. I've also confirmed that the boy is a neuro.\" (" + E + "tt1082517.md)."),
 "inherited_illness": ("unsure", "The aberration is passed from mother to son, \"That this freakazoid gene can be inherited?\" (" + E + "tt1082517.md), but it is a power, not clearly a disease."),
 "creation_free": ("unsure", "Kristoff ends with his mother, but inside NICO: \"There's nothing better than being with your mother.\" (" + E + "tt1082517.md)."),
}, ["creation_used", "creation_rejected", "blood_tie_tested", "origin_learnt"],
 "The main step, the boy's unconscious power killing his abusive adoptive father, is not covered because a being born different cannot take creation_harms."))

PD = "works/sources/tt0052765/dialogue/opus_en.txt"
out.append(story("tt0052765", "Picnic on the Grass", "not_applicable", {
 "being_made": ("unsure", "Admirers' son was conceived by artificial insemination with selected semen: \"Their child is a product of artificial insemination.\" (" + PD + "); assisted conception, not clearly engineering."),
 "breeding_plan": ("yes", "Alexis: \"Biology teaches us that, to improve the race, we can only count on heredity control.\" (" + PD + "), and he accepts Nénette as a subject."),
 "warning_ignored": ("unsure", "A priest objects, \"Scientific dictatorship will be a fine mess.\" (" + PD + "), and the campaign goes on, but no insemination is done in the story."),
 "truth_out": ("unsure", "Nénette leaves in secret, \"Don't tell Mr Alexis why I left.\" (" + PD + "), and he later finds her pregnant, but the reason for her leaving is never told him."),
 "blood_tie_tested": ("unsure", "Paternity by elimination: \"Well, it can't be the pedlar's.\" (" + PD + "); more a statement than a test."),
 "project_destroyed": ("no", "Despite \"Down with science!\" he keeps his campaign and nothing is ended."),
}, ["breeding_plan"],
 "The main step, the eugenicist scientist swept into natural passion and fathering a child the natural way instead of by insemination, is not covered by any move."))

KD = "works/dossiers/tt0052969.md"
KE = "works/dossiers/tt0052969.enrichment.md"
KW = "works/sources/tt0052969/wikipedia_en.txt"
KC = "cache/opus/texts/tt0052969.txt.gz"
out.append(story("tt0052969", "The Killer Shrews", "not_applicable", {
 "being_made": ("yes", "The giant shrews were bred in the experiments: \"Two litters were born.\" (" + KD + ")."),
 "breeding_plan": ("unsure", "The aim is to shrink humans by heredity: \"If we were half as big as we are now, we could live twice as long on our natural resources.\" (" + KE + "); a plan for the population, not about who is born."),
 "warning_ignored": ("no", "Thorne's protest comes after the escape and the work does not go on."),
 "creation_loose": ("yes", "The shrews \"escaped through Jerry's drunken negligence\" (" + KD + ")."),
 "creation_harms": ("yes", "\"The starving shrews kill Rook, Mario and Radford\" (" + KD + ")."),
 "turns_on_maker": ("yes", "The shrews kill the maker's own people: \"Another shrew gets in and bites Radford, killing him.\" (" + KW + ")."),
 "creation_used": ("yes", "Lab shrews are bred and dosed: \"expose about half of them to the Hoskins factor\" (" + KE + ")."),
 "creation_rejected": ("yes", "The loose shrews are poisoned as a class: \"I concocted the most virulent poison I could with the materials I had at hand.\" (" + KC + ")."),
 "truth_out": ("yes", "The shrews are kept from Thorne until Ann tells him: \"She explains that Marlowe's experiments have created a batch of mutant wolf-sized shrews\" (" + KW + ")."),
 "cure_sought": ("no", "Only an antidote for the bite is asked about; not genetic, no germ."),
 "project_destroyed": ("unsure", "The compound is overrun and abandoned, and Ann vows \"I'll never have anything to do with it again.\" (" + KC + "), but the end of the work is not stated."),
 "maker_falls": ("no", "Craigis escapes alive to the boat."),
 "creation_dies": ("yes", "\"Mario discovers the shrew and shoots it fatally\" (" + KW + ")."),
 "creation_free": ("no", "The shrews are left to starve: \"there'll be one shrew left on the island, and he'll be dead of starvation\"."),
}, ["being_made", "creation_loose", "creation_rejected", "creation_used", "truth_out", "creation_harms", "turns_on_maker", "creation_dies"]))

json.dump(out, open("/Users/jose/analyses/film_and_genetics/runs/plots/reading/b06/marks.json", "w"), ensure_ascii=False, indent=1)
