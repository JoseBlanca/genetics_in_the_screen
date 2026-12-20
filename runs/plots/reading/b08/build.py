import json
from pathlib import Path

ROOT = Path("/Users/jose/analyses/film_and_genetics")
MOVES = ["being_made","being_altered","self_experiment","germ_made","breeding_plan","for_loved_one",
 "warning_ignored","creation_loose","germ_loose","creation_harms","turns_on_maker","creation_used",
 "creation_rejected","truth_out","origin_learnt","blood_tie_tested","character_on_trial",
 "inherited_illness","cure_sought","project_destroyed","maker_falls","creation_dies","creation_free"]

E = "works/dossiers/episodes/"
RS = "works/dossiers/tt5420376.enrichment.md"

stories = []

def story(imdb, title, st, marks, missing, order):
    moves = {}
    for m in MOVES:
        if m in marks:
            mk, why, quote, f = marks[m]
            moves[m] = {"mark": mk, "why": why + (f' "{quote}" ({f})' if quote else ""), "_q": quote, "_f": f}
        else:
            moves[m] = {"mark": "no", "why": DEFAULT_NO.get(imdb + st, "Does not happen in this storyline."), "_q": "", "_f": ""}
    stories.append({"imdb_id": imdb, "title": title, "story": st, "moves": moves, "missing_plot": missing, "order": order})

DEFAULT_NO = {
 "tt5420376Serial killer gene": "Not in this storyline, in which nobody is made or altered in a laboratory and the issue is an inherited gene.",
 "tt5420376Chic's test": "Not in this storyline, which is only a covert kinship test and a hidden paternity.",
 "tt5420376Anthony": "Not in this storyline, which is only a custody fight over an attempted paternity test.",
 "tt0056931not_applicable": "Does not happen, or does not apply: the children are born different, so only moves 12, 13 and 23 can apply to them.",
 "tt0059914not_applicable": "Not in the texts about the film.",
 "tt0063729not_applicable": "Not in the film: no being is made or altered and there is no germ.",
}

# Riverdale: serial killer gene
story("tt5420376", "Riverdale", "Serial killer gene", {
 "origin_learnt": ("yes", "At the Farm Betty is told that childhood tests found the gene in her.",
   "They discovered that you have the MAOA and the CDH13 genes which are commonly called...", E+"tt8590036.md"),
 "character_on_trial": ("yes", "The arc repeatedly asks whether Betty's darkness is inherited or groomed by Hal, stated outright as nature versus nurture.",
   "the Coopers are a perfect case study of nature versus nurture.", E+"tt14138838.md"),
 "truth_out": ("yes", "Recovered memories show Alice hid that she carries the gene and lied that Betty was the only carrier.",
   "At the farm, you and Polly said that I was the only member of our family who had the gene, but back in the day, Dad made you get tested and you have it too.", E+"tt19856552.md"),
 "inherited_illness": ("unsure", "The gene is a predisposition to violence called a malady and said to run in the family; whether it is an illness is doubtful.",
   "It runs in my family. I have it. My mother has it.", "works/dossiers/tt5420376.md"),
 "creation_used": ("unsure", "Carriers are tested because of the gene (the twins as test subjects) and the family is the object of Glen's dissertation, but a carrier of a variant is hardly a mutant and the tests are diagnostic.",
   "And are these the subjects we'll be testing for the MAOA gene?", E+"tt20114124.md"),
 "being_altered": ("unsure", "Polly's foot-washing rite is said to remove Betty's gene, but it is a religious rite whose effect is only declared.",
   "The MAOA gene isn't there anymore.", E+"tt21151362.md"),
 "cure_sought": ("unsure", "Edgar offers to heal the 'malady' by hypnosis and Polly removes the gene by a rite; neither is a genetic means in the usual sense.",
   "Your original sin is gone. Washed clean.", E+"tt21151362.md"),
 "creation_free": ("unsure", "If Betty counts as born different, she ends freed of the gene with a gold aura; but she was never cast out.",
   "Betty looks in the mirror and sees a gold aura around herself instead of the red one", E+"tt21151362.md"),
}, "", ["origin_learnt", "character_on_trial", "truth_out"])

story("tt5420376", "Riverdale", "Chic's test", {
 "blood_tie_tested": ("yes", "Betty's covert DNA test of Chic shows no Blossom DNA, i.e. that Hal is not his father.",
   "The truth is Chic's DNA doesn't match because Hal isn't his father.", E+"tt7124328.md"),
 "truth_out": ("yes", "The result forces Alice to reveal the paternity she had hidden.",
   "But I am your mother, you understand me?", E+"tt7124328.md"),
 "origin_learnt": ("unsure", "Chic hears that Hal is not his father, but the texts do not say whether he knew already.",
   "Chic's DNA doesn't match because Hal isn't his father", E+"tt7124328.md"),
 "character_on_trial": ("unsure", "Chic throws back the shared 'darkness' between siblings, but the storyline does not really ask whether it comes from blood.",
   "Like brother, like sister, right?", E+"tt7124328.md"),
}, "", ["blood_tie_tested", "truth_out"])

story("tt5420376", "Riverdale", "Anthony", {
 "blood_tie_tested": ("unsure", "The paternity test is sought and a sample stolen, but Toni takes it back and the father is named by Percival's magic, not by a test or deduction.",
   "you aren't Baby Anthony's biological father.", E+"tt20222282.md"),
 "truth_out": ("yes", "Kevin's secret theft of the baby's DNA is found out by Toni.",
   "Steal Anthony's DNA, so you can prove you're his father?", E+"tt20222282.md"),
}, "The main step, a covert paternity sample taken and recovered by force so that the test never happens, is covered only doubtfully by blood_tie_tested.",
 ["truth_out"])

