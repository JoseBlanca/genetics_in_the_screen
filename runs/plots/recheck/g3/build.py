import json
B = "/Users/jose/analyses/film_and_genetics/"
stories = [s for s in json.load(open(B + "runs/plots/recheck/stories.json")) if s["group"] == "g3"]
F = ["creation_used", "creation_rejected", "creation_free", "persecuted_for_genes"]

def m(mark, why):
    return {"mark": mark, "why": why}

N = "no"
new = {}
# (imdb, story): (born_different, {move: mark}, order or None to derive by replacement)
new[("tt6045840", "Inheritance")] = (["Jennifer Pierce", "Anissa Pierce (born with the meta-gene inherited from their father; nobody altered them)"], {
 "creation_used": m("yes", "Gravedigger, whose dormant meta-gene the Army activated, was an experimental subject and Lynn takes his blood for the serum: \"can supercharge serum production\" (works/dossiers/tt6045840.enrichment.md)"),
 "creation_rejected": m(N, "Gravedigger, Jefferson and Brandon, the altered ones, are not hunted or cast out for what they are in this storyline."),
 "creation_free": m("yes", "Gravedigger survives the Pit and slips out of the hearing, and Jefferson testifies openly as a meta: \"Gravedigger, who survived the Pit's explosion, watches from the audience and slips out\" (works/dossiers/episodes/tt11725716.md)"),
 "persecuted_for_genes": m(N, "The daughters' inherited gene is tested by their own mother at their wish and Jace only imagines studying a family of metas; no one locks them up or hunts them for it in this storyline."),
}, None)
new[("tt0204993", "Tinga")] = (["Case (Tinga's son, born with inherited X5 traits)"], {
 "creation_used": m("yes", "Madame X holds Tinga in a tank for an experiment and orders Max's organs harvested: \"Madame X orders her other organs harvested\" (works/dossiers/episodes/tt0554558.md)"),
 "creation_rejected": m("yes", "The escaped X5s are hunted and taken back one by one: \"how the X5s are being recaptured one by one\" (works/dossiers/episodes/tt0554580.md)"),
 "creation_free": m("yes", "Krit and Syl, escaped X5s, come back safe from the raid on Manticore: \"Krit and Syl return safely\" (works/dossiers/episodes/tt0554558.md)"),
 "persecuted_for_genes": m("yes", "Lydecker tests Case for the X5 traits he was born with, infects him with nanomachines and his men try to seize him: \"Tinga has passed on at least some of her genetically engineered abilities\" (works/dossiers/episodes/tt0554580.md)"),
}, ("insert", "persecuted_for_genes", "creation_used"))
new[("tt0374455", "Michael's hybrids")] = (["Teyla", "Torren (born with Wraith DNA inherited from Teyla)", "Kanaan before his conversion"], {
 "creation_used": m("yes", "The Beckett clone is forced to work for Michael and the converted hybrids serve as his soldiers: \"Beckett refused until Michael killed a young woman in front of him\" (works/dossiers/episodes/tt1173420.md)"),
 "creation_rejected": m("yes", "Michael, made by the retrovirus, was cast out by the Wraith for the human in him: \"They sensed the Human in me.\" (works/dossiers/episodes/tt0937136.md)"),
 "creation_free": m("yes", "Keller reverts the hybrids, Kanaan among them, to human form and they go free: \"Keller for reverting the human-Wraith hybrids, including Kanaan, to human form\" (works/dossiers/episodes/tt1252209.md)"),
 "persecuted_for_genes": m("yes", "Michael abducts and holds the pregnant Teyla, born with Wraith DNA, for her \"genetically unique\" son, and later collects the boy's DNA to clone him: \"I need this child\" (works/dossiers/episodes/tt1173420.md)"),
}, ("insert", "persecuted_for_genes", "truth_out"))
new[("tt0374455", "Spoils of War")] = (["Teyla (born with Wraith DNA)"], {
 "creation_used": m(N, "No cloned warrior is held or exploited; Teyla, who is used to fly the hive, is born with her Wraith DNA, not a creation, and helps her own team willingly."),
 "creation_rejected": m(N, "No clone is hunted or cast out."),
 "creation_free": m(N, "No clone ends free; the facility is destroyed just after cloning starts."),
 "persecuted_for_genes": m(N, "Teyla's Wraith gift is put to use by her own team on a mission she joins; no one locks her up or hunts her for it."),
}, None)
new[("tt0813715", "The formula")] = (["people born with abilities: Sylar (Gabriel Gray), Peter, Claire, Maya, Meredith, Flint, Knox, Elle, Arthur, Angela"], {
 "creation_used": m("yes", "Mohinder straps down and experiments on Tracy and Nathan, whose abilities Zimmerman engineered: \"So you knock us out? / You experiment on us?\" (works/dossiers/episodes/tt1185917.md)"),
 "creation_rejected": m("unsure", "Flint and Knox wreck the lab so others will not get powers and Knox kills the injected Marine Scott, but in a fight over the formula: \"we ain't so special no more\" (works/dossiers/episodes/tt1054834.md)"),
 "creation_free": m("yes", "Ando, made special by the formula, ends free using his new power: \"his touch magnifies Matt's telepathy\" (works/dossiers/episodes/tt1054834.md)"),
 "persecuted_for_genes": m("yes", "In backstory the Company spies on and stages tests of Gabriel's rare born ability, and in the present Mohinder holds Maya cocooned in his lab as a subject: \"So we've got to get the whale to sing.\" (works/dossiers/episodes/tt1185918.md)"),
}, ("insert", "persecuted_for_genes", "creation_dies"))
new[("tt0866432", "The Amazing Howie")] = (["Howie (a natural genetic mutation)", "the Neuros as a class"], {
 "creation_used": m(N, "Howie, who is chipped and sent to NICO, is a natural mutant, not a creation; this is now move 24."),
 "creation_rejected": m(N, "The one hunted, Howie, is born with his mutation, not made by anyone; this is now move 24."),
 "creation_free": m(N, "Howie, who vanishes free at the end, is a natural mutant, not a creation."),
 "persecuted_for_genes": m("yes", "A harmless man is hunted, chipped and sent to NICO for the mutation he was born with: \"If you have a genetic anomaly, it needs to be dealt with\" (works/dossiers/episodes/tt1062180.md)"),
}, ("replace", "persecuted_for_genes", "creation_rejected"))
new[("tt0108783", "Monsters")] = ([], {
 "creation_used": m(N, "Sevarius holds Nessie and Angela, but they are natural beings, not made or altered by anyone."),
 "creation_rejected": m(N, "Sevarius hunts the Loch Ness monsters, which are a natural species, not creations."),
 "creation_free": m(N, "The monsters set free at the end are natural creatures, not creations."),
 "persecuted_for_genes": m("unsure", "A geneticist captures and holds natural creatures and DNA-tests Angela, but they are a natural species rather than individuals born genetically different from their kind: \"Angela is imprisoned alongside Nessie\" (works/sources/tt1113929/enrich_4.txt)"),
}, None)
new[("tt5420376", "Anthony")] = ([], {k: m(N, "Not in this storyline, which is only a custody fight over an attempted paternity test.") for k in F}, None)
new[("tt0076590", "not_applicable")] = ([], {
 "creation_used": m(N, "Rose is monitored as a patient but not held, tested on or exploited."),
 "creation_rejected": m(N, "Rose is not hunted or cast out; the shoot-to-kill policy targets the infected after attacks."),
 "creation_free": m(N, "Rose dies and is thrown in a garbage truck."),
 "persecuted_for_genes": m(N, "No one is born genetically different; the infected are victims of a disease, not of heredity."),
}, None)
new[("tt0104981", "not_applicable")] = (["the mutants born after the ecological catastrophe", "Stark and Sandy's son, declared mutant", "the hidden son of the family on the road"], {
 "creation_used": m(N, "The mutants are born so after the ecological catastrophe, not made or altered by people; the quarantine order is now move 24."),
 "creation_rejected": m(N, "The children taken away are born mutant, not made by people; this is now move 24."),
 "creation_free": m(N, "There is no creation in the film; the mutants are born so."),
 "persecuted_for_genes": m("yes", "The Authority takes away children declared mutant, Stark's son dies, and Sandy is sterilised for suspected bad heredity: \"the Authority said he was mutant, so they took him away\" (cache/opus/texts/tt0104981.txt.gz)"),
}, ("replace", "persecuted_for_genes", "creation_rejected"))
for key in [("tt0271946", "not_applicable"), ("tt1920846", "not_applicable")]:
    new[key] = ([], {
     "creation_used": m(N, "There is no creation in the story; the infected are victims of a germ."),
     "creation_rejected": m(N, "There is no creation in the story."),
     "creation_free": m(N, "There is no creation in the story."),
     "persecuted_for_genes": m(N, "No one is born genetically different or treated as carrying bad heredity."),
    }, None)
