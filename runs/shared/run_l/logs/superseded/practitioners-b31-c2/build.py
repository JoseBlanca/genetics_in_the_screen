"""Build and check tt3148266.practitioners.json."""
import json
from pathlib import Path

ONLY = "fixation warmth mental_state manner practical_sense life_outside_work method works_with".split()
ORDER = ("capacity fixation overreach attitude_to_own_work warmth mental_state manner practical_sense "
         "life_outside_work method works_with organisation fate fate_as remorse redemption").split()
ENDS = {"fate", "fate_as", "remorse", "redemption"}
ALLOWED = {
    "capacity": "scientist clinician parent authority other", "fixation": "balanced obsessive",
    "overreach": "measured overreaching", "attitude_to_own_work": "committed doubting regretful",
    "warmth": "warm cold", "mental_state": "sound unstable", "manner": "conventional eccentric",
    "practical_sense": "practical unworldly", "life_outside_work": "balanced sacrificed work_only",
    "method": "rigorous intuitive", "works_with": "alone team",
    "organisation": "independent heads aligned against coerced", "fate": "downfall success unchanged mixed",
    "fate_as": "punishment reward neither", "remorse": "shown none", "redemption": "redeemed not_redeemed"}
records = []


def rec(p, unit, changes=(), **kw):
    cap = kw["capacity"][0]
    traits, ev = {}, {}
    for t in ORDER:
        if t in kw:
            traits[t], ev[t] = kw[t]
            assert traits[t] in ALLOWED[t].split(), (p, unit, t)
        elif t in ONLY and cap not in ("scientist", "clinician"):
            traits[t] = "not_applicable"
        elif cap == "other" and t in ("overreach", "attitude_to_own_work", "organisation"):
            traits[t] = "not_applicable"
        else:
            traits[t] = "not_shown"
    if cap not in ("scientist", "clinician"):
        assert not set(ONLY) & set(kw), (p, unit)
    ch = []
    for t, to, when, e in changes:
        assert t not in ENDS and to in ALLOWED[t].split() and traits[t] not in ("not_applicable", to)
        ch.append({"trait": t, "to": to, "when": when, "evidence": e})
    records.append({"participant": p, "unit": unit, "traits": traits, "evidence": ev, "changes": ch})


V, O, C, S, J, W = (
    "The virus", "Olivia and the Messengers", "The search for a cure",
    "Jones's serum and test subjects", "Jennifer and the asylums", "What made the Witness")
E13, E112, E21, E28, E39, E41, E45 = (
    'Ep 1.3 "Cassandra Complex"', 'Ep 1.12 "Paradox"', 'Ep 2.1 "Year of the Monkey"',
    'Ep 2.8 "Lullaby"', 'Ep 3.9 "Thief"', 'Ep 4.1 "The End"', 'Ep 4.5 "After"')

rec("JC", V,
    capacity=("other", "A scavenger sent through time; with Cassie he burns the remains and the vials, and in 2018 they steal the last sample and release it [enrich_1]"),
    fate=("success", "Erased from time, he wakes on a beach, put back by Jones's changed program, and finds Cassie again at the farmhouse [tt8400858: series enrich_1]"),
    fate_as=("reward", "\"their hard-earned happy ending\" [tt8400858: series enrich_1]"),
    redemption=("redeemed", "After releasing the plague he runs the program that erases himself, and the virus ceases ever to have existed; he is then given back his life [enrich_1]"))

rec("CR", V,
    changes=[
        ("fixation", "obsessive", "season 2, back from eight months in the future", "She means to kill Jennifer to prevent the plague, wants to kill Ramse and uses his child to make him talk [tt4520928 enrich_1] [tt4700858 enrich_1]"),
        ("attitude_to_own_work", "doubting", "when told the plague must be released (4.9)", "\"This whole mission has been about saving 7 billion people, not killing them. You can't ask me to do this.\" [dialogue: tt7067018]; she does it \"reluctantly\" [series enrich_1]"),
        ("warmth", "cold", "from the end of season 1 into season 2", "\"officially been hardened by the events of the last season\" [tt4189068 enrich_1]; keeps Ramse from his son until he talks [tt4700858 enrich_1]")],
    capacity=("scientist", "CDC virologist: traces the monkeys used to grow the virus (\"clinical virology, Not zoonosis\") and tells Cole how to destroy it [dialogue: tt4146402] [dialogue: tt4136010]; releases the last sample in 2018 [enrich_1]"),
    fixation=("balanced", "\"You can't just walk in there and murder someone.\" [dialogue: tt4135892]; she cannot kill Peters even though he could remake the virus and begs her to [tt4146402 enrich_1]"),
    attitude_to_own_work=("committed", "Tells a room of doctors the unwelcome need to prepare [dialogue: tt4135892]; goes on hunting the virus at the CDC: \"Trying to stop a plague that you created\" [dialogue: tt4136010]"),
    warmth=("warm", "\"warm and caring, with a boundless respect for human life\" [enrich_2]; to the wounded Cole, \"Shh, shh, shh, gentle\", \"I'm right here\" [dialogue: tt4135892]"),
    mental_state=("sound", "She lost her practice \"when everyone thinks you're a lunatic\" [dialogue: tt4135892], but the plague she warned of is real [enrich_1]"),
    life_outside_work=("sacrificed", "Gives up partner and practice for the search [enrich_1]"),
    organisation=("aligned", "Serves the aim of Project Splinter as her own: \"This whole mission has been about saving 7 billion people\" [dialogue: tt7067018]"),
    fate=("success", "In the new history she has her career as a doctor back and finds Cole again [dialogue: tt8400858] [series enrich_1]"),
    fate_as=("reward", "\"their hard-earned happy ending\" [tt8400858: series enrich_1]"),
    remorse=("shown", "In her recording: \"But we are the true architects of the plague.\" [dialogue: tt8400858]"),
    redemption=("redeemed", "She stops the Red Forest countdown and gives up Cole so that time can be mended; the plague is undone and she is given her life back [tt8400858: series enrich_1]"))

