import json
from pathlib import Path
root = Path("/Users/jose/analyses/film_and_genetics")
stories = [s for s in json.load(open(root/"runs/plots/recheck/stories.json")) if s["group"] == "g5"]
FOUR = ["creation_used", "creation_rejected", "creation_free", "persecuted_for_genes"]
NO_PERSEC = "No one born genetically different, or believed to carry bad heredity, is persecuted for it in this story."

# per (imdb_id, story): born_different, overrides of the four moves, explicit order (else derived)
upd = {
 ("tt6045840", "Harvesting"): dict(
   born=["the unborn children who inherited the meta-gene", "Anissa and Jennifer Pierce (inherited the meta-gene)", "Val Seong (has the meta-gene; no making told)"],
   moves={
    "creation_used": ("unsure", "The fetuses whose genes are harvested and Val, whose powers drive the nullifier, were born with the meta-gene, so they are not creations; the only creation used is Gravedigger, made a meta by US experiments, whose stored power Lynn injects: \"Lynn, in secret, injects herself with Gravedigger's\" (works/dossiers/episodes/tt11568522.md)."),
    "creation_rejected": ("yes", "Metas, among them those made by the A.S.A. vaccine like Jefferson, are hunted by Lopez's task force and stripped of their powers by the emitter: \"Chief Ana Lopez obtains no-knock warrants in the hunt for Lala and metahumans\" (works/dossiers/episodes/tt13504390.md)."),
    "persecuted_for_genes": ("yes", "Unborn children who inherited the meta-gene have it secretly removed and harvested, and metas born with the gene are hunted with the rest: \"Turns out those women were carrying babies with the meta-gene.\" (works/dossiers/episodes/tt13504400.md)."),
   },
   order=['self_experiment', 'creation_rejected', 'warning_ignored', 'being_altered', 'persecuted_for_genes', 'truth_out', 'project_destroyed', 'creation_harms', 'maker_falls', 'creation_free']),
 ("tt0204993", "Shorties in Love"): dict(born=[], moves={"persecuted_for_genes": ("no", NO_PERSEC)}),
 ("tt1307824", "Hybrid"): dict(
   born=["Amy, the human-Visitor hybrid conceived naturally (later altered by Anna)"],
   moves={
    "creation_used": ("yes", "Once Anna has given her human skin and an induced illness, she uses the illness to control Ryan and orders the ageing experiment and further tests on Amy: \"kept in isolation on the mothership away from his hybrid baby so that Anna can experiment on her\" (works/dossiers/episodes/tt1718682.md)."),
    "creation_rejected": ("no", "The order to destroy the 'mongrel' falls on the hybrid as conceived by nature, before Anna altered her, so it is move 24; once altered, Amy is kept and raised, not cast out."),
    "creation_free": ("unsure", "Amy ends accepted by Anna as a daughter and Blisses the world, but in Anna's service: \"Marcus sees Amy, who now looks about eight, call Anna \"mommy\"\" (works/dossiers/episodes/tt1847481.md)."),
    "persecuted_for_genes": ("yes", "Anna condemns the naturally conceived hybrid for her mixed blood and orders her destroyed, then keeps her for study: \"It is a mongrel, a threat to our survival.\" (works/dossiers/episodes/tt1637575.md)."),
   },
   order=['blood_tie_tested', 'character_on_trial', 'breeding_plan', 'persecuted_for_genes', 'truth_out', 'being_altered', 'creation_used', 'warning_ignored', 'creation_harms']),
 ("tt14444722", "GE10.6"): dict(born=["Tomomi (inherited HSCM)", "Kan Yoko (HSCM)"], moves={"persecuted_for_genes": ("no", "Tomomi and her mother carry an inherited disease, but no one locks up, tests or casts them out for it.")}),
 ("tt0050723", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", "The wasps were mutated by radiation on a rocket the scientists sent up, an accident of their work, so they are creations, not born different.")}),
 ("tt0052765", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", "Alexis campaigns for heredity control, but no one is sterilised, locked up or cast out for their heredity in the story.")}),
 ("tt0305011", "Clonefather"): dict(born=[], moves={"persecuted_for_genes": ("no", NO_PERSEC)}),
 ("tt0059914", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", "Nurmi's tests reject people as unfit for his race, but they are made or shrunk by him, and none is born different.")}),
 ("tt0080768", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", NO_PERSEC)}),
 ("tt0111301", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", NO_PERSEC)}),
 ("tt0289658", "not_applicable"): dict(born=["Virginia Hytner's family (a genetic disease in its history)"], moves={"persecuted_for_genes": ("no", "Virginia's family carries a genetic disease, and the embryo is screened, but no one is persecuted for it; the threats target the cloning.")}),
 ("tt0694233", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", NO_PERSEC)}),
 ("tt1021759", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", "The episode argues whether dull parents have dull children, but no one is cast out or condemned for their heredity.")}),
 ("tt1174954", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", NO_PERSEC)}),
 ("tt14169960", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", "The infected and the halfbies are quarantined for an infection, not for genes they were born with.")}),
 ("tt2122656", "Lost Christmas"): dict(born=[], moves={"persecuted_for_genes": ("no", NO_PERSEC)}),
 ("tt4303142", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", NO_PERSEC)}),
 ("tt7968066", "not_applicable"): dict(born=["Jokonya (carries a hereditary brain tumour)"], moves={"persecuted_for_genes": ("no", "Jokonya is killed for his politics; his hereditary tumour is only the means and the cover of the killing.")}),
 ("tt2122656", "Part 2"): dict(born=["Mana Ouma (changed by the meteorite's virus)"], moves={"persecuted_for_genes": ("no", "No one is persecuted for genes they were born with; the ranking and confinement in Tokyo are about infection and Void strength.")},
   order=['breeding_plan', 'cure_sought', 'germ_made', 'being_altered', 'creation_loose', 'germ_loose', 'being_made', 'truth_out', 'creation_harms', 'origin_learnt', 'warning_ignored', 'self_experiment', 'turns_on_maker', 'creation_used', 'for_loved_one', 'maker_falls', 'creation_dies', 'project_destroyed']),
 ("tt0092070", "not_applicable"): dict(born=[], moves={"persecuted_for_genes": ("no", NO_PERSEC)},
   order=['being_made', 'creation_used', 'breeding_plan', 'origin_learnt', 'truth_out', 'blood_tie_tested']),
}

out, changes = [], 0
for s in stories:
    key = (s["imdb_id"], s["story"])
    e = next(x for x in json.load(open(root/s["earlier_marks"])) if x["imdb_id"] == s["imdb_id"] and x["story"] == s["story"])
    u = upd[key]
    moves = {}
    for m in FOUR:
        if m in u["moves"]:
            mark, why = u["moves"][m]
        else:
            mark, why = e["moves"][m]["mark"], e["moves"][m]["why"]
        if m in e["moves"] and e["moves"][m]["mark"] != mark:
            changes += 1
        if m == "persecuted_for_genes" and mark != "no":
            changes += 1
        moves[m] = {"mark": mark, "why": why}
    order = u.get("order") or [m for m in e["order"] if m not in FOUR] + [m for m in FOUR if moves[m]["mark"] == "yes" and m not in e["order"]]
    if not u.get("order"):
        # keep earlier positions of the four that stay yes
        order = [m for m in e["order"] if m not in FOUR or moves[m]["mark"] == "yes"]
    expected = {m for m, v in e["moves"].items() if v["mark"] == "yes" and m not in FOUR} | {m for m in FOUR if moves[m]["mark"] == "yes"}
    assert set(order) == expected and len(order) == len(set(order)), (key, set(order) ^ expected)
    if "order" in e:
        old = [m for m in e["order"] if m not in FOUR]
        assert [m for m in order if m not in FOUR] == old or key in {("tt6045840","Harvesting"),("tt1307824","Hybrid")}, key
    out.append({"imdb_id": s["imdb_id"], "title": s["title"], "story": s["story"], "born_different": u["born"], "moves": moves, "order": order})

assert len(out) == len(stories) == 20
json.dump(out, open(root/"runs/plots/recheck/g5/marks.json", "w"), ensure_ascii=False, indent=1)
print("written", len(out), "changes", changes)
