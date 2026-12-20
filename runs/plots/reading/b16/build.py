"""Build and check marks.json for batch b16."""
import gzip, json, re
from pathlib import Path

ROOT = Path("/Users/jose/analyses/film_and_genetics")
OUT = ROOT / "runs/plots/reading/b16/marks.json"
MOVES = ["being_made","being_altered","self_experiment","germ_made","breeding_plan","for_loved_one",
 "warning_ignored","creation_loose","germ_loose","creation_harms","turns_on_maker","creation_used",
 "creation_rejected","truth_out","origin_learnt","blood_tie_tested","character_on_trial",
 "inherited_illness","cure_sought","project_destroyed","maker_falls","creation_dies","creation_free"]

def read(f):
    p = ROOT / f
    t = gzip.open(p, "rt", encoding="utf-8").read() if f.endswith(".gz") else p.read_text(encoding="utf-8")
    return re.sub(r"\s+", " ", t)

def m(mark, text, *quotes):
    """quotes: (quote, file) pairs."""
    if quotes:
        q = "; ".join(f'"{a}" ({b})' for a, b in quotes)
        why = f"{text}: {q}."
    else:
        why = text
    return {"mark": mark, "why": why, "_q": list(quotes)}

def story(sid, title, st, marks, order, missing=""):
    for k in marks: assert k in MOVES, k
    full = {k: marks.get(k, m("no", "Not in the texts.")) for k in MOVES}
    return {"imdb_id": sid, "title": title, "story": st, "moves": full, "missing_plot": missing, "order": order}

S = []
# Karate-Robo Zaborgar
C = "cache/opus/texts/tt1645048.txt.gz"; J = "works/sources/tt1645048/wikipedia_ja.txt"
S.append(story("tt1645048","Karate-Robo Zaborgar","not_applicable",{
 "being_made": m("yes","Dr. Daimon builds Zaborgar with his dead son's DNA and Akunomiya makes Miss Borg from a dead woman's DNA",("You were made from the DNA of a dead woman dumped by a man.",C),("It employs your brothel's DNA as a locomotive.",C)),
 "being_altered": m("unsure","Akunomiya turned dead people into cyborgs, which may be an alteration of existing persons rather than a making",("why it is I revived all of you and made you into... cyborgs.",C)),
 "self_experiment": m("no","Nobody changes their own body; Dr. Daimon refuses the conversion surgery."),
 "germ_made": m("no","No germ in the film."),
 "breeding_plan": m("unsure","Sigma picks the DNA of powerful people and a genius for its giant robot by quality, but heredity of a line is not stressed",("Then, go out and get better DNA.",C)),
 "for_loved_one": m("yes","The boy demands his dead twin back and the father builds Zaborgar with that twin's DNA so the two are brothers",("If you love research so much, why don't you bring my dead brother back!",C),("You could say that the two of you are brothers.",C)),
 "warning_ignored": m("no","No one warns about the DNA work."),
 "creation_loose": m("yes","The cyborg girl Akiko escapes from Sigma",("Don't let her get away!",C),("Σを脱走した美少女サイボーグ",J)),
 "germ_loose": m("no","No germ."),
 "creation_harms": m("yes","Sigma's cyborgs attack politicians to take their DNA and Akiko, as the giant robot, devastates Tokyo",("Suck out his DNA!",C),("Akiko's started destroying Japan.",C)),
 "turns_on_maker": m("yes","Zaborgar, rebuilt by Sigma, attacks Daimon, the son of its maker; Akiko also attacks her father",("Zaborgar listens only to me... as it seems you betrayed him in the past.",C),("No kicks!",C)),
 "creation_used": m("yes","Akiko was raised in Sigma's lab and is used as the nervous system of the giant robot",("I was raised in the laboratory of Castle Sigma.",C),("She's perfect for the nervous system of the Jumbo Mecha.",C)),
 "creation_rejected": m("unsure","Akunomiya, who calls Miss Borg a failure, punishes her for faltering, but she had already attacked people for Sigma",("I'll awaken your deepest trauma.",C)),
 "truth_out": m("yes","Akitsuki's hidden birth, as Daimon's son raised by Akunomiya, is revealed",("You are the son of Yutaka Daimon.",C)),
 "origin_learnt": m("yes","Akitsuki learns he was made from Daimon's DNA and is his son",("You consist only of father's DNA.",C)),
 "blood_tie_tested": m("no","Akitsuki is told and asks for evidence, but no test or deduction is shown."),
 "character_on_trial": m("unsure","The son rejects his blood yet repeats his father's words, which loosely raises whether conduct comes from blood",("I don't care if your blood runs through me.",C),("This is just what my father said to me as well.",C)),
 "inherited_illness": m("no","Daimon's diabetes is blamed on cream puffs; the twin's death is not called inherited."),
 "cure_sought": m("unsure","At the end Akiko loses her cyborg DNA and becomes human, an undoing of her change though not clearly a healing attempt",("After this explosion, you'll lose your cyborg DNA... and will return to the world wholly human.",C)),
 "project_destroyed": m("yes","The giant robot built from harvested DNA is blown up from inside",("You're in the brain of Jumbo Mecha.",C),("After this explosion",C)),
 "maker_falls": m("yes","Dr. Daimon, Zaborgar's maker, is killed by Sigma",("My father was mercilessly killed.",C)),
 "creation_dies": m("yes","Miss Borg is lost at the end of part 1 and only her bike remains",("All that's left of a vile female cyborg.",C),("第1部のラストでザボーガーとミスボーグを失い",J)),
 "creation_free": m("yes","Akiko becomes wholly human and leaves on a journey",("and will return to the world wholly human.",C),("We'll set out on a joumey.",C)),
},["being_made","for_loved_one","maker_falls","creation_harms","creation_dies","creation_used","creation_loose","turns_on_maker","truth_out","origin_learnt","project_destroyed","creation_free"]))

