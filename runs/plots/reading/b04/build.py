import gzip, json, re
from pathlib import Path

ROOT = Path("/Users/jose/analyses/film_and_genetics")
MOVES = ["being_made","being_altered","self_experiment","germ_made","breeding_plan","for_loved_one",
 "warning_ignored","creation_loose","germ_loose","creation_harms","turns_on_maker","creation_used",
 "creation_rejected","truth_out","origin_learnt","blood_tie_tested","character_on_trial",
 "inherited_illness","cure_sought","project_destroyed","maker_falls","creation_dies","creation_free"]
checks = []

def q(mark, why, quote, f):
    checks.append((quote, f))
    return {"mark": mark, "why": f'{why}: "{quote}" ({f})'}

def no(why):
    return {"mark": "no", "why": why}

G = "works/dossiers/episodes/tt0709248.md"; GD = "works/sources/tt0709248/dialogue/opus_en.txt"
T = "works/dossiers/episodes/tt0855631.md"; TD = "works/sources/tt0855631/dialogue/opus_en.txt"
S = "works/dossiers/episodes/tt1036452.md"; SE = "works/sources/tt1036452/enrich_1.txt"; SD = "cache/opus/texts/tt1036452.txt.gz"
L = "works/dossiers/episodes/tt1252200.md"; LD = "cache/opus/texts/tt1252200.txt.gz"
N5 = "works/dossiers/episodes/tt15035692.md"; N7 = "works/dossiers/episodes/tt15035696.md"
N8 = "works/dossiers/episodes/tt15035700.md"; N9 = "works/dossiers/episodes/tt15035702.md"
N10 = "works/dossiers/episodes/tt15035704.md"; NE = "works/dossiers/tt14444722.enrichment.md"

stories = []

gift = {
 "being_made": no("The Wraith arose by accident from the Iratus bug taking in human DNA, and nobody makes a new being in the storyline."),
 "being_altered": q("yes","A Wraith scientist experimented on Teyla's ancestors, giving them Wraith DNA","The Wraith were conducting experiments on your ancestors.",G),
 "self_experiment": no("No one changes their own biology."),
 "germ_made": no("No germ in the story."),
 "breeding_plan": q("yes","The scientist released his subjects so that interbreeding would dilute the trait in the population","it seems he thought that interbreeding with normal humans might dilute the effect.",GD),
 "for_loved_one": no("The experiments aimed at a better food source, not at a loved one."),
 "warning_ignored": q("yes","The scientist worked against the other Wraith's wishes, in secret","he was doing it against the wishes of the other Wraith, which is why he was doing it in secret.",GD),
 "creation_loose": q("yes","The altered subjects were let back into the general population","why let them back in the general population, then?",GD),
 "germ_loose": no("No germ."),
 "creation_harms": q("yes","The returned subjects became violent, and Teyla, taken over by a Wraith, wounds Beckett","Some became violent, even murderous.",GD),
 "turns_on_maker": no("The subjects never turn on the Wraith scientist; Teyla's attack is on Beckett, not the maker's people."),
 "creation_used": q("yes","The ancestors were test subjects, and Teyla is then used to tap the Wraith network","According to the notes, all the test subjects who were given the Wraith DNA, they had the ability.",GD),
 "creation_rejected": q("yes","The villagers massacred the returned subjects and cast out the survivors","The rest were ostracized, sent away.",GD),
 "truth_out": q("yes","Teyla's father had kept the story of her lineage from her; Charin reveals it","Your father asked me not to tell you.",GD),
 "origin_learnt": q("yes","Teyla learns she carries Wraith DNA from the experiments","You have some Wraith DNA in your genetic makeup.",G),
 "blood_tie_tested": no("Her descent from the taken is told by Charin; the DNA finding shows origin, not a hidden kinship."),
 "character_on_trial": q("unsure","Teyla fears she will be distrusted for her Wraith DNA and Bates suspects her, but the suspicion rests on the mental link more than on her blood","chances are it was Teyla who gave away the location of our alpha site to the Wraith.",GD),
 "inherited_illness": no("The inherited 'gift' is an ability, not a disease."),
 "cure_sought": no("No one tries to heal anything by genetic means."),
 "project_destroyed": q("yes","The Wraith scientist abandoned the experiments","The Wraith scientist couldn't find a way around it, so eventually he gave up.",GD),
 "maker_falls": no("The fate of the Wraith scientist is not told in the episode's texts."),
 "creation_dies": q("yes","Most of the subjects were killed by the villagers and the Wraith wiped out the planet","When the other Wraith did find out what he had done, they wiped out all the people on the planet",GD),
 "creation_free": q("unsure","Teyla stays on the team and Weir defends her, but no clear acceptance closes the episode","while defending her to Bates",G),
}
stories.append(("tt0374455","Stargate Atlantis","The Gift",gift,"",
 ["being_altered","warning_ignored","creation_used","project_destroyed","breeding_plan","creation_loose","creation_harms","creation_rejected","creation_dies","truth_out","origin_learnt"]))

