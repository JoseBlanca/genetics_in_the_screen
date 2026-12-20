"""Build marks.json for batch b02 and check it."""
import json
import re
from pathlib import Path

ROOT = Path("/Users/jose/analyses/film_and_genetics")
OUT = ROOT / "runs/plots/reading/b02/marks.json"
MOVES = ["being_made", "being_altered", "self_experiment", "germ_made", "breeding_plan", "for_loved_one",
         "warning_ignored", "creation_loose", "germ_loose", "creation_harms", "turns_on_maker", "creation_used",
         "creation_rejected", "truth_out", "origin_learnt", "blood_tie_tested", "character_on_trial",
         "inherited_illness", "cure_sought", "project_destroyed", "maker_falls", "creation_dies", "creation_free"]
EP = "works/dossiers/episodes/"
OP = "works/sources/tt0204993/dialogue/opus_en.txt"
VI = "works/sources/tt0020549/wikipedia_en.txt"


def q(text, quote, f):
    return {"text": text, "quote": quote, "file": f}


def story(imdb, title, name, marks, missing, order):
    moves = {}
    for m in MOVES:
        v = marks.get(m)
        if v is None:
            raise SystemExit(f"{name}: missing {m}")
        mark, why = v[0], v[1]
        if isinstance(why, dict):
            why = f'{why["text"]}: "{why["quote"]}" ({why["file"]}).'
        moves[m] = {"mark": mark, "why": why}
    return {"imdb_id": imdb, "title": title, "story": name, "moves": moves, "missing_plot": missing, "order": order}


N = "no"
stories = []

# ---------------- Manticore
stories.append(story("tt0204993", "Dark Angel", "Manticore", {
    "being_made": ("yes", q("Manticore made the X5s, as Logan tells Max", "using recombinant DNA to produce a superior human", EP + "tt0235326.md")),
    "being_altered": ("yes", q("At the genetics conference Dr Tanaka has genetically manipulated a living boy, Jude", "whom Tanaka's genetic manipulation kept alive", EP + "tt0554590.md")),
    "self_experiment": (N, "No one in this storyline changes their own biology; Logan's treatment by Dr Vertes is hers, not his own."),
    "germ_made": (N, "No microbe is made in these episodes."),
    "breeding_plan": ("unsure", q("Manticore chose how its soldiers would be born, but the texts speak of manufacture by IVF and surrogates, not of a line", "the children's mothers were recruited for pay as surrogate mothers", EP + "tt0554578.md")),
    "for_loved_one": (N, "No being is made or altered to save or replace a loved one."),
    "warning_ignored": ("unsure", q("Dr Vertes left Manticore over its experiments, which went on, but she objected by leaving rather than by warning", "she left Manticore because she could no longer deal with the experiments", EP + "tt0554571.md")),
    "creation_loose": ("yes", q("The X5 children escape Manticore in 2009", "nine-year-old genetically enhanced children escape from a government lab", EP + "tt0235326.md")),
    "germ_loose": (N, "No germ is released."),
    "creation_harms": ("yes", q("The X5 Ben murders men", "Ben is shown kidnapping men, tattooing them, arming and releasing them, then hunting and killing them", EP + "tt0554589.md")),
    "turns_on_maker": ("yes", q("Zack and Max seize and beat Lydecker, Manticore's colonel", "Lydecker stays calm under Zack's blows", EP + "tt0554567.md")),
    "creation_used": ("yes", q("Recaptured X5s are held, drugged and interrogated, and Zack's organs harvested", "They'd been harvesting his organs", EP + "tt0554597.md")),
    "creation_rejected": ("yes", q("Lydecker hunts the escapees as a class, with lethal force authorised", "deadly force is now authorised to neutralise the X5s", EP + "tt0554599.md")),
    "truth_out": ("yes", q("Max reveals her hidden nature to her friends; also Zack is unmasked as 'Sam' and Ben as the killer", "What if I told you I was a genetically revved-up female?", EP + "tt0554572.md")),
    "origin_learnt": ("yes", q("Max learns from Hannah how she was conceived and borne", "She tells Max that the children's mothers were recruited for pay as surrogate mothers", EP + "tt0554578.md")),
    "blood_tie_tested": (N, "Barcodes identify bodies and unit members, but no test reveals a hidden kinship."),
    "character_on_trial": ("yes", q("Lydecker claims Max is a killer by make, and Max fears it after Ben", "Lydecker uses it to tell Logan that Max is a born killer", EP + "tt0554589.md")),
    "inherited_illness": (N, "Max's seizures and Brin's progeria come from the engineering or a spontaneous mutation, not from inheritance."),
    "cure_sought": ("yes", q("Tanaka's genetic work healed Jude; Max goes hoping it can fix her seizures", "uses gene manipulation of living persons to \"fix\" chronic problems", EP + "tt0554590.md")),
    "project_destroyed": ("unsure", q("Manticore's shutdown is only mentioned in this storyline's last episode; it happens in another storyline", "when Manticore shut down \"an enterprising lab tech\" sold him", EP + "tt0554597.md")),
    "maker_falls": ("yes", q("Dr Tanaka, who altered Jude, is killed; Dr Vertes of Manticore is shot by Lydecker", "his men throw Dr. Tanaka off the roof", EP + "tt0554590.md")),
    "creation_dies": ("yes", q("Max kills Ben", "Max, in tears, breaks his neck and flees", EP + "tt0554589.md")),
    "creation_free": ("yes", q("Max stays free; Jace escapes to Mexico; Zack gets a new life", "Logan arranges for Jace to go to Mexico to raise her child", EP + "tt0554571.md")),
}, "", ["being_made", "creation_used", "creation_harms", "creation_loose", "creation_rejected", "being_altered",
        "cure_sought", "origin_learnt", "truth_out", "maker_falls", "turns_on_maker", "creation_free",
        "character_on_trial", "creation_dies"]))

