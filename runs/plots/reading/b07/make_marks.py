"""Write marks.json for batch b07 and check it."""

import gzip
import json
import re
from pathlib import Path

ROOT = Path("/Users/jose/analyses/film_and_genetics")
OUT = ROOT / "runs/plots/reading/b07/marks.json"

MOVES = [
    "being_made", "being_altered", "self_experiment", "germ_made", "breeding_plan",
    "for_loved_one", "warning_ignored", "creation_loose", "germ_loose", "creation_harms",
    "turns_on_maker", "creation_used", "creation_rejected", "truth_out", "origin_learnt",
    "blood_tie_tested", "character_on_trial", "inherited_illness", "cure_sought",
    "project_destroyed", "maker_falls", "creation_dies", "creation_free",
]

O = "cache/opus/texts/"
METAM = O + "tt0585839.txt.gz"  # Metamorphosis
CAGE = O + "tt1113928.txt.gz"  # holds "The Cage"
DJ = O + "tt0585855.txt.gz"  # holds "Double Jeopardy"
RECK = O + "tt0585851.txt.gz"
GEN = O + "tt0585865.txt.gz"
MON3 = "works/sources/tt1113929/enrich_3.txt"
MON4 = "works/sources/tt1113929/enrich_4.txt"
MON2 = "works/sources/tt1113929/enrich_2.txt"
CH1 = O + "tt0542906.txt.gz"
CH2 = O + "tt0542905.txt.gz"
CH4 = O + "tt0542907.txt.gz"
CH9 = O + "tt0542902.txt.gz"
CH12 = O + "tt0542910.txt.gz"
CH13 = O + "tt0542904.txt.gz"
CH3 = O + "tt0542903.txt.gz"
CH6 = O + "tt0542908.txt.gz"
CH6W = "works/sources/tt0542908/enrich_1.txt"
CHWP = "works/sources/tt0305011/wikipedia_en.txt"


def y(why):
    return {"mark": "yes", "why": why}


def n(why):
    return {"mark": "no", "why": why}


def u(why):
    return {"mark": "unsure", "why": why}


def story(imdb_id, title, name, marks, missing, order):
    moves = {}
    for m in MOVES:
        moves[m] = marks.get(m) or n("Nothing in the texts of this storyline shows it.")
    return {"imdb_id": imdb_id, "title": title, "story": name, "moves": moves,
            "missing_plot": missing, "order": order}


stories = []

stories.append(story("tt0108783", "Gargoyles", "Mutates", {
    "being_made": n("The Mutates are not grown 'from scratch' but are humans injected with a formula, so they are altered, not made."),
    "being_altered": y(f'Sevarius injects humans, Derek among them, with a mutagenic formula: "IT WAS LOADED WITH A MUTAGENIC FORMULA," ({METAM}).'),
    "warning_ignored": u(f'Xanatos objects in front of Derek, "WE\'LL FIND A WAY TO REVERSE THE MUTATIONS." ({METAM}), and Sevarius goes on, but the end shows Xanatos staged his part.'),
    "creation_loose": y(f'A Mutate breaks out of Gen-U-Tech: "IT SEEMS ONE OF THE TEST SUBJECTS ESCAPED." ({METAM}).'),
    "creation_harms": y(f'Talon and the Mutates attack the gargoyles and nearly kill Goliath: "WHY ARE YOU STOMPING ON MY FRIEND HERE?" ({METAM}).'),
    "turns_on_maker": y(f'Talon seizes Sevarius to kill him: "GOING SOMEWHERE, DOC?" ... "THEY CAN DIE TOGETHER." ({CAGE}).'),
    "creation_used": y(f'The Mutates are test subjects kept loyal by a false hope of cure: "AND THAT DELUSION WILL KEEP HIM JUST WHERE I WANT HIM." ({METAM}).'),
    "creation_rejected": y(f'Armed guards hunt down and recapture the escaped Mutate, who had harmed no one: "TRANQ THEM ALL." ({METAM}).'),
    "truth_out": y(f'Talon learns that Xanatos, not Goliath, was behind his mutation: "GOLIATH WASN\'T SERVARIUS\' PARTNER." ({CAGE}).'),
    "origin_learnt": n("The Mutates know from the start that they were altered; what they learn later is who was to blame (truth_out)."),
    "character_on_trial": n("Whether they are 'monsters' is about their bodies, not about genes shaping character."),
    "cure_sought": y(f'Goliath kidnaps Sevarius to force a cure and Sevarius offers an antidote: "THIS IS THE ANTIDOTE." ({CAGE}).'),
    "project_destroyed": n("Only the antidote is smashed in the lab fight; Sevarius's work continues under Xanatos."),
    "maker_falls": n("Sevarius's death is faked and Xanatos rescues him at the end; neither maker loses anything."),
    "creation_free": y(f'The Mutates leave Xanatos and form their own clan: "BUT IT SEEMS I HAVE MY OWN CLAN..." ({CAGE}).'),
}, "", ["being_altered", "creation_used", "creation_loose", "creation_rejected", "cure_sought",
        "creation_harms", "truth_out", "turns_on_maker", "creation_free"]))

