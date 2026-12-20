"""Build and check marks.json for batch b03 (blind reading of plot moves)."""

import json
from pathlib import Path

ROOT = Path("/Users/jose/analyses/film_and_genetics")
OUT = ROOT / "runs/plots/reading/b03/marks.json"
EP = "works/dossiers/episodes/"

MOVES = [
    "being_made", "being_altered", "self_experiment", "germ_made", "breeding_plan",
    "for_loved_one", "warning_ignored", "creation_loose", "germ_loose", "creation_harms",
    "turns_on_maker", "creation_used", "creation_rejected", "truth_out", "origin_learnt",
    "blood_tie_tested", "character_on_trial", "inherited_illness", "cure_sought",
    "project_destroyed", "maker_falls", "creation_dies", "creation_free",
]

# Each entry: move -> (mark, reason, quote, file). quote/file empty for "no".
STORIES = []

STORIES.append({
    "imdb_id": "tt0374455", "title": "Stargate Atlantis", "story": "ATA gene",
    "missing_plot": "",
    "moves": {
        "being_made": ("unsure", "Otho says the royal family has been selectively bred for the gene over generations, which may count as breeding new beings on purpose, though no individual birth is shown", "the very gene for which our royal family has been so selectively bred", EP + "tt0709257.md"),
        "being_altered": ("yes", "Beckett gives McKay the ATA gene by gene therapy", "I am manipulating your DNA.", EP + "tt0709233.md"),
        "self_experiment": ("yes", "Otho takes the gene therapy himself to claim the throne", "once Otho used the gene therapy on himself", "works/sources/tt0709257/enrich_1.txt"),
        "germ_made": ("yes", "the Hot Zone nanovirus was made by someone before the story (a machine 'virus', counted as similar to a germ)", "It's a nanovirus, one manufactured to kill humans.", EP + "tt0709235.md"),
        "breeding_plan": ("yes", "the royal genealogist chooses matches to keep the gene in the royal line and sends Mara to Sheppard to conceive", "he keeps the royal bloodlines over twenty generations and chooses matches", EP + "tt0709257.md"),
        "for_loved_one": ("no", "nobody is altered or made to save or replace a loved one", "", ""),
        "warning_ignored": ("no", "nobody objects to the gene therapy that then goes ahead; the proposal to give it to everyone is dropped", "", ""),
        "creation_loose": ("no", "the altered or gene-carrying people are not escaped or released creations", "", ""),
        "germ_loose": ("yes", "the nanovirus infects and kills expedition members", "two personnel, Wagner and Johnson, see hallucinations and die", EP + "tt0709235.md"),
        "creation_harms": ("yes", "Otho, altered by the therapy, plans to destroy the village and attacks Sheppard", "Otho attacks with a knife, is cut by its poisoned blade, and dies", EP + "tt0709257.md"),
        "turns_on_maker": ("unsure", "Otho got the expedition's therapy and turns on Sheppard and Beckett, but he gave it to himself, so the maker is unclear", "Otho reports the Lord Protector's death, urges Sheppard to leave, then arrests him and Mara", EP + "tt0709257.md"),
        "creation_used": ("yes", "the Genii abduct gene carriers to fly the Jumpers, and the Travelers take Sheppard's blood for his gene", "That's why you took a sample of my blood.", EP + "tt0958771.md"),
        "creation_rejected": ("unsure", "the Genii hunt gene carriers with a wanted list, but to use them, not to cast them out", "The Genii hunt expedition members who carry the ATA gene", EP + "tt0709228.md"),
        "truth_out": ("yes", "Otho's poisoning of the king and his plan to rule through the therapy are revealed in the cell", "Otho admits it", EP + "tt0709257.md"),
        "origin_learnt": ("yes", "Sheppard learns he carries the Ancient gene", "then I found out I have some mutant gene.", EP + "tt0426236.md"),
        "blood_tie_tested": ("no", "the DNA test in Coup D'etat identifies bodies, not a hidden kinship", "", ""),
        "character_on_trial": ("unsure", "the pilot raises and rejects whether carrying the gene makes one advanced, and The Tower sets hereditary rule against the therapy, but character itself is barely at issue", "It's not more advanced. It is a random characteristic.", EP + "tt0426236.md"),
        "inherited_illness": ("no", "no hereditary disease; the royal bloodlines 'deteriorated' only in the strength of the gene", "", ""),
        "cure_sought": ("yes", "the team tries to stop the nanovirus, first proposing the gene therapy and then disabling the nanites with a pulse", "So we give everyone the gene therapy?", EP + "tt0709235.md"),
        "project_destroyed": ("no", "the gene therapy programme continues", "", ""),
        "maker_falls": ("unsure", "Otho, the maker of his own alteration, dies; the therapy's developer Beckett does not fall in this storyline", "Otho attacks with a knife, is cut by its poisoned blade, and dies", EP + "tt0709257.md"),
        "creation_dies": ("yes", "Otho, altered by the therapy, dies", "Otho attacks with a knife, is cut by its poisoned blade, and dies", EP + "tt0709257.md"),
        "creation_free": ("yes", "the gene carriers taken by the Genii and by the Travelers end free", "the team find Sheppard adrift in his own Jumper", EP + "tt0958771.md"),
    },
    "order": ["germ_made", "breeding_plan", "origin_learnt", "being_altered", "germ_loose", "cure_sought",
              "self_experiment", "truth_out", "creation_harms", "creation_dies", "creation_used", "creation_free"],
})