# ---------------- Red Series
stories.append(story("tt0204993", "Dark Angel", "Red Series", {
    "being_made": ("yes", q("Max is hunted as one of Manticore's made prototypes", "if they can get their hands on a genetically enhanced prototype", OP)),
    "being_altered": ("yes", q("Johanssen's volunteers are fitted with a neural implant that changes their bodies (not genetic)", "the implant is shown embedding itself in the man's neck", EP + "tt0554594.md")),
    "self_experiment": ("yes", q("Max puts the Red implant into herself", "Max uses the Red implant on herself", EP + "tt0554594.md")),
    "germ_made": (N, "No microbe is made."),
    "breeding_plan": ("yes", q("The Reds' handlers want Max's ova to breed a new generation of soldiers", "You just wanted me for breeding.", OP)),
    "for_loved_one": (N, "Nothing is made or altered to save a loved one."),
    "warning_ignored": (N, "No warning about the work is ignored in the texts."),
    "creation_loose": (N, "Max is already free; nothing escapes or is released."),
    "germ_loose": (N, "No germ."),
    "creation_harms": ("yes", q("The implanted Reds attack Max and hold Cindy hostage", "hold her hostage, and make her call Max", EP + "tt0554594.md")),
    "turns_on_maker": ("yes", q("Johanssen, who fits the implants, is killed by his own soldier", "Johanssen is killed by one of his own mortally wounded soldiers", EP + "tt0554594.md")),
    "creation_used": ("yes", q("Johanssen exploits the convict soldiers and lies to them", "He lies to his men about Max's genetics", EP + "tt0554594.md")),
    "creation_rejected": ("yes", q("The Reds hunt Max for being a Manticore transgenic", "They've been told by their handlers that your genetic code can prolong their life spans.", OP)),
    "truth_out": ("yes", q("Bruno's plan to sell Max, and Johanssen's lie to his men, come out", "Bruno reveals that he planned all along to sell Max to Johanssen", EP + "tt0554593.md")),
    "origin_learnt": (N, "Max learns nothing new about her own origin; Cindy learns Max's secret."),
    "blood_tie_tested": (N, "No kinship test."),
    "character_on_trial": (N, "The story does not ask whether anyone's character comes from their genes."),
    "inherited_illness": (N, "No inherited disease."),
    "cure_sought": ("yes", q("Max's transgenic blood is transfused again to heal Logan's spine; the South Africans seek a DNA fix for the Reds", "Revved-up Manticore blood's the only explanation.", OP)),
    "project_destroyed": (N, "The Red team is wiped out, but no programme or lab is said to end."),
    "maker_falls": ("yes", q("Johanssen, who implants the Reds, dies", "Johanssen is killed by one of his own mortally wounded soldiers", EP + "tt0554594.md")),
    "creation_dies": ("yes", q("Burnt-out and fighting Reds die", "One, about to burn out and die, lets his fellow soldiers burn him on a pyre", EP + "tt0554594.md")),
    "creation_free": ("yes", q("Max survives free and Cindy accepts her secret", "Max's risking her life to save her goes a long way toward her forgiving Max", EP + "tt0554594.md")),
}, "", ["being_made", "being_altered", "creation_used", "cure_sought", "breeding_plan", "creation_rejected",
        "creation_harms", "truth_out", "creation_dies", "self_experiment", "turns_on_maker", "maker_falls",
        "creation_free"]))

