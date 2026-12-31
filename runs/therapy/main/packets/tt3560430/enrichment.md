# Cordon (2014): enrichment

Sources used: wikipedia_en (https://en.wikipedia.org/wiki/Cordon_%28TV_series%29); enrich_1 (TheTVDB episode guide, https://thetvdb.com/series/cordon/allseasons/official: summaries for 1.1–1.10, 2.1, 2.2 only); enrich_2 (Dutch Wikipedia, https://nl.wikipedia.org/wiki/Cordon_(televisieserie): cast with character names, air dates); enrich_3 (ABCtales blog post on the BBC Four broadcast, https://www.abctales.com/blog/celticman/cordon-bbc-4-iplayer: characters up to day 18). Episode dialogue: `cache/opus/texts/<episode_id>.txt.gz` for 1.1–1.3 and 2.1–2.10 (English subtitles, mostly without speaker labels).
Dialogue check: all 13 episode files match (guest characters, plot devices, cordon day counts in order, each "Previously on" recap repeating the episode before). Details in each episode dossier.
Dialogue wanted: 1.4 (tt3642430), 1.5 (tt3656162), 1.6 (tt3668572), 1.7 (tt3682766), 1.8 (tt3697056), 1.9 (tt3713068), 1.10 (tt3713206): not in the OPUS corpus, no subtitle file. Season 1 from 1.4 onwards rests only on TheTVDB and Wikipedia.

## The genetic stories

| Story | Kind | Episodes | Episode dossiers |
|---|---|---|---|
| The outbreak: a mutated avian flu loose from the NIIDA, and the cover-up of its lab origin | arc ("Outbreak") | 1.1–1.10 | tt3565930, tt3584556, tt3621374, tt3642430, tt3656162, tt3668572, tt3682766, tt3697056, tt3713068, tt3713206 |
| The immune boy Tyl, the cure NeoTyline made from his blood, the attenuated mutant and the vaccine | arc ("Tyl and NeoTyline") | 2.1–2.10 | tt4899570, tt6037372, tt6037138, tt6037140, tt6037144, tt6037146, tt6037148, tt6037150, tt6037152, tt6037156 |

How they were found: the series premise is an engineered pathogen ("man-made mutated avian flu" [wikipedia_en]), so under the brief every episode gets a dossier; the episode list is from `enrich_context.py --episodes`, and the genetic terms were searched in the 13 subtitle files (mutation, genetic factors, genome, immunity, NeoTyline, vaccine). No compilations or specials. The genetics proper (the virus as a mutation, its lab origin, Tyl's genome, the mutant variant) is concentrated in 1.2, 1.3, 1.10 and 2.10; most episodes carry it only as setting (see each dossier's "Genetic elements").

**Outbreak (season 1).** An Afghan immigrant arrives in Antwerp in a container and visits the National Institute for Infectious Diseases (NIIDA) for vaccinations; after a patient dies, the authorities seal off the district around the institute, trapping some 5,000 people [wikipedia_en] [enrich_1] [dialogue: tt3565930]. At a press conference Cannaerts calls the virus "probably a mutation of the highly pathogenic H7N2, the human variant of avian flu" [dialogue: tt3584556]. When a boy, Thomas, survives longer than expected, a virologist on a call fears "the virus has already mutated" and Cannaerts suggests "Genetic factors" [dialogue: tt3621374]. Order breaks down; Lommers blocks phone signals (1.5) and tries to silence the Horseman blog (1.6); Cannaerts has an untried vaccine smuggled in (1.7); Lex finds a USB stick in Lommers' office with evidence so explosive that Gryspeerts will not publish it (1.8) [enrich_1]. Jokke hears of a boy immune to the virus (1.9) [enrich_1], rescues him from criminals selling his blood and urine as a cure, and brings him to the NIIDA, where Cannaerts says the boy's antibodies may mean a cure (1.10) [wikipedia_en]. The dying Jokke hears Cannaerts confess that a trainee "carelessly opened a package of man-made mutated avian flu from Brazil", a pathogen Cannaerts needed for his research and had couriered in secretly against protocol; Jokke deliberately infects him [wikipedia_en].

**Tyl and NeoTyline (season 2).** Cannaerts gives the infected Jokke untested antiviral cocktails ("It is experimental, so not tested on humans") [dialogue: tt4899570] and they strike a pact ("You'll forget I infected you and I'll forget you infected everyone") [dialogue: tt6037372]. Cannaerts devises a double test (ELISA plus the anti-cancer drug Romidepsin to bring the latent virus into the blood) [dialogue: tt6037138], and a transit zone is set up for those negative twice [dialogue: tt6037138] [dialogue: tt6037140]. The immune boy Tyl is kept at a facility run with the pharmaceutical company TradiPharma, which co-runs his web page [dialogue: tt6037140] [dialogue: tt6037144]; Degelin of TradiPharma gets him to sign a contract and suggests naming a future cure "NeoTyline" [dialogue: tt6037146]. His blood is taken daily (a carer: "Tyl is being forced, isolated, tapped empty to the absolute limit") and sixteen doses of NeoTyline are made and kept for the wealthy and powerful [dialogue: tt6037148]. In the finale an unnamed speaker says "we've been blinded by Tyl and his genome all the time": a naturally attenuated mutant of the virus found in Bangladesh ("Found or made in a lab?" "No, found.") is to become a mass vaccine sold by TradiPharma, and Cannaerts confesses on camera that "the virus broke out as a result of a human mistake while studying mutations" and that NeoTyline was kept "for a few people who could afford it" [dialogue: tt6037156].

## How each person doing genetic or scientific work is presented

**Dr Walter Cannaerts** (director of the NIIDA; full name [enrich_2]).
- Sources' descriptions: "the ambitious Dr Cannaerts" [enrich_1]; "the chief surgeon and specialist" and "the big hope for a medical breakthrough and vaccine" [enrich_3] (a blogger); "the center's professor" [wikipedia_en]. TheTVDB says in 2.1 he "seems to have a plan of his own" [enrich_1].
- Early on, he keeps the deaths of two trainees from the public and asks a teacher to stay silent "until I can reassure them" ("It would be a disaster if my people were to start panicking"); he explains the trainees died faster because "People from those countries are often stronger than us. Our system has been weakened by over medication." [dialogue: tt3584556]. Under pressure from Lommers for a figure he answers "But we know nothing for certain" [dialogue: tt3621374].
- He brought in the pathogen against protocol for research he wanted to finish before a senior UN post, and per Wikipedia "has no intentions of admitting his culpability" [wikipedia_en]. Jokke, in season 2: "He let it come in here. The virus. Cannaerts." [dialogue: tt4899570].
- Season 2: presses a colleague for a cocktail formula that killed test animals and wants "to do tests now"; to a cautious professor ("Testing on people is irresponsible") he says "The difference is that I'm approving them. Therefore I am responsible." [dialogue: tt4899570]. To Jokke: "I know what I'm doing." and "You need to trust me." [dialogue: tt4899570]. He reads widely and finds the Romidepsin idea in an HIV news item ("Cancer, Jokke. Cancer is the solution."), and proposes using both tests rather than one called 100 percent reliable [dialogue: tt6037138]; he tests positive himself [dialogue: tt6037138].
- Raises an antiviral dose by fifteen percent over a nurse's objections; claims a share in Tyl ("The fact we can study Tyl now, is because I made it possible. So Tyl is mine too.") and bargains over gross income in a TradiPharma contract [dialogue: tt6037146]. A speaker who is probably Cannaerts (inferred, not labelled) demands a dose of NeoTyline and threatens exposure [dialogue: tt6037148], calls himself the "guinea pig" and asks for "a few doses NeoTyline for my team", and tries "new cocktails on myself" [dialogue: tt6037152]; a colleague, Veerle, calls him "Distracted professor" [dialogue: tt6037152].
- Changes at the end: pressed by Jokke he asks "Leave me some dignity please, yes?", then confesses publicly, admits lying "to save my own reputation", and apologises to the victims and to his staff [dialogue: tt6037156].

**Sabine Lommers** (Minister of Health in Wikipedia [wikipedia_en]; directs the response and the cover-up; orders the scientific messaging).
- Described as "the government official trying to keep a lid on things", who "will do whatever it takes", and "shady" [enrich_3] (a blogger).
- Tells Cannaerts "people don't want certainty, they want something to cling to" [dialogue: tt3621374]. Blocks phone signals [enrich_1] (1.5); tries to silence the blog [enrich_1] (1.6); lets slip "the pressure of working on disaster scenarios" [enrich_1] (1.7).
- Season 2: approves the antivirals, proposes the transit zone and campaigns for it on emotion [dialogue: tt6037138]; asks "What if it seems that the whole mess is caused by a clear fault in a government facility?" [dialogue: tt6037150]; sends Nald to silence witnesses, by Nald's dying words "Lommers ordered me to." [dialogue: tt6037156].

**Olivier Duchamp** (Homeland Security, placed above Lommers in season 2 [dialogue: tt4899570] [enrich_2]). Speaks privately of "our project" and of slowing foreign tests [dialogue: tt6037138]; takes public credit for the transit zone [dialogue: tt6037138]; announces the mass vaccine [dialogue: tt6037156]. In 2.1 an unlabelled speaker mentions "an improvised secret lab", "barely legal", known to eight people [dialogue: tt4899570]; no source ties it to Duchamp.

**TradiPharma** (Degelin; Dr / Prof. Singh, said to be hired from New Delhi; spokeswoman). Degelin is friendly and flattering to Tyl ("Everyone admires your courage, Tyl.") while securing his signature [dialogue: tt6037146]. A manager answers a charge of profiteering with "Profit? Is that a joke?" and threatens the carer with a ruinous bill [dialogue: tt6037148]; executives count "sixteen doses" and plan to keep "denying NeoTyline exists" [dialogue: tt6037148]; the coming vaccine is "only a financial question" [dialogue: tt6037152]. Singh is shown taking blood while a nurse questions the amount [dialogue: tt6037148].

**Dr Luc Devreese** (NIIDA staff, [enrich_2]). Guides the school tour in 1.1, explaining that diseases "get clever too and they change" [dialogue: tt3565930].

**Professor Sottomayor** (colleague on the phone, 2.1): "Testing on people is irresponsible." and "we are still far from a cure" [dialogue: tt4899570].

## What characters say about genetics

- Unlabelled official at the crisis briefing, 1.1: "It is an unknown variant of an existing virus." [dialogue: tt3565930]
- Devreese to the pupils on the tour, 1.1: "Because diseases get clever too and they change." [dialogue: tt3565930]
- Cannaerts at the press conference, 1.2: "The virus is probably a mutation of the highly pathogenic H7N2, the human variant of avian flu." [dialogue: tt3584556]
- Unlabelled outside expert on the video link, 1.2: "From your data I can only infer that the strain you are dealing with is far more aggressive." [dialogue: tt3584556]
- Unlabelled virologist on a call after Thomas's death, 1.3: "It doesn't behave along the lines of similar avian viruses." / "I shudder to think that the virus has already mutated." [dialogue: tt3621374]
- Cannaerts to Lommers, on why Thomas resisted, 1.3: "Maybe we overlooked something. Genetic factors." [dialogue: tt3621374]
- Cannaerts' confession to Jokke, 1.10 (paraphrase, no dialogue): the outbreak came from "man-made mutated avian flu from Brazil" [wikipedia_en]
- Unlabelled staff to Tyl, drawing blood, 2.3: "Soon your blood will be under every microscope in the world." [dialogue: tt6037138]
- Unlabelled, 2.6: "There is an international private-public cooperation at work that clears the necessary funds to research why Tyl is special" [dialogue: tt6037146]
- Unlabelled staff, 2.7: "His nutrition is already adjusted to maximally stimulate his body for the production of..." [dialogue: tt6037148]
- Unlabelled, on the secured line, 2.10: "No, we've been blinded by Tyl and his genome all the time." [dialogue: tt6037156]
- Unlabelled, 2.10: "Well, Tyl is special, but they found a mutated form of the virus that is even more special." [dialogue: tt6037156]
- Unlabelled exchange, 2.10: "Found or made in a lab?" / "No, found." [dialogue: tt6037156]
- Unlabelled explainer of the variant, of the people in Bangladesh, 2.10: "All walking little factories of vaccines." [dialogue: tt6037156]
- Cannaerts in his televised interview, 2.10: "The virus broke out as a result of a human mistake while studying mutations." [dialogue: tt6037156]

## Corrections to the dossier

- "lab assistant Jana": the dossier follows TVmaze/TheTVDB [enrich_1]; in 1.1 she works at F-Tron Data Recovery and wrote a data-science methods article [dialogue: tt3565930], and a blogger calls her "a computer expert" [enrich_3]. The sources disagree; neither shows her as a lab worker in a scene.
- "National Institute for Infectious Diseases (NIID)": the subtitles and Wikipedia also use "NIIDA" [dialogue: tt3565930] [wikipedia_en]; the Dutch name is NIIZA [enrich_2]. Minor.
- "Cannaerts ... refusing to admit his culpability until the end of season 2": Wikipedia states only that at the end of season 1 he "has no intentions of admitting his culpability" [wikipedia_en]; the public confession in 2.10 is from the dialogue [dialogue: tt6037156]. Consistent, but the season-1 part rests on Wikipedia alone.
- Leaves out the season-1 genetic lines: the virus as a mutation of H7N2 (1.2), the fear that it has mutated and "Genetic factors" for a resistant boy (1.3) [dialogue: tt3584556] [dialogue: tt3621374].
- Leaves out how NeoTyline is made: from Tyl's blood, taken daily at a TradiPharma facility, two doses a day, sixteen sold to the rich [dialogue: tt6037148]; and TradiPharma's role from 2.4 on [dialogue: tt6037140].
- "Brazil" appears in season 2 only as foreign test development and control tests of the Romidepsin test on healthy people [dialogue: tt6037138], not as the source of the virus; the Brazil origin of the virus is from Wikipedia's season-1 plot only [wikipedia_en].
- In 2.2–2.3 Cannaerts says "I'm breeding on a method to activate the virus" [dialogue: tt6037138]: in context it means working on a way to make a latent infection detectable (the Romidepsin test), not breeding or engineering a virus. Should not be read as genetic engineering.
- In 2.9 "His DNA is in it" [dialogue: tt6037152] is forensic: a mask planted to frame Lex. Not about the virus.
- The dossier's 2.10 lines on Tyl's genome and the Bangladesh variant are correctly left without speakers; the scene is a secured-line call and the speakers are not labelled [dialogue: tt6037156].

## Uncertainties

- Season 1 episodes 1.4–1.10 have no dialogue; their content rests on one-paragraph TheTVDB summaries and the Wikipedia plot. What the USB stick (1.8) shows, and whether the lab origin is discussed in scenes in 1.4–1.9, is not stated in the sources.
- Season 2 episodes 2.3–2.10 have no episode summaries anywhere found (TheTVDB blank; IMDb plot pages refused automated reading, 403); they rest on subtitles without speaker labels. Several attributions to Cannaerts (the dose demand in 2.7, the "guinea pig" call in 2.9) are inferred.
- Where the virus was made: Wikipedia says the package of "man-made mutated avian flu" came "from Brazil" [wikipedia_en]; no available dialogue names who made it or how. The 2.1 "improvised secret lab" and Duchamp's "our project" are not explained [dialogue: tt4899570] [dialogue: tt6037138].
- What the "smart" variant found in Bangladesh is, and whether TradiPharma had a hand in it, is stated only by unlabelled speakers ("No, found.") [dialogue: tt6037156].
- The Guardian's review of the BBC Four broadcast (a search snippet calls the show "a bonkers slice of Belgian apocalypse") and the TV Tropes page could not be fetched (403/404).