STORIES.append({
    "imdb_id": "tt0374455", "title": "Stargate Atlantis", "story": "Retrovirus",
    "missing_plot": "",
    "moves": {
        "being_made": ("no", "no new being is made; Wraith are converted", "", ""),
        "being_altered": ("yes", "the expedition turns the captured Wraith Michael human without his consent", "But we did give him the retrovirus. We made him human.", EP + "tt0709238.md"),
        "self_experiment": ("yes", "Ellia injects herself with the unfinished retrovirus", "Ellia injects herself with the unfinished retrovirus", EP + "tt0709236.md"),
        "germ_made": ("yes", "Beckett engineers the retrovirus and later turns it into an aerosol", "We're working on a retrovirus that would alter wraith DNA", EP + "tt0709236.md"),
        "breeding_plan": ("no", "nobody decides who is born or may breed", "", ""),
        "for_loved_one": ("no", "Zaddik's serum for Ellia is not a genetic act and the retrovirus is not made for a loved one", "", ""),
        "warning_ignored": ("yes", "Teyla objected before the experiment on Michael, which went ahead", "I voiced my concern about this plan to change the Wraith into humans prior to the experiment on Michael.", EP + "tt0709222.md"),
        "creation_loose": ("yes", "Michael escapes Atlantis with Teyla as hostage and is carried off by Wraith", "Wraith carry Michael off alive", EP + "tt0709238.md"),
        "germ_loose": ("yes", "the retrovirus infects Sheppard and alters his DNA, and is released as gas on a hive", "It looks like you've been infected with the Iratus Bug retro virus.", EP + "tt0709227.md"),
        "creation_harms": ("yes", "Michael kills Sgt. Cole, and the transformed Ellia feeds on Sheppard", "shoots and kills Sgt. Cole", EP + "tt0709238.md"),
        "turns_on_maker": ("yes", "Michael kills the expedition's Sgt. Cole and later straps Beckett, who made the retrovirus, to a table", "He straps Beckett to a table", EP + "tt0773982.md"),
        "creation_used": ("yes", "Michael is kept human with daily injections under a false identity, watched as an experiment", "Beckett gives him a daily injection that he says is insulin", EP + "tt0709238.md"),
        "creation_rejected": ("yes", "the Wraith queen casts Michael out for what he was made into, and the converted colony is bombarded", "the lingering stench of what they have transformed you into will never fade.", EP + "tt0757029.md"),
        "truth_out": ("yes", "Michael finds the hidden recordings of himself as a Wraith", "watches recordings of himself as a Wraith strapped to a bed", EP + "tt0709238.md"),
        "origin_learnt": ("yes", "Michael learns he is a Wraith turned human", "So what are you saying, that-that being a Wraith is some kind of disease", EP + "tt0709238.md"),
        "blood_tie_tested": ("no", "Zaddik's kinship with Goran is told, not tested", "", ""),
        "character_on_trial": ("yes", "the story asks whether Michael's aggression comes from his Wraith nature or what was done to him", "You know, you may be able to make him look like a human, talk like a human, but he'll still be a Wraith.", EP + "tt0709238.md"),
        "inherited_illness": ("no", "no inherited disease", "", ""),
        "cure_sought": ("yes", "Beckett cures Sheppard's retroviral mutation with Iratus stem cells programmed with human RNA", "The Iratus Bug stem cell, programmed with Human RNA", EP + "tt0709227.md"),
        "project_destroyed": ("yes", "the colony of converted Wraith is bombarded and the programme fails", "Sheppard orders the hive's weapons turned on the camp", EP + "tt0773982.md"),
        "maker_falls": ("no", "Beckett is held by Michael but rescued, and Weir keeps her command", "", ""),
        "creation_dies": ("yes", "Ellia, transformed by the retrovirus, is shot and dies", "Ronon shoots her; she dies", EP + "tt0709236.md"),
        "creation_free": ("unsure", "Michael ends at large after the bombardment, but his survival is shown only later", "later episodes show Michael survived", EP + "tt0773982.md"),
    },
    "order": ["germ_made", "self_experiment", "creation_harms", "germ_loose", "creation_dies", "cure_sought",
              "warning_ignored", "being_altered", "creation_used", "truth_out", "origin_learnt",
              "character_on_trial", "turns_on_maker", "creation_loose", "creation_rejected", "project_destroyed"],
})