# Universal Soldier: Day of Reckoning
W = "works/sources/tt1659343/wikipedia_en.txt"
S.append(story("tt1659343","Universal Soldier: Day of Reckoning","not_applicable",{
 "being_made": m("yes","John and Magnus are lab-made UniSols",("he had been synthetically created a few weeks earlier",W),("a cloned Next Generation UniSol",W)),
 "being_altered": m("unsure","A serum frees a UniSol from government control, a biological change of a creation, though it is close to a drug",("injects him with a serum that frees him from government control",W)),
 "breeding_plan": m("no","Soldiers are manufactured; no heredity or line is at stake."),
 "creation_loose": m("yes","UniSols are freed from government control and join the separatists",("frees him from government control",W)),
 "creation_harms": m("yes","Magnus slaughters the people at a brothel",("he slaughters the female employees and most of the male patrons",W)),
 "turns_on_maker": m("yes","John kills Gorman, the agent of the UniSol programme",("John shoots Agent Gorman dead",W)),
 "creation_used": m("yes","Gorman sends John, unaware, as a weapon against Deveraux",("he had purposefully put an unaware John on Deveraux's trail",W)),
 "creation_rejected": m("yes","The government hunts the wayward UniSols as a class, by sleeper agents and clones",("the government will not stop sending John clones until he is dead",W)),
 "truth_out": m("yes","Dr. Su reveals that John's family memories are implanted",("his family is nothing more than an implanted memory",W)),
 "origin_learnt": m("yes","John learns he was synthetically created",("Dr. Su reveals to John he had been synthetically created a few weeks earlier",W)),
 "blood_tie_tested": m("no","The duplicate John is met, not tested."),
 "character_on_trial": m("no","Conduct is put down to implanted memories, not genes or blood."),
 "cure_sought": m("no","Su's surgery on John's memories is not a genetic cure."),
 "project_destroyed": m("no","The cloning goes on; John ends by making clones himself."),
 "maker_falls": m("yes","Gorman, who serves the UniSol programme, is shot dead",("Gorman admits to his involvement with the UniSol program",W),("John shoots Agent Gorman dead",W)),
 "creation_dies": m("yes","John kills Magnus and the duplicate John",("enable John to finally kill Magnus",W)),
 "creation_free": m("yes","John ends free, leading the separatist UniSols",("John has completed the cloning process and taken over the separatist group",W)),
},["being_made","creation_loose","creation_used","creation_harms","creation_rejected","creation_dies","truth_out","origin_learnt","turns_on_maker","maker_falls","creation_free"]))

