# Snowpiercer (2020): enrichment

Sources used, in `works/sources/tt6156584/` (all enrich pages are from https://snowpiercer.fandom.com/wiki/):

- [wikipedia_en] https://en.wikipedia.org/wiki/Snowpiercer_(TV_series)
- [enrich_1] Cold_Treatment; [enrich_2] Mrs._Headwood; [enrich_3] Mr._Headwood; [enrich_4] Icy_Bob; [enrich_5] Josie_Wellstead; [enrich_6] Henry_Klimpt; [enrich_7] Doctor_Pelton; [enrich_8] Nima_Rousseau; [enrich_9] Gemini; [enrich_10] The_Drawers; [enrich_11] Liana_Layton; [enrich_12] Miss_Audrey; [enrich_13] Doctor_Kanu; [enrich_15] Melanie_Cavill; [enrich_16] Jinju_Seong (there is no 14)
- Episode pages are in each episode's own folder and named in its dossier.

Dialogue check: cache/opus/texts/<id>.txt.gz for the 30 episodes of seasons 1 to 3: all match (each compared with its plot; the deciding details are in the episode dossiers; S1E9 by the count of 37 dead, S3E2 by its own title). They rarely name the speaker. For S4E1 to S4E5 only a fan site's transcripts were found; they match, mostly without speakers.
Dialogue wanted: tt15155850, tt31805231, tt31867311, tt31805235, tt32020925, tt31805239, tt31805241, tt31805243, tt31805246, tt32020945 (all of season 4); tt32622481 (S1E0).

## The stories of each field

Every episode was compared with its wiki page, and seasons 1 to 3 also searched in the subtitles with the words of each field. Dossiers are in `episodes/<id>.md`.

| Story | Field | Kind | Episodes | Episode dossiers |
|---|---|---|---|---|
| The Drawers: people kept in drug-induced suspension | medical_research; medical | arc "The Drawers" | S1E1–E8; used again in S2E8, S3E3, S3E4, S3E9, S3E10 | tt6900132, tt8157204, tt8157206, tt8157208, tt8157210, tt8157212, tt8157214, tt8157216, tt11162544, tt15215394, tt14979996, tt15079028, tt15061636 |
| The Headwoods' cold treatment: Bob, Josie, Liana, Boki, Wilford | medical_research; medical; genetic from S3E4 on | arc "Cold treatment" | S2E1–E5, E8–E10; S3E4, E5, E8, E10; S4E1, E5–E10 | tt11146896, tt11165534, tt11165544, tt11165554, tt11170770, tt11162544, tt11162546, tt11162550, tt14979996, tt15215398, tt15127814, tt15061636, tt15155850, tt32020925, tt31805239, tt31805241, tt31805243, tt31805246, tt32020945 |
| Gemini tried on soldiers and captives | medical_research (in doubt) | arc "Gemini trials" | S4E3, E6, E7 | tt31867311, tt31805239, tt31805241 |
| Alex's donor conception; Nima on nature and nurture | reproductive; genetic (heredity) | episode | S4E9 | tt31805246 |
| Audrey's sessions | mind, profession not stated | arc "Nightcar sessions" | S1E2, S2E7, S3E7; S2E9 (confidences betrayed) | tt8157204, tt11162540, tt11162546, tt15127818 |
| Roche under Dr. Kanu | psychiatric | episode | S3E6 | tt14998038 |
| Poisoned Miles in the clinic; Josie's grafts; Wilford's heart; Liana's birth; Layton's coma; Boki's bullet | medical | cases within the episodes above | S1E7, S2E5, S3E4, S3E5, S3E7, S4E9 | tt8157214, tt11170770, tt14979996, tt15215398, tt15127818, tt31805246 |
| Melanie's geneticists; the rat and its nest | genetic (no act); nature_study (in doubt) | episode | S2E6 | tt11162538 |
| Alex's dove | nature_study (in doubt) | passing | S4E1, E3, E7 | tt15155850, tt31867311, tt31805241 |
| Pelton treats the wounded | medical | only a mention | S1E9 tt8157218 | none |
| "bovine cultures, a full genetics lab"; nobody else to be put in drawers | genetic, medical_research | only a mention | S1E10 tt8157220 | none |
| Ultrasound of Zarah | medical | only a mention | S3E1 tt13877192 | none |
| Asha examined; Mr. Headwood's death from influenza | medical | only a mention | S3E2 tt15215388 | none |
| Till dresses a wound | medical | only a mention | S4E2 tt31805231 | none |
| Gemini named | no field | only a mention | S4E4 tt31805235 | none |
| "All That Remains" (S1E0) | not known | probably a special or recap | tt32622481 | none; no source found |

**The Drawers.** In a medical car of the train people lie in "some kind of drug-induced suspended animation", a technique that was "experimental" before departure, per the wiki [enrich_10]. Convicts are sent there; Henry Klimpt keeps them [tt6900132 enrich_1]. When Nikki Genet, wrongly convicted, is revived after more than two years, she is confused and feverish and dies soon after, murdered [tt8157204 enrich_1; tt8157208 enrich_1]. The team lacks "research" and "subjects" and learns from her body that people must be woken more slowly [dialogue: tt8157204; tt8157210]. The suspension drug is the raw material of the street drug Kronole [tt8157206 enrich_1]. Melanie has Layton suspended to silence him; Josie gets him out and finds children among the sleepers [tt8157208 enrich_1; tt8157210 enrich_1]. Melanie then tells him that the Drawers are not a prison but "a lifeboat" for 400 chosen people [dialogue: tt8157212]. In the revolution Klimpt wakes the sleepers [tt8157216 enrich_1]. Wilford uses the drawers of his own train as a punishment: the Roche family is held there and Anne Roche dies [tt11162544 enrich_1; enrich_10]. Roche injects Wilford with the drug [tt14979996 enrich_1]. Melanie survives six months outside by suspending herself, and Wilford is exiled with the same means [dialogue: tt15079028; tt15061636].

**The cold treatment.** On Big Alice the Headwoods, a married couple, have made Icy Bob able to stand extreme cold, by "years of grafting synthetic tissue" [dialogue: tt11162544]. He is driven to lower temperatures and dies after sabotaging Snowpiercer [tt11165544 enrich_1; enrich_1]. Josie, badly frozen, is offered treatment and grafts, and finds that the cold no longer hurts her: they changed her without asking [tt11165554 enrich_1; dialogue: tt11162546]. She uses it against Wilford [tt11162550 enrich_1]. In season 3 Pelton discovers that Mrs. Headwood, by Wilford's order and with Zarah's consent but not Layton's, has given gene therapy to the unborn Liana [dialogue: tt14979996]. The birth is difficult, but the girl is healthy [dialogue: tt15215398]. Boki, thought dead, comes back changed and without feeling of pain [dialogue: tt15061636]. In season 4 Headwood helps to kidnap Liana [tt15155850 enrich_1], takes Josie's blood by a lie [tt32020925 enrich_1], and makes Wilford resistant with it [tt31805241 enrich_1; enrich_1]. She gives the child back [tt31805241 enrich_1], brings a dead soldier back to life [tt32020945 enrich_1], and is spared by Josie, who had come to kill her [tt32020945 enrich_1].

**The Gemini trials.** Gemini is the compound of the chemist Nima Rousseau, meant to undo the Freeze; it made New Eden and is toxic [tt31805239 enrich_1; enrich_9]. When the laboratory animals were dead, Captain Milius restarted human trials that Admiral Kari Chang had stopped. His squad volunteered and was disfigured; Chang and her team were shut in and gassed to serve as subjects [tt31805241 enrich_1; tt31805241 enrich_2]. For about three years their skin is sampled and their symptoms recorded [tt31805239 enrich_1]. On Snowpiercer a soldier dies of it, and it is meant for the people of Big Alice [tt31867311 enrich_2]. The rocket fails and Nima dies [tt32020945 enrich_1].

**Alex's origin.** Melanie tells Alex that Nima is "the donor": a fellow student and friend whom she asked, because she was ready to be a mother alone [tt31805246 enrich_1]. Nima claims that nature counts for more than nurture; Alex concludes that he is not her dad [tt31805246 enrich_1].

**The Nightcar sessions.** Audrey runs private sessions in which passengers return to what they have lost [dialogue: tt8157204]. On Big Alice she uses the method to make Kevin loyal again to Wilford, who had abused him [tt11162540 enrich_1]; and secrets from her sessions reach Wilford [tt11162546 enrich_1]. In S3E7 she tries to call Layton out of a coma [dialogue: tt15127818].

## How each person doing the work of a field is presented

**Mrs. Headwood** (medical_research, genetic, medical). Called "Dr. Headwood" [dialogue: tt14979996]; "an eccentric scientist" [wikipedia_en]; "the mad scientist", in the wiki's plot of the finale [tt32020945 enrich_1]. In season 2 she and her husband speak in turns and finish each other's sentences over the patient [dialogue: tt11146896]. She is proud of the work: "we'll never discover his full potential" [dialogue: tt11162544]. She does not say what she has changed until confronted; then: "We repaired you." [dialogue: tt11162546]. She protests when Wilford wants to use Josie too soon, and obeys [dialogue: tt11162550]. She calls the change in the unborn child "a gift" and the next step "evolve" [dialogue: tt14979996; tt15215398]. Later she lies to and robs a subject [tt32020925 enrich_1; tt32020925 enrich_3]. She mourns her husband, whose shoes she keeps, and maintains that she has "only ever tried" to save her patients [tt32020945 enrich_1].

**Mr. Headwood** (medical_research, medical). A scientist, husband of the former [enrich_3]. Seen in season 2 always with her; dead of influenza, as S3E2 mentions [wikipedia_en]. His forecast of a fall in the "host" temperature is used at Liana's birth [dialogue: tt15215398].

**Joseph Wilford** (orders and funds; in S4 also a subject). "An eccentric billionaire and genius inventor" [wikipedia_en] (cast list). "Then why did we make her?" [dialogue: tt11162550]. He praises Bob's sacrifice in public [dialogue: tt11165544]. "I gave them a gift to help them survive this wretched world." [tt31805241 enrich_1]. He kills himself with a poison by Headwood [tt31805241 enrich_1].

**Henry Klimpt** (medical_research, medical). Called doctor [dialogue: tt6900132]; keeper of the sleepers [enrich_6]. Lonely and devoted: "People avoid me because I care for the Sleepers, but that's my value" [dialogue: tt8157206]. He weeps over Nikki, yet suspends Layton on order [tt8157208 enrich_1], and in the end wakes the sleepers for the rebels, warning them against haste [dialogue: tt8157216]. Not seen after season 1 [enrich_6].

**Melanie Cavill** (directs the Drawers; suspends herself; climate). Head engineer [wikipedia_en]. Speaks of the sleepers as the hope of humanity [dialogue: tt8157212] and uses the Drawers to be rid of a witness [tt8157208 enrich_1]. Opposes the launch of Gemini for lack of safe data [tt31805241 enrich_1]. To her daughter she speaks of the donor with respect for the man he was [tt31805246 enrich_1].

**Jinju Seong** (works with Melanie on the Drawers; food). "just a scientist", in her words [dialogue: tt8157208]. Proposes to halt the programme after Nikki [dialogue: tt8157204].

**Dr. Pelton** (medical). A ship's doctor who served in the Navy's medical corps [enrich_7]. Blunt and warm with patients [dialogue: tt8157212; tt11170770]. Takes sides with the rebels [enrich_7]. Only examines released sleepers, "nothing more" [dialogue: tt8157212]. Reads Headwood's files and tells the father; calls the work "Unethical, unprofessional, dangerous, and downright screwy." [dialogue: tt14979996; tt15215398]. In the last scene she is among the audience in tears [tt32020945 enrich_1].

**Dr. Nima Rousseau** (chemistry; Gemini trials; donor). "chemist" [tt32020945 enrich_1]. Stammers, avoids questions, fears the Admiral [tt31867311 enrich_2; tt31805239 enrich_1]. Calls the captives' suffering a "sacrifice" [tt31805239 enrich_1]. Asks that nobody be hurt, then gasses Melanie [tt31867311 enrich_2; tt31805241 enrich_1]. Convinced of his superior mind; finally admits failure: "It should have worked" [tt32020945 enrich_1].

**Admiral Milius** (orders the trials). "Human trials are only hope to combat the Freeze." [tt31805241 enrich_1].

**Miss Audrey** (mind, profession not stated). Singer and head of the Nightcar, formerly an escort [enrich_12; tt11165554 enrich_1]. Asked by Layton whether she is a therapist [dialogue: tt8157204]. Heals and manipulates with the same method [dialogue: tt8157204; tt11162540]. Unsure, she tries again for Layton [dialogue: tt15127818].

**Dr. Kanu** (psychiatric). "Snowpiercer's resident psychiatrist", not his original post [enrich_13]. Careful about releasing Roche, who mocks his training; gives way to Alex's threat [dialogue: tt14998038; tt14998038 enrich_1].

**Subjects.** Icy Bob: "I've served my purpose." [dialogue: tt11162544]. Josie: from "you have done something to my body without my consent!" [dialogue: tt11162546] to "You've made me numb." [tt32020945 enrich_1]. Boki: "Pain is important. Tells us something is wrong." [tt31805246 enrich_1]. Josie had been a veterinary surgeon: "I was a vet." [dialogue: tt8157210].

## What characters say about the practice

- Klimpt, on Nikki: "over two years under." (medical_research) [dialogue: tt6900132]
- Layton to Pelton, on the sleepers: "They're not prisoners. They're lab rats." (medical_research) [dialogue: tt8157212]
- Melanie: "They're not a prison! They're a lifeboat." (medical_research) [dialogue: tt8157212]
- Josie to the Headwoods: "I didn't sign up to be the next Icy Bob." (medical_research) [dialogue: tt11162546]
- Pelton to Layton: "it's about gene therapy." (genetic) [dialogue: tt14979996]
- Layton to Headwood: "You experimented on my unborn child!" (genetic, medical_research) [dialogue: tt14979996]
- Zarah: "I gave her an advantage because her father is taking us outside." (genetic) [dialogue: tt14979996]
- Pelton to Headwood: "Less than 3,000 of us left, and you're rolling the dice with our genetic heritage." (genetic) [dialogue: tt15215398]
- Headwood: "We need to evolve." (genetic) [dialogue: tt15215398]
- Kari Chang: "Our soldiers are not lab rats to be experimented on." (medical_research) [tt31805241 enrich_1]
- Alex to Nima: "So it was a transaction?" (reproductive) [tt31805246 enrich_1]
- Nima to Alex: "But the influence of our genetics holds the stronger sway." (genetic) [tt31805246 enrich_1]
- Alex: "He is not my dad." (genetic, reproductive) [tt31805246 enrich_1]
- Audrey: "I've developed the Nightcar Experience so we could heal, individually and collectively." (mind) [dialogue: tt8157204]
- Roche, on Kanu: "The only reason they made that man the shrink is because he boarded the train with the biggest collection of self-help books." (psychiatric) [dialogue: tt14998038]

## How usual or new the practice is in the story

- **Suspension**: in regular use on the train, but called experimental by those who run it, who have never woken anyone after so long [dialogue: tt6900132; tt8157210]. Its purpose is secret [tt8157212 enrich_1]. Self-suspension with timers for six months is new and admired [dialogue: tt15079028].
- **Cold treatment**: made by the Headwoods over years and refined from each person to the next [dialogue: tt11162544; enrich_1]. Unknown on Snowpiercer in season 2 [tt11165534 enrich_1]. Tried without consent on Josie [dialogue: tt11162546]; "experimental" on the unborn child, with the mother's consent and hidden from the father [dialogue: tt14979996].
- **Gemini trials**: forbidden by the commander, resumed by mutiny, hidden from Melanie [tt31805241 enrich_1; tt31805239 enrich_1].
- **Donor conception**: spoken of as something ordinary; its secrecy, not its novelty, is the matter [tt31805246 enrich_1].
- **Nightcar sessions, clinic, psychiatry**: established services of the train [dialogue: tt8157204; tt14998038].

## Corrections to the dossier

- "My skills got stuck in a war zone, so barely, but it's about gene therapy" is given to Layton; the subtitles do not name the speaker, and by its content it is Pelton's: she was a Navy medic [enrich_7], and the wiki has her report the gene therapy to him [enrich_7; enrich_1].
- The dossier misses donor conception and the talk about heredity in S4E9 [tt31805246 enrich_1].
- It misses the suspension programme (S1 on), the Nightcar sessions, the psychiatrist, and the medical stories.
- It says that Gemini and "its human trials" are chemical, not genetic. The compound is chemical, but the trials are experiments on people [tt31805241 enrich_1].
- In season 2 the dialogue speaks of augmenting, grafts and synthetic tissue; the first mention of gene therapy in the subtitles is in S3E4. "Genetically engineered" in S2E2 is the wiki's phrase only [tt11165534 enrich_1].
- The wiki has "enhanced genetic cold treatments" [enrich_1]; the subtitle has "enhanced genetic code treatment" [dialogue: tt14979996].
- The dossier's fandom sources are api links; the readable pages are listed above.

## Uncertainties

- Season 4 has no subtitle files. S4E5 to S4E8 have no plot on the wiki, so they rest on quotes, synopses, recaps and, for S4E5, a fan transcript.
- How the cold treatment works, and whether its later use on Josie, Boki and Wilford is gene therapy too, rests on the wiki [enrich_1].
- Whether Bob is dead: yes in [enrich_1], unknown in [enrich_4].
- How Rat comes back to life is not explained [tt32020945 enrich_1].
- The technique of Alex's conception is not stated.
- Whether 396 or 400 people were chosen for the Drawers varies [enrich_10; dialogue: tt8157212]; "genetic profile" as a criterion is the wiki's [enrich_10].