STORIES.append({
    "imdb_id": "tt0374455", "title": "Stargate Atlantis", "story": "Michael's hybrids",
    "missing_plot": "",
    "moves": {
        "being_made": ("yes", "Michael breeds Iratus-bug creatures from manipulated embryos and clones Beckett", "The embryo then contained enough Human DNA for me to manipulate.", EP + "tt0937136.md"),
        "being_altered": ("yes", "Michael converts captive Athosians, Kanaan among them, into hybrids", "the others have been taken to be \"converted\", Kanaan among the first", EP + "tt1173420.md"),
        "self_experiment": ("yes", "Michael rewrote his own DNA to end his need to feed", "he rewrote his DNA to eliminate his feeding need", "works/sources/tt1173419/enrich_1.txt"),
        "germ_made": ("yes", "Beckett's clone makes a phage, a genetically engineered virus, from Michael's formula", "we're working on a genetically engineered virus that might be capable of destroying the pathogen", EP + "tt1252209.md"),
        "breeding_plan": ("unsure", "in the alternate future Michael chooses which survivors become hybrids and kills the rest, but this is conversion, not heredity", "He selected the strongest and the healthiest of the survivors and converted them to hybrids.", EP + "tt1178529.md"),
        "for_loved_one": ("no", "Mirellus frees the creatures hoping to save his wife, but nothing is made or altered for a loved one", "", ""),
        "warning_ignored": ("yes", "Beckett warns that the phage comes from Michael and could harm Sheppard, and the test goes ahead", "the formula comes from michael, so as far all we know, it could-", EP + "tt1252209.md"),
        "creation_loose": ("yes", "Mirellus opens the pods and frees Michael's earliest creatures", "Mirellus admits he released the creatures", EP + "tt1252215.md"),
        "germ_loose": ("yes", "an alien pathogen from Michael's lab infects Keller and everyone who was on the planet", "Beckett finds an unidentified alien pathogen in her blood", EP + "tt1252209.md"),
        "creation_harms": ("yes", "Michael's creatures attack the team and kill Vega", "In the thickening fog Vega is dragged away and killed", EP + "tt1252215.md"),
        "turns_on_maker": ("yes", "the Beckett clone kills Michael's guards and aims at Michael, but is stopped", "Beckett goes alone, kills Teyla's two guards, and aims at Michael but cannot fire", EP + "tt1173420.md"),
        "creation_used": ("yes", "the Beckett clone is forced to work for Michael and the hybrids serve as his soldiers", "Beckett refused until Michael killed a young woman in front of him", EP + "tt1173420.md"),
        "creation_rejected": ("yes", "Michael, a creation of the retrovirus, was cast out by the Wraith for the human in him", "They sensed the Human in me.", EP + "tt0937136.md"),
        "truth_out": ("yes", "Michael reveals that he sent Teyla the visions disguised as Kanaan", "Michael reveals he sent the visions, disguised as Kanaan", EP + "tt1173419.md"),
        "origin_learnt": ("yes", "Beckett learns he is a clone", "you're not the one who just found out he was made in a test-tube.", EP + "tt1173420.md"),
        "blood_tie_tested": ("unsure", "a telomere test shows Beckett is a clone of the dead Beckett, which is identity more than kinship", "his telomeres are 30% shorter than they should be for a man of his age.", EP + "tt1173420.md"),
        "character_on_trial": ("yes", "the team ask whether Michael's human side should temper his aggression, and whether a man made by Michael can be trusted", "You'd think that the Human side of him would temper his aggression a bit.", EP + "tt0937136.md"),
        "inherited_illness": ("no", "Torren's 'gift' is not a disease", "", ""),
        "cure_sought": ("yes", "Keller reverts the hybrids with a modified retrovirus and stabilises the clone's cells", "It weeds out the wraith dna, and allows them to resume their original human form, over time.", EP + "tt1252209.md"),
        "project_destroyed": ("yes", "Michael's base collapses and the expedition ruins much of his research", "Ruined much of my research", EP + "tt1252203.md"),
        "maker_falls": ("yes", "Michael falls to his death", "she kicks his hands from the ledge so that he falls to his death", EP + "tt1252203.md"),
        "creation_dies": ("yes", "Michael kills the people in his conversion chambers, and his hybrids and creatures are killed", "Michael shuts down the conversion process, killing those in the chambers", EP + "tt1173420.md"),
        "creation_free": ("yes", "the hybrids are reverted and freed, and the clone leaves to work as a doctor", "Keller for reverting the human-Wraith hybrids, including Kanaan, to human form", EP + "tt1252209.md"),
    },
    "order": ["creation_rejected", "being_altered", "being_made", "creation_used", "creation_harms",
              "character_on_trial", "self_experiment", "truth_out", "origin_learnt", "turns_on_maker",
              "creation_dies", "project_destroyed", "creation_free", "cure_sought", "germ_loose", "germ_made",
              "warning_ignored", "creation_loose", "maker_falls"],
})