# ---------------- Tinga
stories.append(story("tt0204993", "Dark Angel", "Tinga", {
    "being_made": ("yes", q("Manticore's vault holds the material to make more transgenics, and an X7 clone of Max appears", "apparently an X7 clone of her", EP + "tt0554558.md")),
    "being_altered": ("unsure", q("Madame X runs an experiment on Tinga whose nature is not stated", "Tinga in water with tubes, called her \"incubator\" by the reviewer; what is done to her is unknown", EP + "tt0554585.md")),
    "self_experiment": (N, "No one treats themselves."),
    "germ_made": (N, "Lydecker's nanomachines in Case are not a microbe."),
    "breeding_plan": ("yes", q("Lydecker wants Tinga back to breed more children like her son", "they can make more children like Case", EP + "tt0554580.md")),
    "for_loved_one": (N, "Zack's heart is a transplant, not a making or altering."),
    "warning_ignored": (N, "No warning about the experiments is reported."),
    "creation_loose": ("yes", q("Max breaks Tinga out of Madame X's tank (and Tinga is an earlier escapee)", "Max breaks the glass to free Tinga", EP + "tt0554585.md")),
    "germ_loose": (N, "No germ."),
    "creation_harms": ("yes", q("The brainwashed X5 Brin knocks Tinga out; an X7 clone shoots Max", "In reality the clone shot her through the heart", EP + "tt0554558.md")),
    "turns_on_maker": ("yes", q("Max attacks Lydecker, and the X5s storm Manticore", "who flies at him in a rage", EP + "tt0554558.md")),
    "creation_used": ("yes", q("Lydecker tests Case; Madame X experiments on Tinga and orders Max's organs harvested", "Madame X orders her other organs harvested", EP + "tt0554558.md")),
    "creation_rejected": ("yes", q("The escaped X5s are hunted and taken back one by one", "how the X5s are being recaptured one by one", EP + "tt0554580.md")),
    "truth_out": ("yes", q("Case's barcode reveals Lydecker's hidden nanomachine infection", "Lydecker had infected him with nanomachines", EP + "tt0554580.md")),
    "origin_learnt": ("unsure", q("Max and Zack find their own genetic samples in the vault and meet a clone of Max, but learn nothing said about their own making", "including samples of themselves", EP + "tt0554558.md")),
    "blood_tie_tested": (N, "Lydecker tests Case's abilities, but the mother-son tie is not hidden."),
    "character_on_trial": (N, "Not raised here."),
    "inherited_illness": (N, "Case inherits abilities, not a disease."),
    "cure_sought": (N, "Case's antidote is counter-nanomachines and Max's rescue a heart transplant; neither is genetic or against a germ."),
    "project_destroyed": ("yes", q("The X5s blow up Manticore's DNA vault", "the vault's genetic material is destroyed", EP + "tt0554558.md")),
    "maker_falls": ("unsure", q("Lydecker turns fugitive from Manticore and nearly kills himself, but Madame X keeps her power", "he decides to shoot Max and then himself", EP + "tt0554558.md")),
    "creation_dies": ("yes", q("Tinga dies in the experiment; Zack kills himself", "Tinga is dead; the experiment on her was apparently interrupted", EP + "tt0554558.md")),
    "creation_free": ("yes", q("Case, who inherited X5 traits, escapes abroad; Krit and Syl return safely", "Logan arranges for Charlie and Case to flee the country", EP + "tt0554580.md")),
}, "", ["being_made", "creation_loose", "creation_rejected", "creation_used", "truth_out", "breeding_plan",
        "creation_harms", "creation_free", "creation_dies", "turns_on_maker", "project_destroyed"]))

