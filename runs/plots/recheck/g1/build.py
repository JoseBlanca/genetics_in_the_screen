import json
R = "/Users/jose/analyses/film_and_genetics/"
FOUR = ["creation_used", "creation_rejected", "creation_free", "persecuted_for_genes"]
stories = [s for s in json.load(open(R + "runs/plots/recheck/stories.json")) if s["group"] == "g1"]
def earlier(s):
    return [e for e in json.load(open(R + s["earlier_marks"])) if e["imdb_id"] == s["imdb_id"] and e["story"] == s["story"]][0]
N = lambda why: {"mark": "no", "why": why}
Y = lambda why: {"mark": "yes", "why": why}
U = lambda why: {"mark": "unsure", "why": why}
keep = lambda e, k: e["moves"][k]
NOP = N("Nobody in this story is born genetically different or believed to carry bad heredity.")

def spec(s, e):
    t, st = s["imdb_id"], s["story"]
    m = {k: keep(e, k) for k in FOUR[:3]}
    born, order = [], None
    if t == "tt6045840":
        m["persecuted_for_genes"] = N("The metas of this storyline were all changed by the A.S.A.'s vaccine or by Green Light, a drug of Proctor's making, so they are creations; nobody is born different by nature.")
    elif t == "tt0204993":
        m["persecuted_for_genes"] = N("The X5s and other transgenics were all made at Manticore; nobody is born different by nature.")
    elif st == "ATA gene":
        born = ["Sheppard, Beckett, Lorne's team and the other natural carriers of the ATA gene", "the royal family of The Tower, bred for the gene"]
        m["creation_used"] = Y("McKay, who got the gene by Beckett's therapy, is on the Genii's wanted list of carriers 'naturally or not', is captured and held as a hostage to be killed: \"I will contact you again in 15 minutes so you can decide whether you would like Dr. McKay to live.\" (cache/opus/texts/tt0709228.txt.gz)")
        m["creation_rejected"] = U("The Genii hunt carriers, therapy-given ones included, with a wanted list, but to use them, not to cast them out: \"Naturally or not, all these men possess the A.T.A. Gene.\" (cache/opus/texts/tt0709228.txt.gz)")
        m["creation_free"] = Y("McKay and the other captives are let go by Ladon: \"He's letting us go in exchange for his people.\" (cache/opus/texts/tt0709228.txt.gz)")
        m["persecuted_for_genes"] = Y("The Genii hunt and imprison natural carriers such as Sheppard and Lorne's team for the gene, and the Travelers take Sheppard's blood for it: \"But why would someone want people simply because they possess a certain kind of gene?\" (cache/opus/texts/tt0709228.txt.gz)")
        order = ['germ_made', 'breeding_plan', 'origin_learnt', 'being_altered', 'germ_loose', 'cure_sought', 'self_experiment', 'truth_out', 'creation_harms', 'creation_dies', 'persecuted_for_genes', 'creation_used', 'creation_free']
    elif st == "The Gift":
        born = ["Teyla, who inherited Wraith DNA from her ancestors (the altered ones were her ancestors, not she)"]
        m["creation_free"] = N("The altered ancestors were massacred or cast out and the planet wiped out; Teyla, who stays on the team, was born with the inherited DNA and is not herself a creation: \"they wiped out all the people on the planet... but not before several of the test subjects had already been ostracized and forced to leave.\" (works/sources/tt0709248/dialogue/opus_en.txt)")
        m["persecuted_for_genes"] = U("Teyla is examined for the DNA at her own request, then used to tap the Wraith network and suspected by Bates, but the suspicion rests on the mental link and she is not locked up: \"Still, Bates is going to go nuts over this.\" (works/sources/tt0709248/dialogue/opus_en.txt)")
    elif t == "tt0813715":
        born = ["the people with abilities on Chandra's list (Claire, Peter, Nathan, Hiro, Matt, Ted, Isaac, Niki and others), Sylar before he began taking powers"]
        m["creation_used"] = Y("Sylar, who alters his own DNA by taking others' powers, is held in the Company's cell to be studied, and later drugged by Mohinder who takes his spinal fluid: \"We're going to take you apart, Gabriel, like one of your little watches.\" (works/dossiers/episodes/tt0902012.md)")
        m["creation_rejected"] = N("Those abducted and tagged by the Company for what they are were born with their abilities (move 24); Sylar, the self-altered one, is hunted only after killing.")
        m["creation_free"] = N("Claire, who ends free with her family, was born different; Sylar is last seen impaled by Hiro and the texts do not say he ends free: \"until Hiro impales him with the sword\" (works/dossiers/episodes/tt0988307.md)")
        m["persecuted_for_genes"] = Y("The Company abducts and tags people born with abilities, and in the future of S1E20 their breeding is outlawed: \"a hero kidnapping men and women who are different\" (works/dossiers/episodes/tt0902012.md)")
        order = ['warning_ignored', 'persecuted_for_genes', 'origin_learnt', 'self_experiment', 'creation_harms', 'character_on_trial', 'creation_used', 'truth_out', 'creation_loose', 'cure_sought', 'project_destroyed', 'breeding_plan']
    elif t == "tt0866432":
        born = ["the Neuros, a 'genetic aberration appearing in the population' (their making by Vonotek belongs to the Vonotek storyline)"]
        m["creation_used"] = N("In this storyline the Neuros are a genetic aberration of unknown cause, not made by people, so their internment belongs to move 24.")
        m["creation_rejected"] = N("The hunted Neuros are taken here as born different (move 24).")
        m["creation_free"] = N("No creation in this storyline.")
        m["persecuted_for_genes"] = Y("Neuros, found by 'Neuro positive' DNA tests, are hunted, chipped and interned at NICO: \"The mandate is to identify and contain neurological aberrants\" (works/dossiers/episodes/tt0886997.md)")
        order = ['persecuted_for_genes', 'character_on_trial', 'truth_out']
    elif t == "tt0108783":
        m["persecuted_for_genes"] = N("The Mutates were made by Sevarius's formula; nobody is born different.")
    elif t == "tt5420376":
        born = ["Betty, Charles, Alice and Juniper, carriers of the 'serial killer gene'"]
        m["creation_used"] = N("No creation: the carriers inherited the gene.")
        m["creation_free"] = N("No creation: Betty inherited the gene.")
        m["persecuted_for_genes"] = Y("Believed to carry the family 'darkness', Betty was tested as a child on her father's orders, and she later has Juniper and Dagwood tested; only testing, no other persecution: \"back in the day, Dad made you get tested and you have it too.\" (works/dossiers/episodes/tt19856552.md)")
        order = ['persecuted_for_genes', 'origin_learnt', 'character_on_trial', 'truth_out']
    elif t == "tt0067525":
        m["persecuted_for_genes"] = N("The Family were changed by a war plague, not born different.")
        m["creation_used"] = U("Neville experimented on a captured Family member, and the Family were changed by a germ made and used by people, which may or may not make them creations: \"tried everything on the shelves\" (works/dossiers/tt0067525.enrichment.md)")
        m["creation_rejected"] = U("Neville hunts the Family as a class, if beings changed by a man-made plague count as creations: \"He spends his days patrolling a desolate Los Angeles to kill members of \\\"the Family,\\\"\" (works/dossiers/tt0067525.md)")
    elif t == "tt0088083":
        born = ["Max and Albert, the last men, if being male counts as being born genetically different"]
        m["persecuted_for_genes"] = U("The two men, the last carriers of the erased 'male genes', are tried for being male and condemned to naturalization or death, but the story treats it as sex, not heredity: \"Are you for the naturalization of the males, or extermination?\" (cache/opus/texts/tt0088083.txt.gz)")
    elif t == "tt8782974":
        m["persecuted_for_genes"] = N("Lizzy's DNA test shows noble ancestry; nobody is persecuted for their genes.")
    else:
        m["persecuted_for_genes"] = NOP
    if order is None:
        order = e.get("order")
    return born, m, order