STORIES.append({
    "imdb_id": "tt0374455", "title": "Stargate Atlantis", "story": "Keller's gene therapy",
    "missing_plot": "",
    "moves": {
        "being_made": ("no", "no new being is made", "", ""),
        "being_altered": ("yes", "Todd treats his entire crew with the gene therapy", "I was so impressed, I decided to treat my entire crew.", EP + "tt1252206.md"),
        "self_experiment": ("yes", "Todd steals the formula and tries it on himself first", "he took some of the formula while his crew occupied the Daedalus, tried it", EP + "tt1252206.md"),
        "germ_made": ("no", "the disease the therapy caused was not made on purpose", "", ""),
        "breeding_plan": ("no", "nobody plans who is born or may breed", "", ""),
        "for_loved_one": ("no", "the therapy is not made for a loved one", "", ""),
        "warning_ignored": ("yes", "Todd, Ronon and Sheppard doubt or object, and the live trial goes ahead", "We both know very well that computer simulations and live trials are very different.", EP + "tt1252199.md"),
        "creation_loose": ("unsure", "treated warriors wake and roam the dying hive, which is loose but not quite an escape", "about two dozen hungry warriors, are already loose", EP + "tt1252206.md"),
        "germ_loose": ("unsure", "the therapy's complication is later called a virus that spread to the ship, though mostly a cancer-like disease", "There's no sign of the gene therapy or the virus that it caused.", EP + "tt1252210.md"),
        "creation_harms": ("yes", "a treated Wraith warrior kills and eats Lt. Williams", "seized by an unmasked Wraith warrior, killed not by feeding but by being eaten", EP + "tt1252206.md"),
        "turns_on_maker": ("unsure", "the treated warrior kills a member of the expedition whose doctor made the therapy, but Todd, not Keller, gave it to the crew", "Lt. Williams finds a wall melting into a hidden corridor", EP + "tt1252206.md"),
        "creation_used": ("unsure", "Todd's crew were meant as trial subjects and Todd is examined in custody, but the use is mostly the alteration itself", "they need Wraith willing to be test subjects", EP + "tt1252216.md"),
        "creation_rejected": ("yes", "Sheppard disables the pods so any treated occupant will suffocate", "Sheppard has McKay disable the pods' release, which will suffocate any occupant", EP + "tt1252206.md"),
        "truth_out": ("yes", "Todd's secret theft of the formula and treatment of his crew come out in his message", "he took some of the formula while his crew occupied the Daedalus", EP + "tt1252206.md"),
        "origin_learnt": ("no", "nobody learns their own origin", "", ""),
        "blood_tie_tested": ("no", "no kinship test", "", ""),
        "character_on_trial": ("yes", "the story asks whether the Wraith's nature would change with their biology", "even if all the wraith stop feeding, you think they're going to become nice and friendly overnight?", EP + "tt1252216.md"),
        "inherited_illness": ("no", "no inherited disease", "", ""),
        "cure_sought": ("unsure", "Keller seeks the cause and Todd is cured by an Iratus queen's feeding, which is not genetic unless the disease counts as a germ", "a terminally ill Wraith could be restored if an Iratus queen fed on him", EP + "tt1252206.md"),
        "project_destroyed": ("no", "the IOA wants the therapy developed further", "", ""),
        "maker_falls": ("unsure", "Todd, who altered his crew, loses crew and ship and ends in custody, but regains his alliance", "he has offered to place himself in their custody", EP + "tt1252210.md"),
        "creation_dies": ("yes", "all the treated crew die except Todd", "all the treated crew die except Todd", EP + "tt1252206.md"),
        "creation_free": ("unsure", "Todd leaves through the Stargate after Infection but ends in custody, the therapy reversed", "Todd leaves through the Stargate", EP + "tt1252206.md"),
    },
    "order": ["character_on_trial", "warning_ignored", "self_experiment", "being_altered", "truth_out",
              "creation_dies", "creation_harms", "creation_rejected"],
})