tao = {
 "being_made": no("No new being is made."),
 "being_altered": q("unsure","McKay is changed by accident when he powers up the device; past Ancient subjects were changed but it is not said by whom","all the Ancients that experimented with that device, they either... ascended or died.",TD),
 "self_experiment": q("unsure","The Ancients may have used the device on themselves, but the text does not say who the subjects were; McKay did not mean to change himself","all the Ancients that experimented with that device, they either... ascended or died.",TD),
 "germ_made": no("No germ."),
 "breeding_plan": no("No plan about heredity."),
 "for_loved_one": no("The change is accidental, not for a loved one."),
 "warning_ignored": no("Beckett's caution is about letting McKay out, not about going on with genetic work."),
 "creation_loose": no("McKay is cleared for duty, not escaping or released as a creation."),
 "germ_loose": no("No germ."),
 "creation_harms": no("McKay harms no one; he heals Zelenka and Ronon."),
 "turns_on_maker": no("No maker in the story."),
 "creation_used": q("unsure","McKay is tested and kept under watch, at his own request, but not exploited","Bloodwork, MRI's, X-Rays, the lot.",TD),
 "creation_rejected": no("He is never cast out."),
 "truth_out": no("Nothing is deliberately hidden."),
 "origin_learnt": q("yes","McKay learns the device has changed his DNA and will kill him","It's set in motion a series of genetic mutations that will result in my death if I don't ascend?",TD),
 "blood_tie_tested": no("No kinship question."),
 "character_on_trial": q("unsure","The story plays with whether the DNA change alters who McKay is, without settling it","I'm still me!",TD),
 "inherited_illness": no("Not an inherited disease."),
 "cure_sought": q("yes","They reverse the change with the device and his stored DNA","They put him back in the machine with his original DNA as a reference",T),
 "project_destroyed": q("yes","Weir forbids further use of the device","Weir, who read that the device's effects were wildly unpredictable, forbids its use",T),
 "maker_falls": no("No maker acts in the story."),
 "creation_dies": q("unsure","McKay survives, but earlier subjects of the device died","they either... ascended or died.",TD),
 "creation_free": q("unsure","McKay ends restored and among friends, but his change is undone rather than accepted","Weir telling him they all love him",T),
}
stories.append(("tt0374455","Stargate Atlantis","Tao of Rodney",tao,"",["origin_learnt","cure_sought","project_destroyed"]))

spoils = {
 "being_made": q("yes","The facility clones Wraith warriors from a queen's material","They've started to clone the warriors.",SD),
 "being_altered": no("No existing being is altered."),
 "self_experiment": no("No one changes themselves."),
 "germ_made": no("No germ."),
 "breeding_plan": q("unsure","The Wraith choose a flawless batch as the template to clone, a choice of traits for manufactured warriors without stress on a line","We now have a suitable genetic template with which to proceed to the next phase.",SD),
 "for_loved_one": no("The army is for war, not a loved one."),
 "warning_ignored": no("No one warns about the cloning before it goes ahead; the team stop it."),
 "creation_loose": no("No clone escapes or is released."),
 "germ_loose": no("No germ."),
 "creation_harms": q("yes","The cloned army won the Wraith war against the Ancients (backstory)","That's why it was key to their victory over the Ancients.",SD),
 "turns_on_maker": no("The clones do not turn on the queen or the facility."),
 "creation_used": q("unsure","Teyla, whose gift comes from her Wraith DNA, is used to fly the hive and control the Queen, but she is a creation of another storyline","in order to get the information, they are to use a pregnant Teyla Emmagan",SE),
 "creation_rejected": no("No clone is hunted or cast out."),
 "truth_out": q("yes","The top-secret Wraith outpost is found by accident","activates the co-ordinates to a top-secret Wraith outpost",SE),
 "origin_learnt": no("No character learns their own origin."),
 "blood_tie_tested": no("No kinship test."),
 "character_on_trial": no("Not raised."),
 "inherited_illness": no("No inherited disease."),
 "cure_sought": no("No cure sought."),
 "project_destroyed": q("yes","Teyla crashes the hive into the cloning facility","sets it on a course that crashes it into the facility, destroying both",S),
 "maker_falls": q("yes","Sheppard kills the Queen who supplies the cloned warriors","Sheppard shoots and kills the Queen",SE),
 "creation_dies": q("unsure","The facility is destroyed just after cloning starts, but the deaths of clones are not stated","wait for the Hive Ship to crash into the facility, destroying it.",SE),
 "creation_free": no("No clone ends free."),
}
stories.append(("tt0374455","Stargate Atlantis","Spoils of War",spoils,"",["being_made","creation_harms","truth_out","maker_falls","project_destroyed"]))