rec("CR", O,
    capacity=("other", "Seeks out Kirschner to destroy his \"sample\", disputes immunity with him, and finally pushes Olivia into the machine's beam; she does none of the making or testing [tt5248862 enrich_1] [dialogue: tt5248862] [tt8400858: series enrich_1]"),
    fate=("success", "She destroys Olivia, stops the Red Forest and is reunited with Cole in the new history [tt8400858: series enrich_1]"),
    fate_as=("reward", "\"their hard-earned happy ending\" [tt8400858: series enrich_1]"))

rec("CR", C,
    capacity=("scientist", "Leads the search for a vaccine at the CDC in 2017 [tt4129690 enrich_1]"),
    attitude_to_own_work=("doubting", "\"You always said a cure was impossible.\" \"I had to try. I know.\" [dialogue: tt4129690]"),
    works_with=("team", "What remains of the CDC is looking for a vaccine; she speaks of \"our research\" [tt4129690 enrich_1] [dialogue: tt4129690]"),
    organisation=("aligned", "Speaks for the CDC on television: \"We won't stop until we have one\" [dialogue: tt4129690]"),
    fate=("downfall", "Exhausted and infected, she dies of the plague in Cole's arms, with no vaccine [tt4129690 enrich_1]"),
    fate_as=("neither", "She dies at her post of the plague that is killing everyone [tt4129690 enrich_1]"))

rec("CR", S,
    capacity=("clinician", "Cleans and sews the traveller Cole's bullet wound and tends him for three days [tt4135892 enrich_1] [dialogue: tt4135892]"),
    attitude_to_own_work=("committed", "\"I just want to heal people. Fix things.\" [dialogue: tt4135960]"),
    warmth=("warm", "\"Shh, shh, shh, gentle\", \"I'm right here\"; \"You need time to recover.\" [dialogue: tt4135892]"),
    works_with=("alone", "Treats Cole by herself in a hotel room, without a hospital, at his demand [tt4135892 enrich_1] [dialogue: tt4135892]"))

rec("CR", J,
    capacity=("clinician", "Has Jennifer stop her antipsychotic medicines, sets off her visions, then gives the medicines back [dialogue: tt4866406] [tt4866406 enrich_1]"),
    warmth=("warm", "Comforts Jennifer when the memory of the drowning comes, and stays in 2016 to look after her [tt4866406: series enrich_1]"),
    works_with=("alone", "Interrupts the treatment on her own, away from Jennifer's doctor, at the family's summer house [tt4866406 enrich_1] [dialogue: tt4866406]"),
    organisation=("aligned", "Goes to Jennifer for the mission, which needs the names of the other Primaries [tt4866406 enrich_1]"),
    redemption=("redeemed", "Undoes the interruption by returning the medicines: \"You deserve to be sane\" [dialogue: tt4866406]"))

rec("CR", W,
    capacity=("other", "The captive mother of the Witness, who later takes his manuscript to a psychologist for an opinion [tt5964102: series enrich_1] [tt6165742: series enrich_1]"),
    fate=("mixed", "She saves her son, who escapes with one of the Army, but shoots Deacon down to do it and is hunted by her own team [tt6165742: series enrich_1]"),
    fate_as=("reward", "The boy lives because she steals a travelling machine and stops Deacon [tt6165742: series enrich_1]"))

rec("CR", E13,
    changes=[("mental_state", "unstable", "as the epidemic grows, before the tests come back", "\"has a breakdown and is relieved of duty\" [series enrich_1]; \"becoming more and more paranoid\" [enrich_2]")],
    capacity=("clinician", "Doctor in the field clinic treating the fever in Haiti [enrich_1]"),
    fixation=("obsessive", "To stop the plague she fears, wants anyone who leaves shot: \"If anyone tries, tell the cops to shoot them\" [dialogue]"),
    attitude_to_own_work=("committed", "Goes to Haiti though Aaron begs her not to, and faces down an armed man in the clinic [enrich_1]"),
    mental_state=("sound", "Early on she faces down the armed father and brushes off praise for it [enrich_1]"),
    method=("intuitive", "Sure that this is the plague she was warned of before the tests, which show a known river fever [enrich_1]"),
    works_with=("team", "Works in the clinic with Jules, Henri and the team, who argue over quarantine [enrich_1] [dialogue]"),
    fate=("mixed", "Relieved of duty and sent home in tears; a year later invited back, she decides to rejoin the CDC [enrich_1]"),
    fate_as=("punishment", "Jules, horrified by her demand for deadly force, relieves her: \"Thank God nobody listened to you\" [enrich_1] [dialogue]"))