STORIES.append({
    "imdb_id": "tt1307824", "title": "V", "story": "Hybrid",
    "missing_plot": "The queen's killing of the hybrid's human mother right after the birth is not covered by any move.",
    "moves": {
        "being_made": ("no", "the hybrid was conceived by accident ('It wasn't supposed to be')", "", ""),
        "being_altered": ("yes", "Anna has the hybrid given human skin and an induced illness, and Joshua ages her quickly", "The child survives the ageing experiment", EP + "tt1776011.md"),
        "self_experiment": ("no", "nobody alters themselves", "", ""),
        "germ_made": ("no", "no germ is made", "", ""),
        "breeding_plan": ("yes", "Anna orders the hybrid destroyed and the cause found so such pregnancies never happen again", "Find out how this pregnancy came to be and how we can stop it from happening again.", EP + "tt1637575.md"),
        "for_loved_one": ("unsure", "Ryan gives Valerie phosphorus to save her, which may have heightened the child's abilities, but it was not meant to alter the child", "If he gave it to the hybrid's mother while she was pregnant, the child's abilities could have been heightened.", EP + "tt1847481.md"),
        "warning_ignored": ("yes", "Joshua warns the ageing experiment could kill the hybrid and Anna orders it anyway", "Such experimentation could result in the hybrid's death.", EP + "tt1776011.md"),
        "creation_loose": ("no", "Ryan's attempts to take the child away fail", "", ""),
        "germ_loose": ("no", "no germ", "", ""),
        "creation_harms": ("yes", "Amy kills Ryan with her tail", "she wraps her tail round his neck and kills him", EP + "tt1860136.md"),
        "turns_on_maker": ("no", "Ryan is the father of an accidental conception, not her maker; she stays loyal to Anna, who altered her", "", ""),
        "creation_used": ("yes", "Anna keeps the baby for study, experiments on her and uses her illness to control Ryan", "kept in isolation on the mothership away from his hybrid baby so that Anna can experiment on her", EP + "tt1718682.md"),
        "creation_rejected": ("yes", "Anna calls the unborn hybrid a mongrel and orders it destroyed", "It is a mongrel, a threat to our survival.", EP + "tt1637575.md"),
        "truth_out": ("yes", "Ryan's hidden identity as a Visitor, and so the baby's nature, is revealed to Valerie", "Ryan finally tells Valerie he is a Visitor", EP + "tt1637575.md"),
        "origin_learnt": ("no", "the hybrid is not shown learning her origin; Valerie learns her child's, not her own", "", ""),
        "blood_tie_tested": ("yes", "a scan reveals the baby is half Visitor, the father's hidden nature", "showed she was carrying a baby-- half human, half V", EP + "tt1637575.md"),
        "character_on_trial": ("yes", "the story asks whether the hybrid's emotions and response to Bliss come from her human or Visitor side", "A hybrid can be born with human emotions, love.", EP + "tt1637575.md"),
        "inherited_illness": ("no", "the hybrid's 'unforeseen disease' is induced by Anna, not inherited", "", ""),
        "cure_sought": ("no", "the illness is relieved by Bliss and phosphorus is not genetic", "", ""),
        "project_destroyed": ("no", "Anna's experiments on the hybrid succeed", "", ""),
        "maker_falls": ("no", "Anna ends triumphant", "", ""),
        "creation_dies": ("no", "Amy survives", "", ""),
        "creation_free": ("unsure", "Amy ends accepted by Anna as a daughter and Blisses the world, but in Anna's service", "Marcus sees Amy, who now looks about eight, call Anna \"mommy\"", EP + "tt1847481.md"),
    },
    "order": ["blood_tie_tested", "character_on_trial", "breeding_plan", "creation_rejected", "truth_out",
              "creation_used", "being_altered", "warning_ignored", "creation_harms"],
})