# ---------------- Freaks in public
stories.append(story("tt0204993", "Dark Angel", "Freaks in public", {
    "being_made": ("yes", q("The transgenics were made by Manticore and Sandeman", "We were made in America and we're not going anywhere.", EP + "tt0554573.md")),
    "being_altered": (N, "White's snake blood tests immunity and Joshua's blood heals Logan; neither changes what someone is."),
    "self_experiment": (N, "Removing barcodes by laser is not a biological change."),
    "germ_made": ("yes", q("White has Cyril engineer a plague aimed at transgenics", "to create a virus that kills transgenics", EP + "tt0554592.md")),
    "breeding_plan": ("yes", q("Manticore paired X5s as breeding partners, and the cult has its breeding line", "We were breeding partners.", EP + "tt0554573.md")),
    "for_loved_one": (N, "Nothing is made or altered for a loved one."),
    "warning_ignored": (N, "No warning about the plague or the work is reported."),
    "creation_loose": ("yes", q("Transgenics got out when Manticore fell, and White releases one to be caught in public", "deliberately releases a transgenic to be publicly captured", EP + "tt0554579.md")),
    "germ_loose": ("yes", q("Cyril's trial viruses kill people in Chinatown", "the deaths were trial runs of viruses made to kill only people with specific genes", EP + "tt0554592.md")),
    "creation_harms": ("yes", q("Isaac, Joshua's brother, kills police officers", "Policemen in Seattle are being killed by an attacker", EP + "tt0554600.md")),
    "turns_on_maker": ("unsure", q("Joshua beats White, Sandeman's son, but White is the maker's enemy rather than his people", "Joshua beats White in revenge for Annie", EP + "tt0554573.md")),
    "creation_used": ("yes", q("White holds a transgenic and infects it as a test", "Put the snake blood in me and said it would kill me.", EP + "tt0554579.md")),
    "creation_rejected": ("yes", q("A harmless transgenic is shot on sight, and the public turns on transgenics as a class", "seeing him holding the child, shoots him dead", EP + "tt0554592.md")),
    "truth_out": ("yes", q("Hidden transgenics are exposed, Alec among them", "My golden boy's a mutant.", EP + "tt0554573.md")),
    "origin_learnt": ("unsure", q("Logan tells Max the runes may have been put in her genome from the start, a conditional reading", "in your genome from day one, like your bar code", EP + "tt0554573.md")),
    "blood_tie_tested": ("yes", q("A DNA match leads Max to deduce Alec has a twin, Ben; a DNA assay shows 453 is Max's clone", "a perfect DNA match", EP + "tt0554579.md")),
    "character_on_trial": ("yes", q("Whether Isaac's violence comes from his making or his treatment is argued", "Manticore made Isaac a killer, not you", EP + "tt0554600.md")),
    "inherited_illness": (N, "No inherited disease."),
    "cure_sought": ("yes", q("Joshua's antibodies are used against the virus that makes Logan ill", "his antibodies neutralise the virus", EP + "tt0554579.md")),
    "project_destroyed": ("yes", q("Cyril's plague work is seized", "Logan keeps the material from the lab so that the man's employer cannot reuse it", EP + "tt0554592.md")),
    "maker_falls": ("yes", q("Cyril, who made the plague, is killed", "The scientist is shot dead and White, who was watching, escapes", EP + "tt0554592.md")),
    "creation_dies": ("yes", q("Joshua kills Isaac; other transgenics are shot", "then kills him to save her", EP + "tt0554600.md")),
    "creation_free": ("yes", q("The transgenics hold Terminal City and a baby is born without a barcode", "Then she's free.", EP + "tt0554573.md")),
}, "", ["breeding_plan", "being_made", "creation_used", "creation_loose", "germ_made", "creation_rejected",
        "germ_loose", "creation_dies", "truth_out", "maker_falls", "project_destroyed", "creation_free",
        "creation_harms", "character_on_trial", "cure_sought", "blood_tie_tested"]))