rec("CR", E112,
    capacity=("clinician", "Directs Cole's resuscitation by telephone and draws the boy's blood for the cure [enrich_1]"),
    attitude_to_own_work=("committed", "Cole has given up and Cassie has not; she goes on until a cure is found [enrich_1]"),
    warmth=("warm", "Calms a frightened layman step by step; tells the father the truth and lets him see for himself before asking for the blood [enrich_1] [dialogue]"),
    works_with=("team", "She and Jones reason out the cure together from the analysis of the blood [enrich_1] [dialogue]"),
    organisation=("independent", "Treats Cole in secret, on her own account, outside any hospital [enrich_1]"),
    fate=("success", "Cole, whom she has fought to save, gets up cured [enrich_1]"),
    fate_as=("reward", "The cure comes from her refusal to give up: she finds Jones, wins her over and gets the blood [enrich_1]"))

rec("CR", E21,
    capacity=("clinician", "\"I'm a doctor.\" Recognises Deacon's Wilson's disease from jaundice, shakes and a ring in the eye [dialogue]"),
    warmth=("cold", "Uses the diagnosis as a price, treatment for an alliance, and ends ready to kill Jennifer [enrich_1]"),
    works_with=("alone", "Makes the diagnosis by herself as a prisoner, from what she can see [enrich_1] [dialogue]"),
    fate=("success", "With Deacon's help the Messengers are attacked and she gets free, back to 2016 [enrich_1]"),
    fate_as=("reward", "Her escape turns on the bargain she made from her diagnosis [enrich_1]"))

rec("CR", E28,
    capacity=("clinician", "Diagnoses Hannah's bacterial meningitis, treats and later revives her [enrich_1]"),
    attitude_to_own_work=("committed", "Challenges the refuge's rule, \"You've stopped treating the sick?\", and treats the child all the same [dialogue] [enrich_1]"),
    method=("rigorous", "Sees that a fever moving between 107 and 105 and pain from light do not fit the plague, and corrects the diagnosis [dialogue] [enrich_1]"),
    works_with=("alone", "She alone notices, treats and revives the girl; no other clinician takes part [enrich_1]"),
    fate=("success", "The child is saved, the repeating day ends and they return to 2044 [enrich_1]"),
    fate_as=("reward", "Her right diagnosis and the plan to save Hannah in secret are what end the loop [enrich_1]"))

rec("CR", E39,
    capacity=("clinician", "Hospital doctor who has just lost her first patient on a night with \"200-plus people in the ER\" [dialogue]"),
    attitude_to_own_work=("doubting", "\"We can call ourselves healers all we want, but all we're really doing is just fighting the clock. And it always wins.\" [dialogue]"))

rec("CR", E41,
    capacity=("clinician", "Restarts Jones's heart with adrenaline and compressions [dialogue]"),
    works_with=("alone", "Hannah and the others look to her alone to treat Jones [dialogue]"))

rec("CR", E45,
    capacity=("clinician", "Works on the poisoned Cole after the injection until he breathes [series enrich_1] [dialogue]"),
    warmth=("warm", "\"Come on, breathe.\" \"Don't leave me.\" [dialogue]"),
    fate=("success", "Cole, whom she went back in time to save, gasps and lives [dialogue]"),
    fate_as=("reward", "She has herself sent back earlier for him and works on him until he breathes [dialogue]"))

DIES = ("mixed", "She sees time restored and changes the program so that Cole can live, but dies [enrich_1]")
DIES_AS = ("reward", "Cole's return is the fruit of her own last work, done against the design of the weapon [tt8400858: series enrich_1]")
rec("KJ", V,
    capacity=("authority", "Head of Project Splinter: sends Cole to stop the virus, and reads the Primaries' message that leads to its release [enrich_1] [tt7067018: series enrich_1]"),
    organisation=("heads", "Leader of Project Splinter, whose mission she sets [tt4135892: series enrich_1]"),
    fate=DIES, fate_as=DIES_AS)

rec("KJ", O,
    capacity=("scientist", "Has her laboratory analyse Olivia: \"Run a full battery on her. Blood, saliva, hair, skin, everything.\" [dialogue: tt6165682]"),
    warmth=("cold", "Orders the tests on a prisoner, then has her torn in and out of existence over and over in the machine [dialogue: tt6165682] [tt6165682: series enrich_1]"),
    works_with=("team", "Her scientists run the tests and report the genome and the dormant virus [dialogue: tt6165682]"),
    organisation=("heads", "Head of Project Splinter, she orders the tests and decides what is done with the prisoner [tt6165682: series enrich_1]"),
    fate=DIES, fate_as=DIES_AS)