# Another World
A = "cache/opus/texts/tt1920846.txt.gz"
S.append(story("tt1920846","Another World","not_applicable",{
 "germ_made": m("yes","A survivor confesses he devised the biological weapons experiment",("I have come up with the idea for the experiment, for Christs sake!",A)),
 "germ_loose": m("yes","The weapon got out of hand and turned most people into the infected",("Yes it got out of hand.",A)),
 "being_altered": m("unsure","The programme used research subjects at a hospital, perhaps infected on purpose, but the texts do not say so",("I hoped there would be research subjects there.",A)),
 "warning_ignored": m("unsure","The superiors would not have approved, and he forged signatures to push it through, an overcome objection rather than an explicit warning",("The head hunches never would have approved it if someone like me hadn't been pulling the strings.",A)),
 "creation_harms": m("no","The infected attack people, but they were made by accident, not on purpose, so they are not clearly creations."),
 "cure_sought": m("yes","An infected man demands a cure at gunpoint",("I want a cure.",A)),
 "truth_out": m("yes","A survivor hid that it was a weapons experiment and it comes out",("This entire time you knew and you didn't tell us?",A)),
 "maker_falls": m("yes","The man who devised the experiment is infected and dying",("I contracted it, too.",A),("I'm dead.",A)),
 "project_destroyed": m("no","The programme's end is not shown."),
},["germ_made","germ_loose","cure_sought","truth_out","maker_falls"]))

# Flashpoint
F = "cache/opus/texts/tt2063243.txt.gz"
S.append(story("tt2063243",'Flashpoint "Priority of Life"',"not_applicable",{
 "germ_made": m("yes","The lab holds an anthrax strain weaponized during the Cold War",("It's a strain of anthrax, refined and weaponized during the cold war.",F)),
 "germ_loose": m("yes","A shot breaks the refrigeration unit and the spores become airborne where Jules lies wounded",("We got a major spill.",F),("The pathogen meter's 900 and rising.",F)),
 "warning_ignored": m("unsure","The safety team found squalene in a vaccine batch and Rose shipped it anyway; it is the vaccine, not the germ, that is warned about",("They found irregularities in the tank cleaning system...",F)),
 "truth_out": m("yes","Rose's cover-up of the tainted vaccine is overheard and revealed",("She admitted to the cover-up.",F)),
 "inherited_illness": m("no","Rose asks if Xavier's ALS is hereditary and he says there is no case in his family."),
 "cure_sought": m("unsure","The police ask about treatment and get Jules through decontamination and to hospital, but no treatment against the anthrax is shown",("Okay, under that threshold, is it treatable?",F)),
 "maker_falls": m("no","Those who weaponized the anthrax are not in the story; Rose made the vaccine, not the germ."),
 "project_destroyed": m("no","The lab is not closed in the episode."),
},["germ_made","germ_loose","truth_out"],
 "The main plot step, a company that covers up a tainted vaccine that made a worker ill and his hostage-taking to prove it, is covered by no move except the reveal (truth_out)."))