new[("tt0557346", "not_applicable")] = ([], {k: m(N, "Nothing of this kind happens; the only genetic matter is GM food in the cafeteria.") for k in F}, None)
new[("tt0825283", "not_applicable")] = ([], {
 "creation_used": m("yes", "The made children are caged, tested and biopsied: \"I recommend we increase the voltage.\" (works/sources/tt0825283/dialogue/opus_en.txt)"),
 "creation_rejected": m("yes", "The Flock is hunted, caged and taunted as non-human: \"How does it feel to be a monster?\" (works/sources/tt0825283/dialogue/opus_en.txt)"),
 "creation_free": m("yes", "The Flock escapes the School and ends free: \"And don't bother looking for us, Jeb.\" (works/sources/tt0825283/dialogue/opus_en.txt)"),
 "persecuted_for_genes": m(N, "All the winged children were made in the lab; no one is born different by nature."),
}, None)
new[("tt1160419", "not_applicable")] = ([], {
 "creation_used": m("yes", "Paul, bred by the Bene Gesserit programme, is put to the deadly gom jabbar test: \"a highly dangerous gom jabbar test to assess his humanity and impulse control\" (works/dossiers/tt1160419.enrichment.md)"),
 "creation_rejected": m(N, "Paul is hunted in the Harkonnen coup for political reasons, not for being bred."),
 "creation_free": m("yes", "Paul ends free in the desert and accepted into Stilgar's Fremen tribe: \"Paul joins the Fremen\" (works/dossiers/tt1160419.md)"),
 "persecuted_for_genes": m(N, "Paul's heredity is the work of a breeding programme, so he is a creation; no one is born different by nature."),
}, None)
new[("tt13316722", "not_applicable")] = ([], {
 "creation_used": m("yes", "The clone is experimented on for years and his bone marrow is harvested: \"We'll collect Seobok's bone marrow and extract the IPS cells.\" (works/sources/tt13316722/dialogue/opus_en.txt)"),
 "creation_rejected": m("yes", "He is ordered killed though he has harmed no one: \"Kill it now.\" (works/sources/tt13316722/dialogue/opus_en.txt)"),
 "creation_free": m(N, "Seobok is shot at his own request at the end."),
 "persecuted_for_genes": m(N, "Seobok is a clone; Gi-heon's illness is a tumour, not heredity, and no one is persecuted for it."),
}, None)
new[("tt3570210", "not_applicable")] = ([], {
 "creation_used": m("yes", "A cure was tried on Scavs, people changed by the engineered virus given in vaccines: \"They tried it on some of them, it killed them instantly.\" (works/dossiers/tt3570210.enrichment.md)"),
 "creation_rejected": m("yes", "The humans hunt the Scavs as a class: \"eventually we'll kill them all\" (works/dossiers/tt3570210.enrichment.md)"),
 "creation_free": m(N, "The Scavs do not end free or accepted; humans take back the surface."),
 "persecuted_for_genes": m(N, "The Scavs were changed by a man-made virus given on purpose, so they are creations; no one is born different."),
}, None)
new[("tt7007846", "not_applicable")] = ([], {
 "creation_used": m("yes", "The made Kongling specimens are experimented on and dissected: \"They experimented on us like animals.\" (cache/opus/texts/tt7007846.txt.gz)"),
 "creation_rejected": m("yes", "Governments create an ice age to kill the Konglings and soldiers hunt them: \"To kill them off, the global governments created a world-wide Ice Age\" (works/sources/tt7007846/enrich_1.txt)"),
 "creation_free": m("yes", "Kongling survivors travel with human companions toward a haven: \"a better world free from the cruelty and abuse of the human race\" (cache/opus/texts/tt7007846.txt.gz)"),
 "persecuted_for_genes": m(N, "The Konglings were spliced in a lab and made sterile, so none is born; no one is persecuted for natural heredity."),
}, None)
new[("tt2122656", "Part 1")] = ([], {
 "creation_used": m("yes", "Inori, made as a body for Mana, is bound by Keido for the ritual and Gai takes her blood: \"Keido has Inori bound\" (works/sources/tt2122656/enrich_1.txt)"),
 "creation_rejected": m(N, "GHQ hunts Inori for the theft of the Void Genome, not for what she is."),
 "creation_free": m("yes", "Inori is freed and floats to safety with Shu: \"Shu and Inori float to safety\" (works/dossiers/episodes/tt2173241.md)"),
 "persecuted_for_genes": m(N, "Those hunted or killed, like Jun, are infected by the Apocalypse Virus, a germ, not born genetically different."),
}, ["germ_loose", "being_made", "creation_used", "cure_sought", "truth_out", "origin_learnt", "breeding_plan", "creation_loose", "project_destroyed", "creation_free"])
new[("tt0204993", "Logan virus")] = ([], {
 "creation_used": m("yes", "Max is held, paired for breeding and tested at Manticore, and Zack's organs are harvested: \"We're to copulate every night until you get pregnant.\" (works/dossiers/episodes/tt0554569.md)"),
 "creation_rejected": m("yes", "White hunts the transgenics as a class: \"those who report to the rendezvous are massacred\" (works/dossiers/episodes/tt0554561.md)"),
 "creation_free": m("yes", "The freed kids get passports to Canada and the gilled pair swim away together: \"swim away together\" (works/dossiers/episodes/tt0554575.md)"),
 "persecuted_for_genes": m(N, "Everyone hunted or held here is a Manticore transgenic, made by people; no one is born different by nature."),
}, ["being_made", "creation_used", "breeding_plan", "germ_made", "being_altered", "creation_harms", "germ_loose", "truth_out", "creation_loose", "project_destroyed", "turns_on_maker", "maker_falls", "cure_sought", "creation_rejected", "creation_dies", "origin_learnt", "creation_free", "self_experiment"])
new[("tt17079354", "not_applicable")] = ([], {
 "creation_used": m("yes", "T'Illups and the hybrids, made by transporter merging, are beamed to the brig and worked on there: \"beams them all to the brig, combined into one singular organism\" (works/sources/tt17079354/fandom_1.txt)"),
 "creation_rejected": m("yes", "In the backstory Janeway killed Tuvix, who had done no harm: \"She isolated the genomes and split 'em up. He begged her to live.\" (works/sources/tt17079354/fandom_1.txt)"),
 "creation_free": m(N, "All the hybrids are undone; none ends free or accepted."),
 "persecuted_for_genes": m(N, "The merged beings come from the transporter, so they are creations; no one is born different."),
}, ["creation_rejected", "creation_dies", "truth_out", "creation_harms", "being_altered", "being_made", "germ_loose", "maker_falls", "creation_used", "cure_sought"])