rec("KJ", C,
    capacity=("scientist", "Worked on the cure for about twenty years; judges Foster's vaccine for her staff and burns the page of his research that shows a cure [dialogue: tt4131526] [tt4129690 enrich_1]"),
    fixation=("obsessive", "To undo the plague, \"the only true cure\", she will take the core \"By any means necessary\"; she kills Foster and many die in the assault [dialogue: tt4131526] [tt4129690 enrich_1]"),
    warmth=("cold", "Talks of art and life with Foster, then shoots him dead, unarmed, in his office [tt4129690 enrich_1]"),
    organisation=("heads", "Head of Project Splinter, which she sets against Spearhead's work [tt4129690 enrich_1]"),
    fate=("success", "Foster is dead, the core is taken and Cole is back in 2043 [tt4129690 enrich_1]"),
    fate_as=("neither", "The gain is left in question: \"Did she do all of this just to get her daughter back or is her mission greater than that?\" [tt4129690 enrich_1]"),
    remorse=("none", "Burns the evidence of a cure alone and tells no one, having told her staff \"Foster lied\" [tt4129690 enrich_1] [dialogue: tt4129690]"),
    redemption=("not_redeemed", "Hides the proof of the cure and makes no amends; Ramse says that she sacrificed lives on a lie [tt4129690 enrich_1]"))

rec("KJ", S,
    changes=[("attitude_to_own_work", "regretful", "after the machine runs wild and Sam and Eckland are lost (2.7)", "Of the fault: \"No... it's mine\", \"And for this, there is a solution.\" [dialogue: tt5210560]")],
    capacity=("scientist", "Remade the serum \"using my own DNA as a template\" and sent test subjects through the machine [dialogue: tt7013660]"),
    fixation=("obsessive", "\"Sending men to their deaths?\" \"Yes.\" \"In saving my daughter, I'll save the world.\" [dialogue: tt7013660]"),
    overreach=("overreaching", "Warned that the trials would send men to their deaths, she went ahead, and sixteen died [dialogue: tt7013660]"),
    attitude_to_own_work=("committed", "\"completely necessary to finish the project\" [dialogue: tt4135960]"),
    warmth=("cold", "\"They were experiments. Specimens sent through time.\" [dialogue: tt4135960]"),
    works_with=("team", "Runs the project with fellow scientists: \"A scavenger we put in the machine\", \"Before we perfected our tether\" [dialogue: tt5210560]"),
    organisation=("heads", "Head of the time-travel project [tt4135960 enrich_1]"),
    remorse=("shown", "\"You don't think I felt the pain of those men?\" [dialogue: tt4135960]; later tells Cole of the sixteen dead without excuse: \"The machine tore them apart.\" [dialogue: tt7013660]"))

rec("KJ", W,
    capacity=("other", "Sends the team to 1953 to kill the boy Athan and locks Cassie up; does no genetic or psychological work [tt6165742: series enrich_1]"),
    fate=("downfall", "Her plan to kill the Witness fails: the boy escapes, and Cassie and Cole go after him against the team [tt6165742: series enrich_1]"),
    fate_as=("neither", "The plan is undone by Cassie, who shoots Deacon to save her son [tt6165742: series enrich_1]"))

rec("KJ", E112,
    capacity=("clinician", "Analyses Cole's blood, finds what is killing him and works out the cure [enrich_1] [dialogue]"),
    warmth=("cold", "\"I'm not good with people\", \"Our bodies were built to die\" [dialogue]; \"had little bedside manner\" [enrich_1]"),
    works_with=("team", "She and Cassie, a doctor, reason out the cure together [enrich_1] [dialogue]"),
    organisation=("independent", "A young physicist helping on her own account: made to listen at gunpoint, then drawn in by the pages of her own research [enrich_1]"),
    fate=("success", "The cure works, and she decides to keep her baby [enrich_1]"),
    fate_as=("neither", "Keeping the child is her change of mind, not shown as earned by the cure [enrich_1]"))

rec("KJ", E21,
    capacity=("clinician", "Operated on Cassie's gunshot wound, \"crudely. I'm afraid surgery is not my strong suit\" [dialogue]"),
    fate=("mixed", "Freed from the Messengers and alive, but her machine has exploded and needs months to mend [enrich_1]"),
    fate_as=("neither", "Both come from the attack by Deacon, his men and Cassie, not from her surgery [enrich_1]"))

rec("KJ", E28,
    capacity=("other", "The patient's mother at the bedside in 2020; the older Jones orders her own past self killed [enrich_1]"),
    fate=("success", "In 2044 she is taken to her grown daughter, whom she believed dead [enrich_1]"),
    fate_as=("neither", "Hannah was saved in secret by Cassie and Cole and brought up by the Daughters [enrich_1]"))

rec("KJ", E41,
    capacity=("other", "Here the patient: her heart stops and Cassie restarts it [dialogue]"),
    fate=("mixed", "The facility escapes through time by her plan, but she has taken a fatal dose of radiation [series enrich_1] [dialogue]"),
    fate_as=("reward", "The escape is her own plan, carried out knowing the price: \"The radiation will kill you.\" \"Not today.\" [dialogue]"))