story("tt0056931", "Children of the Damned", "not_applicable", {
 "creation_used": ("yes", "The fatherless, genetically different children are brought to London and studied, their blood analysed.",
   "Brought to London for study", "works/dossiers/tt0056931.md"),
 "creation_rejected": ("yes", "The authorities, fearing the children as a species, discuss sterilising them and bombard them in the church, killing them.",
   "We could sterilize them, but we couldn't be sure it would work.", "works/dossiers/tt0056931.md"),
 "breeding_plan": ("unsure", "Officials discuss sterilising the children to stop them propagating, but it is only discussed and doubted.",
   "And if they marry and propagate, whose grandchildren will inherit the earth?", "works/dossiers/tt0056931.md"),
 "character_on_trial": ("unsure", "The children's minds are explained as a genetic mutation or another species, but the film does not set genes against upbringing.",
   "This is a sudden, unexplained mutation in the genes.", "works/dossiers/tt0056931.md"),
 "creation_free": ("no", "The children are killed at the end.", "", ""),
}, "", ["creation_used", "creation_rejected"])

D = "works/sources/tt0059914/dialogue/opus_en.txt"
story("tt0059914", "Wild, Wild Planet", "not_applicable", {
 "being_made": ("yes", "Nurmi has designed a man-made race (the creatures used in the kidnappings).",
   "A race I am proud to say we designed.", D),
 "being_altered": ("yes", "Nurmi miniaturises abducted people to doll size and prepares Connie for fusion.",
   "Perfect, miniature people.", D),
 "breeding_plan": ("unsure", "Nurmi selects people for a perfect race, which Wikipedia calls a eugenics programme, but the race is manufactured and heredity is not stressed.",
   "These tests show that none of them qualify", D),
 "warning_ignored": ("yes", "Halstead and a colleague object to the organ experiments and Nurmi carries on.",
   "It's tampering with nature.", D),
 "creation_harms": ("yes", "Nurmi's creatures abduct people; Dr Freed is left in a coma and the creatures attack Halstead's men.",
   "Watch out for their claws.", D),
 "creation_used": ("yes", "The shrunken abductees are held on Delphos as subjects for experiments.",
   "We'll use them as subjects for our experiments.", D),
 "truth_out": ("yes", "Nurmi's secret abductions and the off-limits station on Delphos are uncovered.",
   "Top secret, off limits and run by... Chem Bio Med.", "works/dossiers/tt0059914.enrichment.md"),
 "project_destroyed": ("yes", "Nurmi destroys his work as Halstead's men riot, and the base floods.",
   "I'll destroy it all.", D),
 "maker_falls": ("unsure", "Nurmi is exposed and destroys his work, but no source states his fate.",
   "Nurmi's final fate is not given in any source.", "works/dossiers/tt0059914.enrichment.md"),
 "creation_dies": ("unsure", "Halstead orders the creatures destroyed in the riot and failures are shown as scraps, but the deaths are not stated plainly.",
   "So we'll destroy them all, one after the other.", D),
 "creation_free": ("yes", "Abducted, shrunken people such as General Fowler are rescued and escape; the process can be reversed.",
   "Restored to normal.", D),
 "self_experiment": ("no", "Nurmi's fusion with Connie is only planned; it does not happen.", "", ""),
}, "", ["being_made", "warning_ignored", "creation_harms", "being_altered", "creation_used", "truth_out", "project_destroyed", "creation_free"])

T = "works/dossiers/tt0063729.md"
story("tt0063729", "Twisted Nerve", "not_applicable", {
 "inherited_illness": ("yes", "The mother carries a translocation that gave Pete Down syndrome.",
   "There is now a one in three chance, that any child produced, will be a Mongol.", T),
 "character_on_trial": ("yes", "The lecture asks whether Martin's kind of madness comes from upbringing or from the chromosomes.",
   "Or could it be some... error in the chromosome structure?", T),
 "truth_out": ("yes", "Susan finds out that 'Georgie' is Martin.",
   "Susan, suspicious, learns that Martin and Georgie are the same person", T),
 "breeding_plan": ("unsure", "The carrier mother is warned to have no more children and has Martin anyway; it is medical advice, not a plan carried out.",
   "then we have to warn the unfortunate person... no more children.", T),
}, "", ["inherited_illness", "truth_out", "character_on_trial"])

# checks
ok = True
for s in stories:
    assert set(s["moves"]) == set(MOVES) and len(s["moves"]) == 23
    yes = {m for m, v in s["moves"].items() if v["mark"] == "yes"}
    assert yes == set(s["order"]) and len(s["order"]) == len(yes), (s["story"], yes, s["order"])
    for m, v in s["moves"].items():
        if v["mark"] in ("yes", "unsure"):
            text = (ROOT / v["_f"]).read_text()
            if v["_q"] not in text:
                ok = False; print("MISSING", s["title"], s["story"], m, v["_q"])
        del v["_q"], v["_f"]
stories_ref = json.load(open(ROOT / "runs/plots/reading/stories.json"))
ref = {(x["imdb_id"], x["title"], x["story"]) for x in stories_ref if x["batch"] == "b08"}
assert ref == {(s["imdb_id"], s["title"], s["story"]) for s in stories}
out = Path(__file__).parent / "marks.json"
out.write_text(json.dumps(stories, indent=1, ensure_ascii=False))
json.loads(out.read_text())
print("ok" if ok else "quote problems", len(stories))