# ---------------- Shorties in Love
stories.append(story("tt0204993", "Dark Angel", "Shorties in Love", {
    "being_made": (N, "No being is made."),
    "being_altered": (N, "The prisoners are infected with a disease that kills them, not one that changes what they are."),
    "self_experiment": (N, "No one treats themselves."),
    "germ_made": ("yes", q("Synthedyne makes 'designer' disease agents (not said to be genetic)", "Synthedyne uses them to build a better virus", EP + "tt0554596.md")),
    "breeding_plan": (N, "No breeding."),
    "for_loved_one": (N, "Nothing is made for a loved one."),
    "warning_ignored": (N, "No warning about the work is reported."),
    "creation_loose": (N, "No creation in this storyline."),
    "germ_loose": ("yes", q("Prisoners are infected and Diamond becomes contagious", "In Diamond's cellblock, they were testing a designer disease called AN918.", EP + "tt0554596.md")),
    "creation_harms": (N, "No creation."),
    "turns_on_maker": (N, "No creation; Diamond is a victim, not a creation."),
    "creation_used": (N, "Max is briefly held, but about Diamond and not as a creation; the prisoners are not creations."),
    "creation_rejected": (N, "No creation is hunted here."),
    "truth_out": ("yes", q("The prisoners' fake diagnoses are exposed and Diamond told", "Injected you with a biological agent and pretended it was medicine.", EP + "tt0554596.md")),
    "origin_learnt": (N, "Nothing about anyone's genes."),
    "blood_tie_tested": (N, "No kinship test."),
    "character_on_trial": (N, "Not raised."),
    "inherited_illness": (N, "The disease is injected, not inherited."),
    "cure_sought": ("yes", q("Cindy is given the antidote", "Cindy tested negative and was given the antidote anyway", EP + "tt0554596.md")),
    "project_destroyed": ("unsure", q("Diamond smashes the last vial, but the programme is not said to end", "there ain't no more of that", EP + "tt0554596.md")),
    "maker_falls": ("yes", q("Diamond infects Synthedyne's CEO", "she kisses him, infecting him", EP + "tt0554596.md")),
    "creation_dies": (N, "No creation; the germ is not one."),
    "creation_free": (N, "No creation."),
}, "The core step, a company secretly testing a disease on deceived prisoners, has no move of its own: creation_used covers only creations.",
    ["germ_made", "germ_loose", "truth_out", "cure_sought", "maker_falls"]))

# ---------------- The Very Idea
stories.append(story("tt0020549", "The Very Idea", "not_applicable", {
    "being_made": ("yes", q("Alan has a child bred by chosen parents", "Alan convinces them to let him create a child through eugenics for them to adopt", VI)),
    "being_altered": (N, "No one is altered."),
    "self_experiment": (N, "No."),
    "germ_made": (N, "No germ."),
    "breeding_plan": ("yes", q("The eugenicist picks the chauffeur and the maid to be the parents", "Chosen to be the parents of this eugenic child are Joe Garvin", VI)),
    "for_loved_one": (N, "The child is meant to give his sister a child, not to save or replace a loved one."),
    "warning_ignored": (N, "The single source reports no objection."),
    "creation_loose": (N, "The baby does not escape; its parents keep it."),
    "germ_loose": (N, "No germ."),
    "creation_harms": (N, "No."),
    "turns_on_maker": (N, "No."),
    "creation_used": (N, "The baby is meant to be handed over, but nothing is done to it."),
    "creation_rejected": (N, "Only the replacement orphan, not the bred child, is rejected."),
    "truth_out": (N, "Nothing hidden is revealed."),
    "origin_learnt": (N, "No."),
    "blood_tie_tested": (N, "No."),
    "character_on_trial": (N, "The source does not say the film tests whether character comes from heredity."),
    "inherited_illness": (N, "No."),
    "cure_sought": (N, "No."),
    "project_destroyed": ("yes", q("Alan gives up and dismantles the nursery", "Alan decides to have the nursery dismantled", VI)),
    "maker_falls": ("unsure", q("Alan's plan collapses and he is despondent, but he loses nothing else", "Despondent, Alan decides to have the nursery dismantled", VI)),
    "creation_dies": (N, "No."),
    "creation_free": ("unsure", q("The bred baby stays with its own parents instead of being handed over", "They will not give up their baby", VI)),
}, "The bred couple fall in love, marry and refuse to hand over the child, a turn no move names (creation_free fits only loosely).",
    ["breeding_plan", "being_made", "project_destroyed"]))

OUT.write_text(json.dumps(stories, indent=1, ensure_ascii=False) + "\n")

# ---------------- checks
data = json.loads(OUT.read_text())
wanted = [s for s in json.loads((ROOT / "runs/plots/reading/stories.json").read_text()) if s["batch"] == "b02"]
assert [(s["imdb_id"], s["title"], s["story"]) for s in wanted] == [(s["imdb_id"], s["title"], s["story"]) for s in data]
for s in data:
    assert list(s["moves"]) == MOVES, s["story"]
    yes = {m for m, v in s["moves"].items() if v["mark"] == "yes"}
    assert set(s["order"]) == yes and len(s["order"]) == len(yes), (s["story"], yes ^ set(s["order"]))
    for m, v in s["moves"].items():
        assert v["mark"] in ("yes", "no", "unsure")
        if v["mark"] != "no":
            mt = re.search(r': "(.*)" \(([^()]+)\)\.$', v["why"])
            assert mt, (s["story"], m)
            text = (ROOT / mt.group(2)).read_text()
            assert mt.group(1) in text, (s["story"], m, mt.group(1))
print("ok", len(data))