rec("JG", V,
    changes=[("attitude_to_own_work", "doubting", "in New York with the vial, 2016 (2.1)", "She wants someone to stop her, and asks a man and then Cole to kill her [tt4520928 enrich_1]; Cole talks her out of releasing it by kindness [tt4700858 enrich_1]")],
    capacity=("authority", "Head of Markridge: announces de-extinction and takes the virus on a tour of twelve cities [tt4189068 enrich_1]"),
    overreach=("overreaching", "\"Through genetic manipulation... we will give new birth To what man has so arrogantly made extinct\"; \"This year, the dodo. Next year, the unicorn\" [dialogue: tt4189068]"),
    attitude_to_own_work=("committed", "Of her promise, \"Of course I am. I'm not a liar\" [dialogue: tt4189068]; boards the plane with \"work to finish\" [tt4189068 enrich_1]"),
    organisation=("heads", "Chief executive of Markridge, which she has taken over [tt4189068 enrich_1] [tt4189062 enrich_1]"))

rec("LG", V,
    capacity=("authority", "Head of Markridge, \"just a numbers guy\": buys the ancient body from which his company makes the virus [dialogue: tt4135892] [tt4188922 enrich_1] [enrich_4]"),
    overreach=("overreaching", "\"markridge is less than ten years away From human cloning\"; boasts of his scientist, \"He plays god, and quite convincingly.\" [dialogue: tt4188922] [dialogue: tt4135892]"),
    attitude_to_own_work=("committed", "Shows his scientist off to guests: \"Scientists will be your rock stars, Like this guy.\" [dialogue: tt4135892]"),
    organisation=("heads", "Chief executive of the Markridge Group [tt4135892 enrich_1]"),
    fate=("downfall", "Shot dead by Cole [tt4135892 enrich_1]"),
    fate_as=("punishment", "Cole kills him to stop the plague, as Goines plans to cut him up [tt4135892 enrich_1] [dialogue: tt4135892]"))

rec("OP", V,
    changes=[
        ("attitude_to_own_work", "regretful", "found in the Army's laboratory after remaking the virus (1.10)", "\"I could just make it again. I'm too dangerous alive\"; he begs Cassie to kill him [dialogue: tt4146402] [tt4146402 enrich_1]"),
        ("organisation", "coerced", "taken by the Army (1.10)", "Remakes the virus because the Army holds his husband [tt4146402: series enrich_1]"),
        ("organisation", "against", "at the press conference (2.9)", "Goes on air \"to tell the truth about the Markridge Group\" [dialogue: tt5248858]")],
    capacity=("scientist", "\"Yes, we manipulated its DNA for covert targeted weaponization\"; maker of the virus [dialogue: tt4136010] [enrich_1]"),
    overreach=("overreaching", "Redesigned an ancient virus into \"the deadliest ever created\" [dialogue: tt4136010]; \"He plays god, and quite convincingly.\" [dialogue: tt4135892]"),
    attitude_to_own_work=("committed", "Presents the weapon to the CIA, its origin, change and killing time, in an even, technical account [dialogue: tt4136010]"),
    organisation=("aligned", "Briefs the CIA on the weapon \"which we genetically modified at Markridge\" [dialogue: tt4136010]"),
    fate=("downfall", "Loses his husband to the Army and is killed by a bomb as he begins to tell the truth [tt4146402 enrich_1] [tt5248858 enrich_1]"),
    fate_as=("punishment", "Killed by those for whom he remade the virus, after being told \"You're the reason the world dies, Peters.\" [tt5248858 enrich_1] [dialogue: tt5248858]"),
    remorse=("shown", "Asks to be killed for what he can make [dialogue: tt4146402]; admits \"I gave him the virus\" and works on a vaccine against it [dialogue: tt5248858]"),
    redemption=("not_redeemed", "His vaccine dies with him and the bomb cuts off his confession; the Army already has the virus [tt5248858 enrich_1]"))

rec("OP", C,
    capacity=("scientist", "\"It's a vaccine... for the virus. It's still theoretical\" [dialogue: tt5248858]"),
    attitude_to_own_work=("committed", "In hiding as a janitor he works at night on the vaccine: \"I needed to find a place with the right equipment.\" [dialogue: tt5248858]"),
    works_with=("alone", "Works by himself at night, in secret, on a hospital's equipment [dialogue: tt5248858]"),
    organisation=("independent", "In hiding under his brother's name, he works on the vaccine for nobody else [dialogue: tt5248858]"),
    fate=("downfall", "A bomb kills him as he begins to speak, and the vaccine is lost with him [tt5248858 enrich_1]"),
    fate_as=("punishment", "Dies at the hands of those for whom he remade the virus: \"You're the reason the world dies, Peters.\" [tt5248858 enrich_1] [dialogue: tt5248858]"),
    remorse=("shown", "Admits \"I gave him the virus\", seeks a vaccine against it and goes on air to tell the truth [dialogue: tt5248858]"),
    redemption=("not_redeemed", "The amends come too late: the Army already has the virus and he dies with the vaccine unfinished [tt5248858 enrich_1] [dialogue: tt5248858]"))

