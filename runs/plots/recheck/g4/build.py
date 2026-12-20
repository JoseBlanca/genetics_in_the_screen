import json
R = "/Users/jose/analyses/film_and_genetics/"
stories = [x for x in json.load(open(R + "runs/plots/recheck/stories.json")) if x["group"] == "g4"]
FOUR = ["creation_used", "creation_rejected", "creation_free", "persecuted_for_genes"]
NO_PERS = {"mark": "no", "why": "No one born genetically different, or believed to carry bad heredity, is persecuted for it in this story."}

def y(why): return {"mark": "yes", "why": why}
def n(why): return {"mark": "no", "why": why}
def u(why): return {"mark": "unsure", "why": why}

# key (imdb_id, story) -> (born_different, {move: mark}, order or None to derive by replacement)
upd = {
 ("tt6045840", "Occupation"): (["Anissa and Jennifer Pierce (inherited the meta-gene from their altered father)"], {
   "persecuted_for_genes": n("The detained metas are products of the A.S.A.'s vaccine trials and Green Light (\"Government experiments have turned residents into metahumans\"), so creations; the Pierce daughters, who inherited the gene, are only threatened with tests.")}, None),
 ("tt0204993", "Freaks in public"): ([], {"persecuted_for_genes": n("The hunted and exposed beings are Manticore's transgenics, made by people; no one is persecuted for natural heredity.")}, None),
 ("tt0374455", "Keller's gene therapy"): ([], {"persecuted_for_genes": n("The Wraith are hunted as an enemy species, not for a genetic difference; the treated crew are creations.")}, None),
 ("tt0374455", "The Lost Tribe"): ([], {"persecuted_for_genes": NO_PERS}, None),
 ("tt0813715", "Fugitives"): (["Peter Petrelli", "Matt Parkman", "Hiro Nakamura", "Daphne Millbrook", "Claire Bennet", "Sylar", "Luke Campbell", "Micah Sanders (Rebel)", "the other people born with abilities"], {
   "creation_used": y("Tracy Strauss, an engineered being, is held hooded and without warrant, and the self-injected Mohinder is kept drugged in Building 26: \"Nathan reviews hooded, drugged prisoners, Matt and Mohinder among them\" (works/dossiers/episodes/tt1054835.md)"),
   "creation_rejected": y("Tracy, engineered and harmless at that point, is the first one seized in the round-up: \"is attacked in her apartment by insulated commandos ... and is shot with a dart\" (works/dossiers/episodes/tt1054835.md)"),
   "creation_free": y("Hiro and Ando free the prisoners, the self-altered Mohinder among them, and Building 26 is shut: \"Mohinder Suresh, one of the prisoners\" (works/dossiers/episodes/tt1394706.md)"),
   "persecuted_for_genes": y("People born with abilities are hunted, drugged and held as a class: \"an operation to round up people with abilities\" (works/dossiers/episodes/tt1054835.md)")},
   ['being_altered', 'self_experiment', 'creation_rejected', 'persecuted_for_genes', 'creation_used', 'origin_learnt', 'blood_tie_tested', 'creation_loose', 'creation_harms', 'character_on_trial', 'truth_out', 'creation_free', 'creation_dies', 'project_destroyed']),
 ("tt0866432", "The Beast of Bolnar"): (["Gabriella Flanagan", "Kristoff", "the Neuros held at NICO"], {
   "creation_used": n("Neuros are born with their aberration, not made or altered by people; no creation appears."),
   "creation_rejected": n("No creation appears; the suspicion and rough questioning of Gabriella fall under move 24."),
   "creation_free": n("No creation appears; Kristoff and his mother are born Neuros."),
   "persecuted_for_genes": y("Gabriella, a Neuro whose \"freakazoid gene can be inherited\", has been interned for a decade and is roughly interrogated though she did nothing: \"I've been here for ten years\" (works/dossiers/episodes/tt1082517.md)")},
   ['persecuted_for_genes', 'blood_tie_tested', 'origin_learnt']),
 ("tt0305011", "Cloney Island"): ([], {"persecuted_for_genes": NO_PERS}, None),
 ("tt0056931", "not_applicable"): (["the six children"], {
   "creation_used": n("The children are born of an unexplained mutation, not made by people, so no creation is used."),
   "creation_rejected": n("No creation; the children are born different, and their persecution is move 24."),
   "creation_free": n("No creation; the children are killed at the end."),
   "persecuted_for_genes": y("The mutant children are taken for study, sterilisation is discussed and they are bombarded in the church: \"This is a sudden, unexplained mutation in the genes.\" ... \"Brought to London for study\" (works/dossiers/tt0056931.md)")},
   ['persecuted_for_genes']),
 ("tt0080100", "not_applicable"): (["Katie (Katy) Collins", "Barbara Collins", "Zatine's progeny"], {
   "creation_used": n("Katie is born of Zatine's line, not made; the planned child is not held or used before it is aborted."),
   "creation_rejected": u("The child the group made Barbara carry is aborted to stop the plan, a killing for what it is rather than for harm done: \"has her ex-husband Dr. Sam Collins abort the baby\" (works/dossiers/tt0080100.md)"),
   "creation_free": n("Katie, the one who ends taken in and cleansed, is born different, not a creation; the made child is aborted."),
   "persecuted_for_genes": y("Zatine's descendants are hunted because of their inherited 'contamination': \"Yaveth's descendants pursued the progeny of Zatine lest their contamination spread through the cosmos\" (works/dossiers/tt0080100.md)")},
   ['persecuted_for_genes', 'character_on_trial', 'breeding_plan', 'truth_out', 'being_made', 'creation_dies', 'maker_falls', 'project_destroyed']),
 ("tt0110093", "not_applicable"): ([], {
   "creation_used": n("The LDF-treated calves and lab animals are drugged with a hormone, not genetically or biologically changed, so they are not creations."),
   "persecuted_for_genes": NO_PERS}, None),
 ("tt0282178", "not_applicable"): ([], {"persecuted_for_genes": NO_PERS}, None),
 ("tt0610945", "not_applicable"): ([], {
   "creation_rejected": y("The Hulk, made by the accident of Banner's own gamma work, is attacked without having harmed anyone: \"the townspeople attack Hulk thinking he is the Sasquatch\" (works/dossiers/tt0610945.enrichment.md)"),
   "persecuted_for_genes": n("Both creatures come from gamma experiments, not from birth or heredity.")}, None),
 ("tt0934706", "not_applicable"): ([], {"persecuted_for_genes": NO_PERS}, None),
 ("tt1160699", "not_applicable"): ([], {"persecuted_for_genes": n("The twins rejected as monsters were made in Smith's experiment, so their treatment is move 13.")}, None),
 ("tt13634792", "not_applicable"): (["Jung Ba-reum", "Sung Yo-han", "the fetuses and people carrying the psychopath gene"], {
   "creation_used": n("The boys were born with the psychopath gene, chosen from pregnant mothers, not made or altered; no creation."),
   "creation_rejected": n("No creation; the killing and aborting of gene carriers is move 24."),
   "creation_free": n("No creation; Ba-reum is sentenced to death and dies in prison."),
   "persecuted_for_genes": y("Boys born with the gene are watched as an experiment, carriers are targeted for killing and the law aborts carrier fetuses: \"Were we your lab mice?\" ... \"to abort fetuses with psychopath genes\" (cache/opus/texts/tt13938522.txt.gz)")},
   ['breeding_plan', 'character_on_trial', 'persecuted_for_genes', 'blood_tie_tested', 'warning_ignored', 'origin_learnt', 'truth_out', 'project_destroyed']),
 ("tt2063243", "not_applicable"): ([], {"persecuted_for_genes": NO_PERS}, None),
 ("tt4006604", "not_applicable"): ([], {"persecuted_for_genes": NO_PERS}, None),
 ("tt7086706", "not_applicable"): ([], {"persecuted_for_genes": NO_PERS}, None),
 ("tt0070948", "not_applicable"): ([], {"persecuted_for_genes": n("Zed was bred by Frayn, so a creation; the Brutals are culled as a class but not for their genes.")},
   ['self_experiment', 'breeding_plan', 'being_made', 'being_altered', 'creation_harms', 'turns_on_maker', 'creation_used', 'warning_ignored', 'creation_loose', 'origin_learnt', 'truth_out', 'project_destroyed', 'maker_falls', 'creation_free', 'creation_dies']),
 ("tt0204993", "Breeding cult"): ([], {"persecuted_for_genes": n("Those killed, tested or hunted are the cult's bred line or Manticore's transgenics, all made or bred by people.")},
   ['breeding_plan', 'creation_dies', 'warning_ignored', 'being_made', 'creation_rejected', 'truth_out', 'creation_used', 'germ_loose', 'creation_harms', 'creation_loose', 'origin_learnt', 'blood_tie_tested', 'creation_free']),
 ("tt20565150", "Triad Project"): ([], {
   "creation_rejected": n("Becca is chased and shot at only to stop her inquiry, which the definitions exclude."),
   "persecuted_for_genes": NO_PERS},
   ['being_made', 'character_on_trial', 'creation_used', 'creation_harms', 'blood_tie_tested', 'truth_out', 'warning_ignored', 'origin_learnt', 'turns_on_maker', 'creation_loose', 'project_destroyed', 'maker_falls', 'creation_free']),
}