STORIES.append({
    "imdb_id": "tt1307824", "title": "V", "story": "Breeding programme",
    "missing_plot": "",
    "moves": {
        "being_made": ("unsure", "the queen hatchling mates with Tyler to breed hybrid offspring, but the children are not yet born", "The double seduces Tyler, mates with him", EP + "tt1860136.md"),
        "being_altered": ("yes", "the Visitors stripped half of Tyler's DNA in the womb", "Half the ladder's been stripped.", EP + "tt1739961.md"),
        "self_experiment": ("no", "nobody alters themselves", "", ""),
        "germ_made": ("yes", "an experimental virus that destroys DNA's reproductive function is stolen from a lab and used", "break into Jameson Labs to steal the experimental virus", EP + "tt1792505.md"),
        "breeding_plan": ("yes", "Anna decides who Lisa will breed with to carry the species forward with the best human genes", "Lisa will breed with whomever I tell her to.", EP + "tt1776011.md"),
        "for_loved_one": ("no", "nothing is made or altered for a loved one", "", ""),
        "warning_ignored": ("yes", "Sid warns the DNA virus is untested and could kill, and Erica uses it", "The D.N.A. virus is untested", EP + "tt1792505.md"),
        "creation_loose": ("no", "no creation escapes", "", ""),
        "germ_loose": ("yes", "Erica infects a live-aboard candidate with the virus", "Erica pours the virus into a New York candidate's coffee", EP + "tt1792505.md"),
        "creation_harms": ("yes", "the growth-accelerated queen hatchling, given Lisa's skin, kills Tyler", "mates with him and then kills and eats him", EP + "tt1860136.md"),
        "turns_on_maker": ("no", "the hatchling serves Anna", "", ""),
        "creation_used": ("yes", "Tyler is examined and used to breed, and the genes of the genetically exceptional live-aboards are harvested", "with Tyler aboard, we can begin the next phase of interbreeding.", EP + "tt1776011.md"),
        "creation_rejected": ("yes", "Anna has the live-aboards altered by the virus executed", "the carriers executed", EP + "tt1792505.md"),
        "truth_out": ("yes", "Sid finds that the Visitors stripped Tyler's DNA in utero", "They corrupted Tyler's D.N.A.", EP + "tt1739961.md"),
        "origin_learnt": ("yes", "Erica finally tells Tyler everything", "Erica, fearing for Tyler, tells him everything by phone", EP + "tt1860136.md"),
        "blood_tie_tested": ("yes", "a blood test claims Joe is not Tyler's father", "There's supposed to be certain matchups in blood work between parents and their kids. Ours didn't line up.", EP + "tt1631267.md"),
        "character_on_trial": ("yes", "the story asks whether human DNA brings human emotion into the Visitors, as with Tyler after the injection", "The injection of the pooled human D.N.A. has triggered an unforeseen emotional response in him.", EP + "tt1847481.md"),
        "inherited_illness": ("no", "the boys' collapse comes from their stripped DNA, not from inheritance", "", ""),
        "cure_sought": ("yes", "the pooled human DNA is injected as the only cure for the boys' collapsing DNA", "the only cure is the DNA mixture", EP + "tt1792505.md"),
        "project_destroyed": ("no", "the DNA bombs fail and the breeding plan is completed", "", ""),
        "maker_falls": ("yes", "Dr. Rai, the Visitor obstetrician behind the prenatal alteration, kills herself", "she is a Visitor and kills herself rather than answer", EP + "tt1776011.md"),
        "creation_dies": ("yes", "the other altered boys died as infants or collapse, and Tyler is killed", "all the ones I've found died as infants.", EP + "tt1776011.md"),
        "creation_free": ("no", "Tyler is killed and no altered boy is shown free", "", ""),
    },
    "order": ["breeding_plan", "being_altered", "creation_dies", "blood_tie_tested", "warning_ignored",
              "character_on_trial", "truth_out", "creation_used", "maker_falls", "germ_made", "germ_loose",
              "creation_rejected", "cure_sought", "origin_learnt", "creation_harms"],
})