rec("KI", O,
    capacity=("scientist", "Made the child Olivia from the eggs of a woman the Witness sent: \"I used her eggs as research.\" [dialogue: tt5248862]"),
    fixation=("obsessive", "Went on with his eugenics through the camps he calls \"Horrible\": \"It was my purpose, a means to an end\" [dialogue: tt5248862]"),
    overreach=("overreaching", "\"those who are bred, created, they would be stronger, faster, immune to all disease\" [dialogue: tt5248862]"),
    attitude_to_own_work=("committed", "\"It was my purpose, a means to an end, for the good of the world.\" [dialogue: tt5248862]"),
    warmth=("cold", "Calls the child \"The sample\", keeps her in a box and warns \"Do not be weakened by sympathy.\" [dialogue: tt5248862]"),
    organisation=("aligned", "Wears the sign of the Witness, whose cause he serves and who sent him the woman [tt5248862 enrich_1] [dialogue: tt5248862]"),
    fate=("downfall", "The Army takes the girl and he is killed [tt5248862 enrich_1]"),
    fate_as=("punishment", "Hunted for war crimes, he dies when the woman whose eggs he used comes with the Army for the child [tt5248862 enrich_1]"),
    remorse=("shown", "Sobs \"Horrible\" over the camps [dialogue: tt5248862]"),
    redemption=("not_redeemed", "\"Didn't stop you\", he is told; he offers up his creation only to save his own life [dialogue: tt5248862]"))

rec("FO", C,
    capacity=("authority", "Colonel in command of Spearhead; directs the work on a vaccine [tt4131526 enrich_1]"),
    attitude_to_own_work=("committed", "\"This cure is not a memory. With your help, a vaccine could be a year away\"; refuses to give up the core that powers the work [dialogue: tt4131526] [tt4131526 enrich_1]"),
    organisation=("heads", "Took Spearhead in a bloody coup and leads it [tt4131526 enrich_1]"),
    fate=("downfall", "Shot dead by Jones in his office, and his core taken [tt4129690 enrich_1]"),
    fate_as=("neither", "Killed unarmed for the core, though \"Foster had found a cure\" [tt4129690 enrich_1]"))

rec("EL", C,
    capacity=("scientist", "\"No, I'm a lab tech\", in Spearhead's laboratory working on the vaccine [dialogue: tt4131526]"),
    attitude_to_own_work=("committed", "Defends the cure against Jones's denial: \"I was there. I saw it\" [dialogue: tt4129690]"),
    warmth=("warm", "Left her band to protect her child, and teaches him to know blood cells [tt4131526 enrich_1] [dialogue: tt4131526]"),
    works_with=("team", "One of Foster's people engineering the vaccine in Spearhead's laboratory [tt4131526 enrich_1] [dialogue: tt4131526]"),
    fate=("downfall", "Spearhead falls and she goes into hiding [tt4129690 enrich_1]; soon after, a nervous soldier shoots her dead [tt4146402 enrich_1]"),
    fate_as=("neither", "Killed by a nervous soldier during the hunt for Ramse's stolen injections [tt4146402 enrich_1]"))

rec("KA", V,
    capacity=("other", "Formerly of Markridge, he lectures against bioengineering and tells of Jennifer's planned release; does no genetic work here [tt4520928: series enrich_1] [dialogue: tt4520928]"),
    fate=("downfall", "Shot by Cole [tt4520928 enrich_1]"),
    fate_as=("punishment", "Cole shoots him when he means to hand Ramse over for his own safety from the plague [tt4520928 enrich_1]"))

rec("KA", E21,
    capacity=("clinician", "Cuts the tracker out of Ramse as \"stand-in surgeon\" [enrich_1]"),
    warmth=("cold", "Paralyses his patient to hand him over in exchange for his own safety [enrich_1]"),
    works_with=("alone", "Operates by himself in a hiding place [enrich_1]"),
    organisation=("independent", "Uses the operation for a private aim, his own safety when the plague comes [enrich_1]"),
    fate=("downfall", "Shot by Cole [enrich_1]"),
    fate_as=("punishment", "Shot after he paralysed Ramse and meant to hand him over [enrich_1]"),
    remorse=("none", "With Ramse paralysed he goes on with the plan to trade him [enrich_1]"),
    redemption=("not_redeemed", "Makes no amends to his patient before he is shot [enrich_1]"))

rec("MG", W,
    capacity=("other", "Member of the Army charged with keeping the pregnant Cassie in good health until the birth, which she attends [tt5964102: series enrich_1] [dialogue: tt5964102]"),
    fate=("downfall", "Killed by Cassie in 1953 [tt6165742: series enrich_1]"),
    fate_as=("punishment", "Killed by the mother she held captive and whose child she claimed [tt5964102: series enrich_1] [tt6165742: series enrich_1]"))