stories.append(story("tt0108783", "Gargoyles", "Thailog", {
    "being_made": y(f'Thailog is cloned from Goliath\'s cells: "IT WAS YOUR BLOOD THAT SPAWNED ME." ({DJ}).'),
    "breeding_plan": u(f'Sevarius chooses the traits of his new clone from the clan\'s DNA, "After I extracted the very best your gargoyle gene pools had to offer." ({GEN}), but these are manufactured beings, not a line.'),
    "warning_ignored": y(f'Hudson warns against giving their tissue to Sevarius, "The man has no conscience." ({GEN}), they give it, and he uses it to grow Little Anton.'),
    "creation_loose": y(f'Thailog escapes his makers with the ransom by faking his death: "I WOULD\'VE KNOWN THAT FAKING MY OWN DEATH WAS THE OPTIMUM MEANS" ({DJ}).'),
    "germ_made": u(f'Sevarius has an "advance-stage clone virus" ({GEN}) to kill Thailog; it is unclear whether it is an engineered germ or a poison.'),
    "germ_loose": u(f'Thailog fakes the injection, and the hypo he hands Goliath seems to petrify Little Anton: "I saw you take the virus!" ({GEN}); unclear if it is a germ.'),
    "creation_harms": y(f'Thailog attacks Lexington and forces Elisa off the road: "SOMETHING FORCED ME OFF THE--" ({DJ}).'),
    "turns_on_maker": y(f'Thailog means to burn Xanatos, Sevarius and Goliath on the oil rig: "I CAN\'T WAIT TO SEE ALL THREE OF MY PROUD FATHERS" ({DJ}).'),
    "creation_used": y(f'Thailog was programmed and tested, and the clone clan is programmed to obey: "AND THE DOCTOR\'S PRIVATE GUINEA PIG?" ({DJ}).'),
    "creation_rejected": n("Thailog and the clones are fought only after they attack; Sevarius poisons Thailog after his threats."),
    "truth_out": y(f'Lexington and Broadway hack Gen-U-Tech\'s files and find the secret cloning log: "THE EXTRACTION OF LIVING CELL SAMPLES," ({DJ}).'),
    "origin_learnt": n("Thailog knows he is a clone from the start; Goliath learns about his clone, not about himself."),
    "blood_tie_tested": u(f'Goliath\'s tie to Thailog is deduced from the hacked log, "HE\'S A CLONE. THEY GREW HIM FROM A PIECE OF YOU, LIKE A CUTTING FROM A PLANT." ({DJ}), but Thailog also simply tells him.'),
    "character_on_trial": y(f'The story asks whether Thailog is Goliath\'s blood or Xanatos\'s upbringing: "THE KID TURNED OUT TO BE A REAL CHIP OFF THE OLD BLOCK." ({DJ}).'),
    "inherited_illness": u(f'The clones die of a flaw in their DNA from the cloning, "A defect in the DNA replication chain." ({GEN}), not a disease passed down a family.'),
    "cure_sought": y(f'Sevarius makes a serum from the clan\'s DNA to save the clones: "I should be able to formulate a serum to save them, assuming I can extract the maximum amount of genetic material from all of you." ({GEN}).'),
    "project_destroyed": n("No laboratory or programme is ended; Sevarius goes on making a new clone."),
    "maker_falls": y(f'Thailog, who ordered the clone clan, dies turned to stone: "So much to say, so little time." ({GEN}).'),
    "creation_dies": y(f'The clones and Thailog petrify and die: "By the time we found them, it was too late." ({GEN}).'),
    "creation_free": n("At the end of the storyline all the clones, Thailog and Little Anton are stone."),
}, "", ["being_made", "creation_used", "creation_loose", "creation_harms", "truth_out",
        "character_on_trial", "turns_on_maker", "cure_sought", "warning_ignored",
        "creation_dies", "maker_falls"]))