ORD = {
 "tt1216520": ['for_loved_one', 'warning_ignored', 'being_made', 'creation_rejected', 'character_on_trial', 'truth_out', 'origin_learnt', 'creation_harms', 'turns_on_maker', 'creation_free'],
 "tt0119860": ['cure_sought', 'for_loved_one', 'being_made', 'warning_ignored', 'creation_loose', 'being_altered', 'truth_out', 'character_on_trial', 'breeding_plan', 'creation_harms', 'turns_on_maker', 'maker_falls', 'creation_dies'],
}
out = []
for s in stories:
    e = earlier(s)
    born, m, order = spec(s, e)
    if order is None:
        order = ORD[s["imdb_id"]]
    # check order
    want = {k for k, v in e["moves"].items() if v["mark"] == "yes" and k not in FOUR} | {k for k in FOUR if m[k]["mark"] == "yes"}
    assert set(order) == want and len(order) == len(set(order)), (s["title"], set(order) ^ want)
    changed = [k for k in FOUR if e["moves"].get(k, {}).get("mark", "no") != m[k]["mark"]]
    print(s["title"], s["story"], "changed:", changed)
    out.append({"imdb_id": s["imdb_id"], "title": s["title"], "story": s["story"], "born_different": born,
                "moves": {k: m[k] for k in FOUR}, "order": order})
json.dump(out, open(R + "runs/plots/recheck/g1/marks.json", "w"), ensure_ascii=False, indent=1)