rec("CE", W,
    capacity=("clinician", "A psychologist who profiles the unknown author from his manuscript [dialogue: tt6165742]"),
    warmth=("warm", "Counsels a visitor in pain: \"You can make a bad thing and still be good.\" [dialogue: tt6165742]"),
    method=("rigorous", "\"Set aside the content... And approach it clinically\"; revises her first impression of psychosis after reading on [dialogue: tt6165742]"),
    works_with=("alone", "Makes the profile by herself, as a private consultation [dialogue: tt6165742]"),
    organisation=("independent", "\"I've consulted privately before.\" [dialogue: tt6165742]"),
    fate=("downfall", "Has a clotting disease she hides from her daughter, and dies that year [dialogue: tt6165742] [tt6165742: series enrich_1]"),
    fate_as=("neither", "She dies of an illness unrelated to her work [dialogue: tt6165742]"))

rec("JU", E13,
    capacity=("clinician", "Cassie's chief at the CDC, in charge of the clinic treating the fever in Haiti [enrich_1]"),
    fixation=("balanced", "Refuses deadly force to hold the quarantine, \"What are you, insane?\", and sends Cassie to rest [dialogue] [enrich_1]"),
    warmth=("warm", "Tells the shaken Cassie to go home and come to terms with her kidnapping, and later invites her back [enrich_1]"),
    method=("rigorous", "Goes by the tests, which identify a known fever, and not by Cassie's fear [enrich_1] [dialogue]"),
    works_with=("team", "Leads the clinic's team, with Cassie and Henri [enrich_1]"))

rec("HE", E13,
    capacity=("clinician", "Doctor treating the epidemic in Haiti; goes out for antibiotics for the patients [enrich_1]"),
    overreach=("measured", "\"You can't control nature… Nature doesn't break. It only bends\" [dialogue]"),
    attitude_to_own_work=("committed", "With his life in danger he bargains to treat the sick first [enrich_1]"),
    warmth=("warm", "Became a doctor because his sister died of measles, and puts his patients before his own safety [dialogue] [enrich_1]"),
    works_with=("team", "Works in the clinic with Cassie, Jules and the team [enrich_1]"),
    fate=("downfall", "Shot dead by Cole [enrich_1]"),
    fate_as=("neither", "Cole kills him to keep him from the Army [series enrich_1]"))

rec("EZ", E39,
    capacity=("clinician", "Looks after the poor in a London hospital in 1891 [enrich_1] [dialogue]"),
    attitude_to_own_work=("committed", "Robs the rich to buy medicines, and puts the hospital before Athan: \"I have patients to tend to. Those without warm beds.\" [enrich_1] [dialogue]"),
    warmth=("warm", "Gave up privilege \"to help those who had none\", and falls in love with Athan [dialogue] [enrich_1]"),
    fate=("downfall", "Dies of a clot, on the same day in every one of 607 attempts to save her [enrich_1]"),
    fate_as=("neither", "She always dies on that day whatever is done [enrich_1]; the clot was \"caused by the antibiotic he gave her\" [tt6165742 enrich_1]"))