stories.append(story("tt0108783", "Gargoyles", "Monsters", {
    "being_made": n("The Loch Ness monsters and Angela are natural beings; nothing is made."),
    "creation_used": u(f'Sevarius holds Nessie and Angela for study, "Angela is imprisoned alongside Nessie" ({MON4}), but they are natural beings, not creations or mutants.'),
    "creation_rejected": u(f'Sevarius hunts the monsters, "he attempts to use Nessie to capture her mate Big Daddy" ({MON4}), but they are not creations or mutants.'),
    "truth_out": n("Angela's parentage was not deliberately hidden; gargoyles raise their young as a clan."),
    "origin_learnt": y(f'Angela learns whose child she is: "Sevarius, who has informed Angela that she is Goliath\'s daughter" ({MON4}).'),
    "blood_tie_tested": y(f'A DNA test shows a kinship: Sevarius "runs DNA tests on her that prove she is the biological daughter of Goliath" ({MON3}).'),
    "project_destroyed": y(f'Sevarius\'s Loch Ness operation is wrecked: "The monster-sub sinks along with every member of the Security Team" ({MON4}).'),
    "maker_falls": n("Sevarius made no creation here, and the texts do not say what becomes of him."),
    "creation_free": u(f'"The Loch Ness Monsters are reunited and set free" ({MON4}), but they are natural creatures, not creations.'),
}, "The main step, a geneticist hunting and capturing natural creatures for genetic study, is not covered because the monsters are neither made nor mutants; the texts are thin (no dialogue, three short summaries).",
    ["origin_learnt", "blood_tie_tested", "project_destroyed"]))

# the theme song order: origin of the clones is backstory
stories.append(story("tt0305011", "Clone High", "Cloney Island", {
    "being_made": y(f'Backstory in the theme song: "* And made amusing genetic copies *" ({CH1}).'),
    "breeding_plan": u(f'The Board had famous people copied to use their strengths for the military, "an elaborate military experiment" ({CHWP}); manufactured people with chosen traits, no line stressed.'),
    "warning_ignored": n("Mr. Butlertron only doubts the documentary; no one objects to the cloning or its use."),
    "creation_used": y(f'The clones are the Board\'s military experiment and are claimed as property: "your collective asses now belong to us." ({CH13}).'),
    "creation_rejected": n("The clones are fought over as property, not hunted or cast out."),
    "truth_out": y(f'Scudworth\'s secret plan for a clone park is found out on his tape: "Scudworth, we\'re going to take the clones away and terminate you... on prom night." ({CH12}).'),
    "origin_learnt": n("The clones know from the start that they are clones."),
    "character_on_trial": n("The clones' likeness to their originals belongs to another storyline; this one is about who controls them."),
    "project_destroyed": u(f'The experiment stops with the freeze, "he freezes his original batch of clones for twenty years" ({CHWP}), but the school goes on later.'),
    "maker_falls": u(f'The Board that ordered the clones is frozen in the flash freezer with them, "Everybody, freeze!" ({CH13}), as an open cliffhanger.'),
    "creation_dies": n("The clones are frozen, not dead."),
    "creation_free": n("The storyline ends with the clones frozen."),
}, "", ["being_made", "creation_used", "truth_out"]))