tribe = {
 "being_made": q("yes","The Asgard reproduce themselves by cloning","Because we are clones as well,",LD),
 "being_altered": q("unsure","They have done research on humans, but what it changed is not said","Research on humans",L),
 "self_experiment": no("Their own bodies are not shown being changed."),
 "germ_made": no("No germ."),
 "breeding_plan": no("No plan about who is born."),
 "for_loved_one": no("The research is for their race's survival, not a loved one."),
 "warning_ignored": q("yes","The Asgard Council opposed experimenting on humans; this faction went to Pegasus to go on without interference","To conduct our research without interference,",LD),
 "creation_loose": no("No escape or release."),
 "germ_loose": no("No germ."),
 "creation_harms": q("yes","The Asgard clones kidnap Jackson and McKay and run a device that kills humans across the galaxy","they must destroy the Wraith to survive, whatever the cost to humans",L),
 "turns_on_maker": no("The clones are their own makers; no attack on a maker."),
 "creation_used": no("The clones are not held or exploited."),
 "creation_rejected": no("They are attacked only after the harm, to stop the device."),
 "truth_out": q("unsure","The aliens in suits turn out to be Asgard, but the suits are for a toxic planet, not clearly to hide them","the suit opens and an Asgard steps out",L),
 "origin_learnt": no("No one learns their own origin."),
 "blood_tie_tested": no("No kinship test."),
 "character_on_trial": no("Not raised."),
 "inherited_illness": q("yes","Genetic degradation passes down generations of copies","And they suffered irreversible genetic degradation as a result.",LD),
 "cure_sought": q("yes","They research on humans to halt their degradation","We made significant progress.",LD),
 "project_destroyed": no("The outpost destroyed holds the Attero device, not their genetic research."),
 "maker_falls": no("The makers are the clones themselves, and one ship escapes."),
 "creation_dies": q("yes","The Asgard of the Milky Way, also clones, are dead of the degradation","Jackson tells it that the Asgard he knew are dead",L),
 "creation_free": q("yes","One Asgard ship escapes at the end","one Asgard ship escapes",L),
}
stories.append(("tt0374455","Stargate Atlantis","The Lost Tribe",tribe,"",
 ["being_made","inherited_illness","warning_ignored","cure_sought","creation_dies","creation_harms","creation_free"]))

ge = {
 "being_made": q("yes","Hajime's lab genome-edited the embryo GE10.6, later born as Anna","He discovered the gene that impairs brain function, and was able to pinpoint it and successfully edit the genome.",N8),
 "being_altered": no("No existing person is genetically changed; Anna's injection is an examination."),
 "self_experiment": no("No one changes themselves."),
 "germ_made": no("No germ."),
 "breeding_plan": q("yes","Yamato wants more edited embryos to breed a superior race and sell genius children","This research is for me to create the superior human race, for many generations to come.",N9),
 "for_loved_one": no("The embryo was made for research, and no one is replaced or saved by it."),
 "warning_ignored": q("yes","Hajime forbade implantation; Yamato stole the embryo and implanted it","You can't just design and bring to life an offspring at your own will, I won't stand for that.",N8),
 "creation_loose": q("yes","Meiko, carrying the edited baby, escaped the Kan facility","escaped from a research facility where she had been held",NE),
 "germ_loose": no("No germ."),
 "creation_harms": no("Anna harms no one."),
 "turns_on_maker": no("Anna never attacks her makers."),
 "creation_used": q("yes","The Kan Lab holds and examines Anna as a sample","as long as her cells are alive, we don't care if she's conscious.",N9),
 "creation_rejected": q("unsure","Yamato tells Anna to die and drains her room's oxygen, but because she refuses to help, not for what she is","Please die.",N10),
 "truth_out": q("yes","Anna's hidden origin is revealed by Yamato","You were created by us and professor Tachibana, as the world's first... genome-edited baby!",N7),
 "origin_learnt": q("yes","Anna learns she is the edited baby and who her mothers are","Your mother was Kanda Mizuho, who donated an egg to the research, and your surrogate mother was Mima Meiko.",N8),
 "blood_tie_tested": q("yes","Tomomi deduces that Anna is Tachibana's daughter from Kazama's slip, and the team deduce Tomomi is Kan Yoko's daughter","Tomomi says she learned Anna was Tachibana's daughter on Anna's birthday, when Kazama let slip",N9),
 "character_on_trial": q("yes","The story asks whether Anna's genius comes from the edit and answers that how she was born does not matter","a limiter to the brain could be disconnected, and brought about the ability to create a child with genius brains.",N9),
 "inherited_illness": q("yes","HSCM passes from Kan Yoko to Tomomi","My dad was researching an incurable, hereditary disease. And your mother... had that disease.",N9),
 "cure_sought": q("yes","Hajime's editing aimed at curing a hereditary disease, and Tomomi seeks his data for her HSCM","We must remember this research is to find a cure for a currently incurable disease.",N8),
 "project_destroyed": q("yes","After the theft Hajime's laboratory was closed","Hajime made the theft public, took the blame, and the lab closed",N8),
 "maker_falls": q("yes","Yamato kills Hajime and himself","injects Hajime and himself with pentobarbital",N10),
 "creation_dies": no("Anna survives."),
 "creation_free": q("yes","Anna is freed and stays with Nemesis","and stays with Nemesis",NE),
}
stories.append(("tt14444722","Nemesis","GE10.6",ge,"",
 ["inherited_illness","cure_sought","being_made","warning_ignored","breeding_plan","project_destroyed","creation_loose","blood_tie_tested","truth_out","origin_learnt","creation_used","character_on_trial","maker_falls","creation_free"]))