# Guilty Crown, Lost Christmas
G = "works/sources/tt8600112/enrich_1.txt"
S.append(story("tt2122656","Guilty Crown","Lost Christmas",{
 "being_altered": m("yes","Scrooge's body was remodelled by genetic manipulation in a research facility",("His body was remodeled by genetic manipulations",G)),
 "creation_used": m("yes","Scrooge was confined as an experimental subject",("confined as an experimental subject",G)),
 "creation_loose": m("yes","Scrooge escapes the facility, with Carol",("Scrooge escapes from a research facility",G)),
 "creation_rejected": m("yes","Pursuers hunt the two escaped subjects",("When three psychic chasers hunt down the two",G)),
 "creation_harms": m("unsure","Scrooge kills his pursuers, which may only be self-defence against villains",("he uses his psychic power to kill the chasers",G)),
 "turns_on_maker": m("unsure","The chasers may be the facility's people, but the texts do not say who sends them",("he uses his psychic power to kill the chasers",G)),
 "creation_free": m("no","The sources give no ending for the OVA."),
 "creation_dies": m("no","The sources give no ending for the OVA."),
 "maker_falls": m("no","The facility's people are not described."),
},["being_altered","creation_used","creation_loose","creation_rejected"]))

# The Red Virgin
R = "works/sources/tt27599713/dialogue/opensubtitles_en.txt"; RW = "works/sources/tt27599713/wikipedia_en.txt"
S.append(story("tt27599713","The Red Virgin","not_applicable",{
 "being_made": m("yes","Aurora conceives Hildegart on purpose as a eugenic child",("That is why I decided to conceive a child myself that would be",R),("A eugenic girl, the first free woman.",R)),
 "breeding_plan": m("yes","Aurora chooses the father and conceives the child under a eugenic plan",("As a physiological contributor, I looked for someone",R),("but as part of a perfectly-designed plan.",R)),
 "warning_ignored": m("no","Only Hildegart herself resists the project, which does not count."),
 "creation_loose": m("no","Hildegart gets tickets to London but is killed before she leaves."),
 "turns_on_maker": m("no","Hildegart defies her mother but does not harm her."),
 "creation_used": m("yes","Aurora shuts Hildegart in the house to keep her to the project",("I completely forbid you from leaving this house.",R)),
 "creation_rejected": m("yes","Aurora kills her daughter, who had harmed no one, as a flawed work",("Who, after noticing the slightest imperfection, destroys it.",R)),
 "truth_out": m("yes","Hildegart finds out that Aurora blackmailed the maid into framing Abel",("It is eventually revealed to Hildegart that Aurora had blackmailed Macarena into framing Abel",RW)),
 "origin_learnt": m("unsure","Hildegart is told she was conceived for a purpose, but she seems always to have known",("You were conceived to change the world.",R)),
 "character_on_trial": m("no","The film sets her conduct against her upbringing and her mother's control, not against her heredity."),
 "project_destroyed": m("yes","Aurora ends the project by killing its product",("The Hildegart project had failed.",R)),
 "maker_falls": m("unsure","The closing monologue suggests Aurora is being judged, but her fate is not shown",("you cannot simply analyze the case of the mother of the human statue.",R)),
 "creation_dies": m("yes","Hildegart is shot dead by her mother",("Hildegart Rodríguez Carballeira died on June 9th, 1933, at the age of 18.",R)),
 "creation_free": m("no","She declares herself free but is killed that night."),
},["breeding_plan","being_made","creation_used","truth_out","creation_rejected","creation_dies","project_destroyed"]))

# checks
stories = json.loads((ROOT/"runs/plots/reading/stories.json").read_text())
mine = [s for s in stories if s.get("batch") == "b16"]
assert len(mine) == len(S)
for want, got in zip(mine, S):
    for k in ("imdb_id","title","story"): assert want[k] == got[k], (want[k], got[k])
    assert list(got["moves"]) == MOVES
    yes = [k for k,v in got["moves"].items() if v["mark"]=="yes"]
    assert sorted(yes) == sorted(got["order"]) and len(set(got["order"]))==len(got["order"]), (got["title"], yes, got["order"])
    for k, v in got["moves"].items():
        assert v["mark"] in ("yes","no","unsure")
        if v["mark"] != "no": assert v["_q"], (got["title"], k)
        for q, f in v.pop("_q"):
            assert re.sub(r"\s+"," ",q) in read(f), (got["title"], k, q, f)
OUT.write_text(json.dumps(S, ensure_ascii=False, indent=1))
json.loads(OUT.read_text())
print("ok", len(S))