out, changes = [], []
for s in stories:
    key = (s["imdb_id"], s["story"])
    old = [e for e in json.load(open(R + s["earlier_marks"])) if (e["imdb_id"], e["story"]) == key][0]
    bd, new, order = upd[key]
    moves = {}
    for m in FOUR:
        moves[m] = new.get(m) or old["moves"][m]
        if m != "persecuted_for_genes" and moves[m]["mark"] != old["moves"][m]["mark"]:
            changes.append((s["title"], s["story"], m, old["moves"][m]["mark"], moves[m]["mark"]))
    if order is None:
        order = [m for m in old["order"] if m not in FOUR or moves[m]["mark"] == "yes"]
    expected = {k for k, v in old["moves"].items() if v["mark"] == "yes" and k not in FOUR} | {m for m in FOUR if moves[m]["mark"] == "yes"}
    assert set(order) == expected and len(order) == len(expected), (key, set(order) ^ expected)
    out.append({"imdb_id": s["imdb_id"], "title": s["title"], "story": s["story"], "born_different": bd, "moves": moves, "order": order})
json.dump(out, open(R + "runs/plots/recheck/g4/marks.json", "w"), indent=1, ensure_ascii=False)
chk = json.load(open(R + "runs/plots/recheck/g4/marks.json"))
assert len(chk) == len(stories) == 21
for c in changes: print(c)
print(len(changes), "changes")
