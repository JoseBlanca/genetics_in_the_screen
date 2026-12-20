"""Write marks.json from the marks below and check it is complete."""
import json, re
from pathlib import Path
H = Path(__file__).parent
MOVES = re.findall(r"^\d+\. (\w+):", (H.parent / "definitions.md").read_text(), re.M)
E = "works/dossiers/episodes/"
M = {}
M["tt2122656"] = ({
"being_made": ("y", f"Inori was made as a body for Mana: \"Inori was created to resurrect Mana\" ({E}tt2173241.md)."),
"being_altered": ("u", "The fusion of the Void Genome with Shu is an accident and Keido's experiments on children are only told in Part 2; the one candidate is the ritual on the bound Inori: \"Mana's consciousness was already installed in Inori's body\" (works/sources/tt2122656/enrich_9.txt)."),
"self_experiment": ("n", "Shu gets the Void Genome when the vial breaks by accident; his own injection comes in Part 2, and Gai's blood transfusions only hold back his infection."),
"germ_made": ("n", "The virus comes from a meteorite; nobody in Part 1 makes or engineers it, they only set it off."),
"breeding_plan": ("y", f"Keido \"intends to create new race by marrying Mana\" and to be the father of \"her new progeny\" ({E}tt2173241.md)."),
"for_loved_one": ("n", "Inori was made to bring back Mana, but by GHQ or Da'ath for the new race; those who love Mana (Shu, Gai) did not make her."),
"warning_ignored": ("u", "Nobody gives a clear warning, but Yan arrests Keido over the meteorite and Inori \"screams 'Stop it!'\" as the virus is broadcast, and Shu tries to stop the ceremony ("+E+"tt2173243.md)."),
"creation_loose": ("y", f"Keido holds Inori bound in the tower and Shu \"frees Inori\" ({E}tt2173241.md)."),
"germ_loose": ("y", f"Segai's broadcast makes \"the meteorite to spread the Apocalypse Virus all over Tokyo\" ({E}tt2173243.md)."),
"creation_harms": ("n", "In Part 1 Inori fights only GHQ soldiers for the resistance; her attacks on students and Arisa come in Part 2."),
"turns_on_maker": ("u", "Inori steals from GHQ and kills its soldiers, and one source says she was \"made by GHQ to 'contain Mana's mind'\" while another says Da'ath made her; the story does not present it as turning on her maker (works/dossiers/tt2122656.enrichment.md)."),
"creation_used": ("y", "Yu abducts her and \"Inori was used as a sacrifice to bring back Mana\" (works/sources/tt2122656/enrich_9.txt)."),
"creation_rejected": ("u", "Shu, seeing Mana in her, \"slaps Inori's hand away ... and yells 'Monster!'\", but this is a hallucination and GHQ hunts her as a thief and rebel, not as a made being (works/sources/tt2122656/enrich_9.txt)."),
"truth_out": ("y", f"What Inori is, and who Gai and Mana were, is hidden until the tower: Gai had wanted \"to tell him the truth\" and Mana \"threatens him not to tell Shu\" ({E}tt2173241.md)."),
"origin_learnt": ("y", f"Keido explains before the bound Inori that she \"was created to resurrect Mana\" ({E}tt2173241.md); enrich_9 speaks of her \"finding out she was meant as a vessel\"."),
"blood_tie_tested": ("n", "Shu recovers the memory of his sister; no test or deduction of kinship."),
"character_on_trial": ("n", "Nothing in Part 1 asks whether character comes from genes or blood."),
"inherited_illness": ("n", "The illness is an infection, not inherited."),
"cure_sought": ("y", f"Inori sings through Haruka's resonance broadcaster \"to stop the outbreak and cure the infected\" ({E}tt2174519.md)."),
"project_destroyed": ("y", f"Shu stabs through Gai to destroy the pod with Mana's soul and \"the tower crumbles\", which ends the ritual ({E}tt2173241.md)."),
"maker_falls": ("n", "Yu only knocks Keido out; he is in command in episode 13."),
"creation_dies": ("n", "Inori survives Part 1; Gai and Mana, who die, were not made or altered as far as Part 1 tells."),
"creation_free": ("y", f"\"Shu and Inori float to safety\" and she goes on living with him and his friends ({E}tt2173241.md)."),
}, "The main step for the hero, an ordinary boy who receives a genetic power by accident and fights with it, is not covered, because the moves ask for a change made on purpose.")
C = E + "tt1054845.md"
M["tt0813715"] = ({
"being_made": ("n", "The people in the camp were born with their abilities."),
"being_altered": ("u", f"Chandra \"injects the children\" to treat their abilities, but \"What Chandra's injections were for ... is not stated\", nor whether they changed anyone ({C})."),
"self_experiment": ("n", "Nobody treats themselves in this storyline; Mohinder's self-injection belongs to another one."),
"germ_made": ("n", "No germ in this storyline."),
"breeding_plan": ("n", "The families are held and studied; nobody plans births."),
"for_loved_one": ("n", "Nobody is made or altered for a loved one."),
"warning_ignored": ("y", "Angela tells Chandra \"You're going to kill everybody here ... It's going to get out of your control\" and he gives her the injection (cache/opus/texts/tt1054845.txt.gz)."),
"creation_loose": ("n", "Angela and the boys do escape, but they were born with their abilities, and for this move such people do not count as creations."),
"germ_loose": ("n", "No germ in this storyline."),
"creation_harms": ("n", "Alice's storm kills a guard, but she was born with her ability and does not count as a creation for this move."),
"turns_on_maker": ("n", "The people held have no maker; Alice's attack on the doctor and his son is not against one."),
"creation_used": ("y", "Families are held under guard, tested and injected: \"This place is one big science experiment. And we're the rats.\" (cache/opus/texts/tt1054845.txt.gz)."),
"creation_rejected": ("y", "People with abilities are rounded up as a class and shot: \"They killed hundreds. The graves are outside.\" (cache/opus/texts/tt1054845.txt.gz)."),
"truth_out": ("y", "Angela's company hid the massacre (\"We destroyed files. Erased memories.\") and the graves are dug up (cache/opus/texts/tt1054845.txt.gz)."),
"origin_learnt": ("u", "Samuel overhears what his brother hid, \"the true nature of his power\", \"the immense potential he was born with\", and sees the film of his birth, but genes are not mentioned (cache/opus/texts/tt1510002.txt.gz)."),
"blood_tie_tested": ("n", "Angela simply tells her sons she had a sister; nothing is tested or deduced."),
"character_on_trial": ("y", "Mohinder fears he repeats his father: \"I guess we're destined to repeat our parents' mistakes ... I am my father's son\", and Peter disputes it (cache/opus/texts/tt1054845.txt.gz)."),
"inherited_illness": ("u", "The abilities are presented as a hereditary condition to be cured (\"what I have is genetic. So we all need to deal with it. The entire family.\"), though they are not really a disease (cache/opus/texts/tt1054845.txt.gz)."),
"cure_sought": ("u", "\"They told us they could cure us\" and children are injected, but the abilities are not really an illness and the means is not said to be genetic (cache/opus/texts/tt1054845.txt.gz)."),
"project_destroyed": ("y", f"The storm and the shooting end the camp: \"the riot kills most of the camp\" ({C})."),
"maker_falls": ("n", "The camp's doctor made nobody, and he survived: \"Everyone died, he survived.\""),
"creation_dies": ("n", "Most of the people held are killed, but they were born with their abilities and do not count as creations for this move; see creation_rejected."),
"creation_free": ("y", "Angela and the three boys escape, Alice survives and leaves, and Joseph speaks of \"our release from internment at Coyote Sands\" (cache/opus/texts/tt1510002.txt.gz)."),
}, "The founding of a secret company by the survivors, to hide and protect their kind by doing \"a necessary evil\", is not covered.")
D1, D2, D3, D12, D13, D17, D8 = (E + f"tt05545{x}.md" for x in ("69","61","91","64","76","79","75"))
M["tt0204993"] = ({
"being_made": ("y", f"Manticore made the transgenics by genetic engineering; Joshua says \"He made us all. / I was first.\" ({D1})."),
"being_altered": ("y", f"Max is made a carrier against her will: \"A genetically targeted retrovirus. / You're the carrier.\" ({D1})."),
"self_experiment": ("u", f"Max works out the theory of the cure herself and has it injected (\"You'll be virus-free for 12 hours\"), but another scientist designs the treatment and it undoes an earlier change ({D12})."),
"germ_made": ("y", f"Manticore engineered the virus against Logan; a technician \"spliced Max's DNA into the virus substrate\" ({D3})."),
"breeding_plan": ("y", f"The X5s are paired to conceive: \"We're to copulate every night until you get pregnant.\" ({D1})."),
"for_loved_one": ("n", "Max tries to save Logan, but with a cure; no being is made or altered for a loved one."),
"warning_ignored": ("n", "Max resists being used, but the texts give no warning or objection to the work that is then passed over."),
"creation_loose": ("y", f"Max \"unlocks every door ... and all the transgenics flee into the countryside\" ({D1})."),
"germ_loose": ("y", f"\"Logan touches her and falls ill from the virus Manticore engineered to kill him\" ({D17})."),
"creation_harms": ("y", f"Max's touch nearly kills Logan ({D17}), and the Gossamer, a Manticore creature, \"has been attacking people and dragging them away\" ({D12})."),
"turns_on_maker": ("y", f"Max exposes Manticore, frees its beings and \"forces Renfro to get the antigen\"; Alec and Joshua take on the X7 guards ({D1})."),
"creation_used": ("y", f"Max is held, bred and tested, and Zack's organs are harvested: \"You are nothing but meat to me.\" ({D1})."),
"creation_rejected": ("y", f"The escaped transgenics, many of them children, are hunted as a class: \"those who report to the rendezvous are massacred\" ({D2})."),
"truth_out": ("y", f"The secret facility is revealed by broadcast: \"Your location has been revealed. Your secret is out.\" (cache/opus/texts/tt0554569.txt.gz)."),
"origin_learnt": ("y", f"White tells Max what is in her genes: \"Would you be surprised if I told you that you didn't have any junk DNA?\" ({D2})."),
"blood_tie_tested": ("n", "The DNA match that leads to Ben solves a murder; Alec already knew he had a twin."),
"character_on_trial": ("u", f"After Ben became a killer his twin Alec was sent to Psy-Ops: \"They wanted to make sure it wasn't genetic\", but this is only backstory in passing ({D1})."),
"inherited_illness": ("u", f"A younger copy of Max has late-stage progeria and \"her DNA is identical to yours\", so Max may carry it, but it is not shown as passed down ({D1})."),
"cure_sought": ("y", f"Max pays scientists for a cure (\"Luring the virus into a protein dead end\", {D12}) and Joshua's antibodies save Logan ({D17})."),
"project_destroyed": ("y", f"Manticore is burnt by its own director: \"We're cauterising the site.\" (cache/opus/texts/tt0554569.txt.gz)."),
"maker_falls": ("y", f"Renfro, head of Manticore, \"takes a fatal bullet pushing Max aside\" ({D1})."),
"creation_dies": ("y", f"Returning transgenics \"are massacred\" ({D2}), and a captured one \"is shot dead, on camera\" ({D17})."),
"creation_free": ("y", f"The rescued children get passports \"to cross into Canada\" ({D2}) and the gilled pair \"swim away together\" ({D8})."),
}, "The central step, two lovers kept apart because a virus makes her touch deadly to him until she leaves him, is not covered.")
K, KD, KW = "cache/opus/texts/tt4404474.txt.gz", "works/dossiers/tt4404474.md", "works/sources/tt4404474/wikipedia_de.txt"
M["tt4404474"] = ({
"being_made": ("n", "Nobody makes a new being."),
"being_altered": ("y", f"Leo turns his schoolmates into zombies on purpose: \"I mixed the drops into my pork ... One bite was enough to get infested.\" ({K})."),
"self_experiment": ("n", "Leo does not infect himself."),
"germ_made": ("y", f"Kraemer says \"The virus is from you!\" and Leo answers \"A few tests proved that the virus worked perfectly\" ({K})."),
"breeding_plan": ("n", "No plan about births or heredity."),
"for_loved_one": ("n", "Leo does it to have friends and win Perle, not to save or replace a loved one."),
"warning_ignored": ("n", "He works in secret, so nobody objects beforehand."),
"creation_loose": ("n", "The zombies roam a school under quarantine; they are not freed and do not break out."),
"germ_loose": ("y", f"\"A mysterious virus has spread at the Friedrich Hebbel School.\" ({K})."),
"creation_harms": ("u", f"The zombies besiege the healthy pupils and seize Leo (\"Leo wird von Zombies gepackt\", {KW}), but it turns out \"They were never after us to eat us!\" ({K})."),
"turns_on_maker": ("u", f"The zombies seize Leo, who made them (\"Leo wird von Zombies gepackt\", {KW}), but they do not hurt him and he may have let them: \"I think he fell on purpose\" ({K})."),
"creation_used": ("n", "Leo teaches them back to health; they are not held, tested on or exploited by him."),
"creation_rejected": ("n", "The police shut the building as for an illness and the healthy pupils fear the infected, but nobody hunts or hurts the infected."),
"truth_out": ("y", f"\"At the end it turns out that Leo himself infected his schoolmates\" ({KD})."),
"origin_learnt": ("n", "Nobody learns of their own origin or genes."),
"blood_tie_tested": ("n", "No kinship is in question."),
"character_on_trial": ("n", "The film is about labels put on people, not about genes or blood."),
"inherited_illness": ("n", "The illness is an infection."),
"cure_sought": ("y", f"Leo heals them by teaching: \"when you teach them shit, their brain cells reproduce again\" ({K})."),
"project_destroyed": ("n", "No laboratory or work is destroyed."),
"maker_falls": ("n", "Leo gets away with it as a hero; the one arrested, Kraemer, is innocent."),
"creation_dies": ("n", "The infected are cured."),
"creation_free": ("u", f"The infected end cured and back among the others, \"smarter and more motivated than before\", but as ordinary pupils again, not as altered beings who are accepted ({K})."),
}, "The main step, the maker causing the epidemic in order to play the saviour and framing an innocent man for it, is not covered.")
F, T = "works/sources/tt17079354/fandom_1.txt", "cache/opus/texts/tt17079354.txt.gz"
M["tt17079354"] = ({
"being_made": ("y", f"T'Illups comes from an accident, but he then makes hybrids on purpose: \"Soon the entire *bleep* crew will be a Tuvix army!\" ({F})."),
"being_altered": ("y", f"He fuses the captain and Migleemo against their will, \"catching Freeman and Migleemo in the beam\" ({F})."),
"self_experiment": ("n", "T'Illups does not change himself."),
"germ_made": ("n", "The macrovirus is an old natural one that had lain dormant on Voyager."),
"breeding_plan": ("n", "No plan about births or heredity."),
"for_loved_one": ("n", "He makes the hybrids as allies to protect himself."),
"warning_ignored": ("y", f"T'Lyn says \"I caution against socializing with the organism\" and is not heeded, and Freeman cries \"No, wait!\" before being fused ({T})."),
"creation_loose": ("n", "T'Illups is never confined before he takes over the ship, and the hybrids do not get out of the brig."),
"germ_loose": ("y", f"The macrovirus wakes, seizes Boimler, escapes the bridge and \"knocks over an alcove, crushing Tweekle\" ({F}); a side plot."),
"creation_harms": ("y", f"T'Illups has \"taken Migleemo hostage\" and the hybrids take over the mess hall to seize more crew ({F})."),
"turns_on_maker": ("n", "T'Illups has no maker, and the hybrids he makes obey him."),
"creation_used": ("y", f"T'Lyn \"beams them all to the brig, combined into one singular organism\", where they are held and worked on ({F})."),
"creation_rejected": ("n", "He is treated kindly and only fears being killed; the crew acts against him after he has attacked."),
"truth_out": ("y", f"Freeman wants to act \"before T'Illups potentially finds out about what Janeway did to Tuvix\", and he finds out ({F})."),
"origin_learnt": ("y", f"In front of him the nurse explains that he was merged by the flower: \"And that's how T'Illups was born.\" ({T})."),
"blood_tie_tested": ("n", "No kinship is in question."),
"character_on_trial": ("n", "Personality traits serve to tell the crew apart; nobody asks whether they come from genes."),
"inherited_illness": ("n", "No inherited illness."),
"cure_sought": ("y", f"Tendi and T'Lyn undo the fusion by genetic means: \"If I isolate genetic code and you mark their personalities... We can get everyone back.\" ({T})."),
"project_destroyed": ("u", f"T'Lyn \"take[s] control of the transporters\" and stops the making of hybrids, but there is no laboratory or programme as such ({F})."),
"maker_falls": ("y", f"T'Illups, maker of the hybrids, is caught in the beam, merged into the mass in the brig and then separated out of existence ({F})."),
"creation_dies": ("y", f"T'Illups and the hybrids cease to exist when the crew is separated, which the story itself calls killing (\"Janeway straight up murdered Tuvix\"), though by then they are \"a non-sentient blob of meat\" ({T})."),
"creation_free": ("n", "No hybrid remains; only the original crew comes back."),
}, "")
stories = [s for s in json.loads((H.parent / "stories.json").read_text()) if s["reader"] == "r2"]
out = []
for s in stories:
    moves, missing = M[s["imdb_id"]]
    assert set(moves) == set(MOVES) and len(MOVES) == 23
    out.append({**{k: s[k] for k in ("imdb_id", "title", "story")},
                "moves": {m: {"mark": {"y": "yes", "n": "no", "u": "unsure"}[moves[m][0]], "why": moves[m][1]} for m in MOVES},
                "missing_plot": missing})
(H / "marks.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
back = json.loads((H / "marks.json").read_text())
assert len(back) == 5
for o in back:
    for w in ("yes", "unsure"):
        print(o["title"], w, ":", ", ".join(m for m, v in o["moves"].items() if v["mark"] == w))
