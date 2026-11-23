import json
added = """tt0076590 tt0090293 tt0102709 tt0120804 tt0289043 tt0318627 tt0419706 tt0432021 tt0455407 tt0460411
tt0463854 tt0480249 tt0489018 tt0562990 tt0816711 tt0960890 tt10548174 tt1075746 tt1077258 tt1082868
tt1174954 tt1220634 tt12851324 tt13173144 tt14169960 tt14979052 tt1699231 tt1727776 tt17278866 tt1753496
tt1855325 tt2592614 tt26674627 tt2758950 tt31173249 tt3181488 tt32141377 tt34385135 tt35538033 tt3843168
tt3977848 tt5700672 tt5776208 tt6920084 tt7853258 tt9660182 tt9820556 tt0069895 tt0187738""".split()
assert len(set(added)) == len(added)
rej = {
 "tt0105698": "UniSols are reanimated soldiers, but controlled individuals, not a contagious mindless horde",
 "tt0779982": "Bitten humans become were-sheep hybrids: a werewolf-style monster parody, not human zombies",
 "tt0067525": "The Family are plague-made albino survivors but an intelligent, organised cult, not mindless hosts",
 "tt11815960": "Fungus melts victims into fused monstrous bodies; no zombie-like infected attackers",
 "tt1183732": "Virus makes 'Engineers', self-aware mutants with biomechanical weapons, not mindless hosts",
 "tt1390443": "Fringe episode: a single woman infected with a vampire-like contagion, not a horde",
 "tt22202452": "Hive mind: the Joined stay physically themselves and are peaceful",
 "tt2173024": "Brain-controlling worms drive victims to drown; not violent zombie-like hosts",
 "tt5776052": "Amazons are cannibalistic engineered monsters; infection spreads but framed as monsters, not zombies",
 "tt4536768": "Contagious monsters are genetically modified prisoners, not pathogen-turned mindless hosts",
 "tt8128866": "A single victim returns 'zombie-like' at the end; no outbreak of infected",
 "tt0370032": "Hemophages are vampire-like but intelligent, not a contagion-driven horde",
 "tt11389872": "Humans made feral and mute by the virus, but not violent hosts",
 "tt3450958": "Virus robs humans of speech and intelligence, but they are not violent hosts",
 "tt15041836": "Werewolves from moonlight-induced mutation, not a pathogen-driven zombie horde",
 "tt6741278": "A single reanimated dead hero, not zombies",
}
pend, patch, out_add = [], {}, []
for i in added:
    d = json.load(open(f"data/titles/{i}.json"))
    th = d["themes"]
    t = d["title"]["en"] if isinstance(d["title"], dict) else d["title"]
    if not isinstance(th, dict) or not isinstance(th.get("values"), list):
        pend.append((i, t)); continue
    vals = th["values"]
    if "zombies" not in vals:
        patch[i] = {"themes.values": vals + ["zombies"]}
    out_add.append({"id": i, "title": t})
rb = []
for i, w in rej.items():
    d = json.load(open(f"data/titles/{i}.json"))
    rb.append({"id": i, "title": d["title"]["en"] if isinstance(d["title"], dict) else d["title"], "why": w})
json.dump(patch, open("agents/zombies/patch.json", "w"), indent=1, ensure_ascii=False)
json.dump({"added": out_add, "rejected_borderline": rb}, open("agents/zombies/decisions.json", "w"), indent=1, ensure_ascii=False)
print(len(patch), "patched; pending:", pend)