doubts = [
    f"JC, {V}, capacity: other; a scavenger and traveller, no scientist, who destroys and later releases the virus; he orders nothing, so not authority.",
    f"JC, {V}, redemption: redeemed; alternative not_shown, because the release is presented as necessary, though Cassie calls them the architects of the plague.",
    f"CR, {V}, capacity: scientist; alternative other, because she makes nothing genetic: she traces, destroys and releases the virus with her virology.",
    f"CR, {V}, fixation: balanced with a change to obsessive; alternative no change, since her killing for the mission may be a hardening and not a fixation.",
    f"CR, {V}, redemption: redeemed; alternative not_shown, because the undoing is mainly Cole's act.",
    f"CR, {O}, capacity: other; a doctor who disputes with Kirschner and destroys his creature; in an episode of the arc (2.12) she also works as a nurse, which is not the field of this storyline.",
    f"CR, {C}, attitude_to_own_work: doubting; alternative committed, from her public words 'We won't stop until we have one'.",
    f"CR, {S}, capacity: clinician; alternative other, because she takes no part in Jones's trials: she treats the traveller's wound, and in 2.7 is Jones's patient.",
    f"CR, {J}, capacity: clinician; alternative other, because she has no psychiatric title, but she stops and restores the treatment.",
    f"CR, {J}, fixation: not_shown; alternative obsessive, because she interrupts Jennifer's treatment for the mission, but it is one act that she undoes.",
    f"CR, {J}, remorse: not_shown; alternative shown, if 'You deserve to be sane' is taken as regret.",
    f"CR, {W}, capacity: other; a doctor who here is captive mother and then brings the document to the psychologist; alternative parent, but she passes on no trait knowingly.",
    f"CR, {W}, fate: mixed; alternative not_shown, because the pursuit of her son goes on.",
    f"CR, {E13}, remorse: not_shown; alternative shown, because she apologises to Jules, but her order was not carried out and no harm came of it.",
    f"CR, {E112}, fixation: not_shown; alternative obsessive, because she forces Jones at gunpoint; one act, followed by persuasion.",
    f"CR, {E21}, fate: success; alternative not_shown, because the episode ends with Cole's gun raised against her.",
    f"CR, {E28}, warmth: not_shown; she saves the child but kills Jones and lets her grieve, so neither value holds for most of it.",
    f"CR, {E41}, attitude_to_own_work and remorse: not_shown; alternatives doubting and shown; her guilt ('I almost let Jones die. I wanted her to') is about a harm she did not do.",
    f"KJ, {V}, capacity: authority; alternative other or scientist; a physicist who directs the mission against the virus and does no genetic work on it.",
    f"KJ, {O}, capacity: scientist; alternative authority, because she orders the tests and her staff carry them out.",
    f"KJ, {O}, remorse: not_shown; the torture is done with the time machine, not through the work of the field.",
    f"KJ, {C}, capacity: scientist; alternative other, because her own research on the cure is past; in the story she judges and suppresses Foster's.",
    f"KJ, {C}, fate_as: neither; alternative reward, because she gets the core by her own acts.",
    f"KJ, {S}, warmth: cold; alternative not_shown, because she says that she felt the pain of those men.",
    f"KJ, {S}, redemption: not_shown; her final amends belong to 4.11, outside the storyline's episodes.",
    f"KJ, {W}, capacity: other; a physicist who orders the hunt for the boy, with no work of the field.",
    f"KJ, {E112}, capacity: clinician; alternative scientist, because she calls herself a physicist and devises an untried cure.",
    f"KJ, {E112}, organisation: independent; alternative coerced, because Cassie first holds her at gunpoint.",
    f"KJ, {E28}, capacity: other; a physicist, here the patient's mother; her wish to be killed is regret for the time machine, which is not the work of the field.",
    f"KJ, {E41}, capacity: other; a physicist, here the patient.",
    f"JG, {V}, overreach: overreaching; alternative not_shown, because it is not clear that she means her promise of de-extinction.",
    f"JG, {V}, fate: not_shown; alternative success, because she is alive in the last scenes, but the sources say little of where she ends.",
    f"LG, {V}, remorse: not_shown; alternative none, but he is killed before his company's virus does its harm.",
    f"OP, {V}, warmth: not_shown; alternative cold, because he talks of the captive Cole as 'a flesh-and-blood molecular computer', but he remakes the virus for his husband's sake.",
    f"OP, {V} and {C}, fate_as: punishment; alternative neither, because he is murdered while trying to do right.",
    f"KI, {O}, remorse: shown; alternative none, because he weeps over the camps but defends the work and still keeps the child in a box.",
    f"EL, {C}, fate: downfall; alternative not_shown, because her death falls in 1.10, just outside the storyline's episodes.",
    f"KA, {V}, capacity: other; a former Markridge scientist who only lectures and informs here.",
    f"KA, {E21}, organisation: independent; alternative aligned, because Wikipedia, by the dossier, has him still in the Army's pay.",
    f"MG, {W}, capacity: other; an Army member with no stated medical training; alternative clinician, because she watches over the pregnancy and attends the birth.",
    f"MG, {W}, fate_as: punishment; alternative neither, because the sources only report the killing.",
    f"CE, {W}, fate: downfall; alternative not_shown, because her death is reported, not shown.",
    f"HE, {E13}, fate_as: neither; alternative punishment, because he dies for what he knows from his work at Markridge.",
    f"EZ, {E39}, capacity: clinician; called both doctor and nurse, and she says that women are not admitted as doctors.",
]
proposals = [
    "A person listed for a unit where they do none of its field's work (CR and KJ in 'What made the Witness', KJ in 4.1 as patient) can only be `other`; a value for a scientist or clinician present in another role would keep them apart from lay people."]
out = {"imdb_id": "tt3148266", "coder": "practitioners-b31-c2", "records": records, "doubts": doubts, "proposals": proposals}
path = Path(__file__).resolve().parent.parent / "tt3148266.practitioners.json"
path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")

d = json.loads(path.read_text())
EXPECT = {"JC": 1, "CR": 13, "KJ": 9, "JG": 1, "LG": 1, "OP": 2, "KI": 1, "FO": 1, "EL": 1, "KA": 2, "MG": 1, "CE": 1, "JU": 1, "HE": 1, "EZ": 1}
got = {}
for r in d["records"]:
    got[r["participant"]] = got.get(r["participant"], 0) + 1
    assert list(r["traits"]) == ORDER
    assert set(r["evidence"]) == {t for t, v in r["traits"].items() if v not in ("not_shown", "not_applicable")}
assert got == EXPECT, got
assert len({(r["participant"], r["unit"]) for r in d["records"]}) == sum(EXPECT.values())
vals = [v for r in d["records"] for v in r["traits"].values()]
ns, na = vals.count("not_shown"), vals.count("not_applicable")
print(len(d["records"]), "records;", len(vals), "traits; not_shown", ns, f"{ns / len(vals):.1%};",
      "not_applicable", na, f"; not_shown of applicable {ns / (len(vals) - na):.1%}")