salmon = {
 "being_made": q("yes","Kazuo genome-edits salmon eggs to produce new fish","With just these fertilized genome-edited eggs, we can produce much fatter fish in and a shorter time than we do now.",N5),
 "being_altered": no("No existing animal or person is altered."),
 "self_experiment": no("No."),
 "germ_made": no("No germ."),
 "breeding_plan": q("yes","Kazuo edits eggs to improve the breed","genome editing for selective breeding",N5),
 "for_loved_one": no("For production, not a loved one."),
 "warning_ignored": q("yes","His father objected and he kept on secretly","Recreating life all for your own sake, what are you thinking!?",N5),
 "creation_loose": no("No fish escape or are released."),
 "germ_loose": no("No germ."),
 "creation_harms": no("The fish harm no one."),
 "turns_on_maker": no("No."),
 "creation_used": no("The fish are only made for a purpose; nothing is done to them in the story."),
 "creation_rejected": no("No."),
 "truth_out": q("yes","Kazuo hid the research, and Kazama exposes it","If we don't say anything, it'll just look like we're breeding the best fish.",N5),
 "origin_learnt": no("No."),
 "blood_tie_tested": no("No."),
 "character_on_trial": no("Not raised."),
 "inherited_illness": no("No."),
 "cure_sought": no("No."),
 "project_destroyed": no("What becomes of the research is not told."),
 "maker_falls": q("yes","Kazuo is exposed as the killer","and Kazama names Kazuo",N5),
 "creation_dies": no("Not told."),
 "creation_free": no("No."),
}
stories.append(("tt14444722","Nemesis","Salmon",salmon,
 "The maker kills his blackmailing uncle and tries to kill the detectives to keep the genetic work hidden, which no move covers.",
 ["breeding_plan","being_made","warning_ignored","truth_out","maker_falls"]))

out = []
for iid, title, story, moves, missing, order in stories:
    assert list(moves) == MOVES, story
    yes = [m for m in MOVES if moves[m]["mark"] == "yes"]
    assert sorted(yes) == sorted(order) and len(order) == len(set(order)), (story, set(yes) ^ set(order))
    out.append({"imdb_id": iid, "title": title, "story": story, "moves": moves, "missing_plot": missing, "order": order})

def text(f):
    p = ROOT / f
    return gzip.open(p, "rt", errors="replace").read() if f.endswith(".gz") else p.read_text()
norm = lambda s: re.sub(r"\s+", " ", s)
bad = [(qq, f) for qq, f in checks if norm(qq) not in norm(text(f))]
print("missing quotes:", bad)
src = json.loads((ROOT / "runs/plots/reading/stories.json").read_text())
want = {(s["imdb_id"], s["title"], s["story"]) for s in src if s.get("batch") == "b04"}
assert want == {(o["imdb_id"], o["title"], o["story"]) for o in out}
Path(ROOT / "runs/plots/reading/b04/marks.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
json.loads((ROOT / "runs/plots/reading/b04/marks.json").read_text())
print("ok", len(out))