out = []
for s in stories:
    earlier = [e for e in json.load(open(B + s["earlier_marks"])) if e["imdb_id"] == s["imdb_id"] and e["story"] == s["story"]][0]
    born, moves, ordspec = new[(s["imdb_id"], s["story"])]
    if isinstance(ordspec, list):
        order = ordspec
    else:
        order = [x for x in earlier["order"]]
        if ordspec and ordspec[0] == "replace":
            order = [ordspec[1] if x == ordspec[2] else x for x in order]
        elif ordspec and ordspec[0] == "insert":
            i = order.index(ordspec[2]); order.insert(i, ordspec[1])
        order = [x for x in order if x not in F or moves[x]["mark"] == "yes" or x == "persecuted_for_genes"]
        order = list(dict.fromkeys(order))
        for k in F:
            if moves[k]["mark"] == "yes" and k not in order:
                raise SystemExit(f"missing {k} in order for {s}")
    out.append({"imdb_id": s["imdb_id"], "title": s["title"], "story": s["story"], "born_different": born, "moves": moves, "order": order})

json.dump(out, open(B + "runs/plots/recheck/g3/marks.json", "w"), indent=1, ensure_ascii=False)

# checks
d = json.load(open(B + "runs/plots/recheck/g3/marks.json"))
assert len(d) == len(stories) == 21
changes = 0
for s, e in zip(stories, d):
    earlier = [x for x in json.load(open(B + s["earlier_marks"])) if x["imdb_id"] == s["imdb_id"] and x["story"] == s["story"]][0]
    assert (e["imdb_id"], e["title"], e["story"]) == (s["imdb_id"], s["title"], s["story"])
    assert set(e["moves"]) == set(F)
    prev_yes = {k for k, v in earlier["moves"].items() if v["mark"] == "yes" and k not in F}
    want = prev_yes | {k for k in F if e["moves"][k]["mark"] == "yes"}
    assert set(e["order"]) == want and len(e["order"]) == len(want), (s, set(e["order"]) ^ want)
    if "order" in earlier:
        eo = [x for x in earlier["order"] if x not in F]
        assert [x for x in e["order"] if x not in F] == eo, s
    for k in F[:3]:
        if earlier["moves"][k]["mark"] != e["moves"][k]["mark"]:
            changes += 1; print("changed", s["title"], s["story"], k, earlier["moves"][k]["mark"], "->", e["moves"][k]["mark"])
    p = e["moves"]["persecuted_for_genes"]["mark"]
    if p != "no": print("24", s["title"], s["story"], p)
print("changes", changes, "OK")
