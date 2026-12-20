import json
R = "/Users/jose/analyses/film_and_genetics/"
FOUR = ["creation_used", "creation_rejected", "creation_free", "persecuted_for_genes"]
stories = [s for s in json.load(open(R + "runs/plots/recheck/stories.json")) if s["group"] == "g6"]

def m(mark, why):
    return {"mark": mark, "why": why}

NO24 = m("no", "Nobody born genetically different is persecuted for their genes in this story.")
# overrides: imdb_id -> dict(born, moves{...}, order)
O = {
 "tt6045840": dict(born=["Jennifer Pierce (born with powers inherited from her father)"],
   moves={"persecuted_for_genes": m("no", "In this storyline nobody is held, hunted or cast out for being born with powers; the police hunt Lightning as a vigilante.")}),
 "tt0020549": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt1307824": dict(born=["the live-aboards, chosen as 'genetically exceptional' humans"],
   moves={
    "creation_used": m("yes", "Tyler, altered in the womb, is examined and held to breed: \"with Tyler aboard, we can begin the next phase of interbreeding.\" (works/dossiers/episodes/tt1776011.md)."),
    "persecuted_for_genes": m("yes", "The genetically exceptional live-aboards are screened and their genes extracted for the breeding pool: \"Genetically exceptional\" ... \"Gene extraction complete\" (works/dossiers/episodes/tt1776011.md)."),
   },
   order_insert=("persecuted_for_genes", "creation_used")),
 "tt14444722": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt0052187": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt0052969": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt0305011": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt0063729": dict(born=["Pete (Down syndrome)", "Enid, the mother (carrier of a translocation)", "Martin (suspected of a chromosomal error)"],
   moves={
    "creation_used": m("no", "No being is made or altered in the film."),
    "creation_rejected": m("no", "No being is made or altered in the film."),
    "creation_free": m("no", "No being is made or altered in the film."),
    "persecuted_for_genes": m("no", "Pete lives in a special boarding school, shown as care, and Martin is confined for his murders, not for his chromosomes."),
   }),
 "tt0085169": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt0118912": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt0396514": dict(born=["Elizabeth, who naturally produces hyper-dopamine in large quantities"],
   moves={"persecuted_for_genes": m("unsure", "Before her treatment Elizabeth is kept drugged and hypnotised to pull the sequence from her memory, a gift the lab traces to her genes, but she is held for what she saw, not for her genes: \"the only difference between people like you and the rest of us is that you produce hyper- dopamine in larger quantities\" (cache/opus/texts/tt0396514.txt.gz).")}),
 "tt0708447": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt10367074": dict(born=["Sandra (MLD)", "her parents (carriers)"],
   moves={
    "creation_used": m("no", "No being is made or altered in the film."),
    "creation_rejected": m("no", "No being is made or altered in the film."),
    "creation_free": m("no", "No being is made or altered in the film."),
    "persecuted_for_genes": m("no", "Sandra is denied a drug for reasons of cost and regulation, not cast out or condemned for her genes."),
   }),
 "tt11839578": dict(born=["the octopus, a natural species with unusual genes"],
   moves={
    "creation_used": m("no", "The octopus is a natural species, not made or altered by people, so it is not a creation."),
    "creation_rejected": m("no", "The octopus is not a creation."),
    "creation_free": m("no", "The octopus is not a creation."),
    "persecuted_for_genes": m("unsure", "The natural octopus is captured and held in the lab to take its genes, but it is a whole species rather than one born different, and is held after it has killed: \"We're both trying to take from this animal what we don't have.\" (cache/opus/texts/tt11839578.txt.gz)."),
   }),
 "tt1461321": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt27599713": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt4578118": dict(born=["Renée Morgan and her son Evan, whose genome makes the G10-12 X sequence accessible"],
   moves={"persecuted_for_genes": m("yes", "Renée is watched, abducted, held and tested because her genome makes her a candidate: \"All these details showed us the G10-12 X sequence in your genome might be accessible.\" (cache/opus/texts/tt4578118.txt.gz).")},
   order_insert=("persecuted_for_genes", "creation_harms")),
 "tt8589698": dict(born=[], moves={"persecuted_for_genes": NO24}),
 "tt0813715": dict(born=["the children with abilities held at Coyote Sands (Angela, Alice, Samuel, Charles Deveaux, Linderman and others)"],
   moves={
    "creation_used": m("no", "The people with abilities were born with them and are not creations; Chandra's injections are not shown to change anyone."),
    "creation_rejected": m("no", "The people hunted and killed at the camp were born with their abilities and are not creations."),
    "creation_free": m("no", "No creation in this storyline; the survivors were born with their abilities."),
    "persecuted_for_genes": m("yes", "People born with abilities are rounded up, held, tested and killed: \"They rounded us all up, and they put us here\"; \"They killed hundreds\" (cache/opus/texts/tt1054845.txt.gz)."),
   },
   order=["persecuted_for_genes", "warning_ignored", "project_destroyed", "truth_out", "character_on_trial", "origin_learnt"]),
 "tt4404474": dict(born=[], moves={"persecuted_for_genes": NO24},
   order=["germ_made", "germ_loose", "being_altered", "cure_sought", "truth_out"]),
}

out = []
for s in stories:
    earlier = [x for x in json.load(open(R + s["earlier_marks"])) if x["imdb_id"] == s["imdb_id"] and x["story"] == s["story"]]
    assert len(earlier) == 1, s
    e = earlier[0]
    o = O[s["imdb_id"]]
    moves = {k: e["moves"].get(k, {"mark": "no", "why": ""}) for k in FOUR}
    moves.update(o["moves"])
    if "order" in o:
        order = o["order"]
    else:
        order = [k for k in e["order"] if k not in FOUR or moves[k]["mark"] == "yes"]
        if "order_insert" in o:
            new, after = o["order_insert"]
            order.insert(order.index(after) + 1, new)
        for k in FOUR:
            if moves[k]["mark"] == "yes" and k not in order:
                raise SystemExit(f"{s['title']}: place {k}")
    out.append({"imdb_id": s["imdb_id"], "title": s["title"], "story": s["story"],
                "born_different": o["born"], "moves": moves, "order": order})
json.dump(out, open(R + "runs/plots/recheck/g6/marks.json", "w"), indent=1, ensure_ascii=False)

# checks
d = json.load(open(R + "runs/plots/recheck/g6/marks.json"))
assert {(x["imdb_id"], x["story"]) for x in d} == {(s["imdb_id"], s["story"]) for s in stories} and len(d) == len(stories)
changed = 0
for x, s in zip(d, stories):
    e = [y for y in json.load(open(R + s["earlier_marks"])) if y["imdb_id"] == s["imdb_id"] and y["story"] == s["story"]][0]
    assert x["title"] == s["title"]
    want = {k for k, v in e["moves"].items() if v["mark"] == "yes" and k not in FOUR} | {k for k in FOUR if x["moves"][k]["mark"] == "yes"}
    assert set(x["order"]) == want and len(x["order"]) == len(want), (s["title"], set(x["order"]) ^ want)
    for k in FOUR:
        old = e["moves"].get(k, {"mark": "absent"})["mark"]
        if old != x["moves"][k]["mark"]:
            changed += 1
            print(s["title"], k, old, "->", x["moves"][k]["mark"])
print("ok", len(d), "stories; changed", changed)