def norm(text: str) -> str:
    return " ".join(text.split())


def main() -> None:
    stories = json.loads((ROOT / "runs/plots/reading/stories.json").read_text())
    mine = [s for s in stories if s.get("batch") == "b03"]
    out = []
    problems = []
    for spec, ref in zip(STORIES, mine, strict=True):
        for key in ("imdb_id", "title", "story"):
            if spec[key] != ref[key]:
                problems.append(f"{key} mismatch {spec[key]!r} vs {ref[key]!r}")
        if list(spec["moves"]) != MOVES:
            problems.append(f"{spec['story']}: moves incomplete or out of order")
        moves = {}
        for move, (mark, reason, quote, path) in spec["moves"].items():
            if mark not in ("yes", "no", "unsure"):
                problems.append(f"{spec['story']} {move}: bad mark")
            if mark == "no":
                why = reason[0].upper() + reason[1:] + "."
            else:
                if not quote or not path:
                    problems.append(f"{spec['story']} {move}: missing quote")
                    why = reason
                else:
                    text = (ROOT / path).read_text(errors="replace")
                    if norm(quote) not in norm(text):
                        problems.append(f"{spec['story']} {move}: quote not found in {path}: {quote}")
                    why = f'{reason[0].upper() + reason[1:]}: "{quote}" ({path}).'
            moves[move] = {"mark": mark, "why": why}
        yes = {m for m, v in moves.items() if v["mark"] == "yes"}
        if set(spec["order"]) != yes or len(spec["order"]) != len(yes):
            problems.append(f"{spec['story']}: order {sorted(set(spec['order']) ^ yes)}")
        out.append({"imdb_id": spec["imdb_id"], "title": spec["title"], "story": spec["story"],
                    "moves": moves, "missing_plot": spec["missing_plot"], "order": spec["order"]})
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    back = json.loads(OUT.read_text())
    print(len(back), "stories written")
    print("\n".join(problems) if problems else "all checks passed")


if __name__ == "__main__":
    main()