stories.append(story("tt0305011", "Clone High", "Clonefather", {
    "being_made": y(f'Backstory in the theme song: "* And made amusing genetic copies *" ({CH1}).'),
    "breeding_plan": u(f'The clones were made as copies of chosen famous people, "* Dug up famous guys and ladies *" ({CH1}), but the choice is not about a line or heredity.'),
    "creation_used": n("This storyline is about the clones and their originals, not about anyone exploiting them."),
    "truth_out": n("Joan's 'voices' turn out to be radio, but nothing was deliberately hidden."),
    "origin_learnt": n("The clones know from the start whose copies they are."),
    "character_on_trial": y(f'The clones test whether their originals\' character is in their genes, and fail: "Resolving disputes is in my nature." ({CH9}).'),
    "creation_free": n("Nothing in the storyline frees or accepts the clones as such."),
}, "", ["being_made", "character_on_trial"]))

stories.append(story("tt0305011", "Clone High", "GESH", {
    "being_made": y(f'The rival school\'s students and mascot are engineered: "He was genetically engineered with a zipper!" ({CH6}).'),
    "breeding_plan": u(f'A school of engineered superhumans, "GESH--that\'s Genetically Engineered Superhuman High--" ({CH6}), is manufacture of chosen traits with no stress on heredity.'),
    "creation_loose": y(f'Gandhi releases the engineered mascot: "That\'s why I have to set you free." ({CH6}).'),
    "creation_harms": y(f'Geshy bursts into the game, "causing a technical foul by biting the referee\'s arm off" ({CH6W}).'),
    "creation_used": y(f'Gandhi and Genghis Khan kidnap Geshy and hold him: "Gandhi keeps Geshy in his room, unsure of what to do with him now" ({CH6W}).'),
    "creation_rejected": n("Geshy is kidnapped as a prank revenge on the rival school, thought to be a kid in a costume, not because of what he is."),
    "truth_out": y(f'Joan, disguised as "John Dark", is unmasked at the game: "reveal that he was Joan of Arc all along" ({CH6W}).'),
    "character_on_trial": n("The clone-versus-original talk ('What would the real Joan of Arc have done?') is a passing line; the episode's question is about girls in sport."),
    "creation_free": y(f'Geshy ends free and loved by Gandhi: "Geshie love Ghandi." ({CH6}).'),
}, "", ["being_made", "creation_used", "creation_loose", "creation_free", "creation_harms", "truth_out"]))


def text_of(rel):
    p = ROOT / rel
    if rel.endswith(".gz"):
        return gzip.open(p, "rt", errors="replace").read()
    return p.read_text(errors="replace")


def check(data):
    for s in data:
        assert set(s["moves"]) == set(MOVES), s["story"]
        yes = [m for m, v in s["moves"].items() if v["mark"] == "yes"]
        assert sorted(yes) == sorted(s["order"]) and len(set(s["order"])) == len(s["order"]), (s["story"], yes, s["order"])
        for m, v in s["moves"].items():
            assert v["mark"] in {"yes", "no", "unsure"}
            if v["mark"] == "no":
                continue
            files = re.findall(r"\(((?:cache|works)/[^)]+)\)", v["why"])
            quotes = re.findall(r'"([^"]{6,}?)"\s*(?:\.\.\.\s*"([^"]+)")?\s*\(', v["why"])
            assert files, (s["story"], m)
            assert quotes, (s["story"], m)
            txt = " ".join(text_of(f) for f in files)
            flat = re.sub(r"\s+", " ", txt)
            for q in quotes:
                for part in q:
                    if part:
                        assert re.sub(r"\s+", " ", part) in flat, (s["story"], m, part, files)
    print("ok:", len(data), "stories")


check(stories)
OUT.write_text(json.dumps(stories, ensure_ascii=False, indent=1))
check(json.loads(OUT.read_text()))
