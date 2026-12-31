# Titans (2018): enrichment

Sources used: [wikipedia_en], [wikipedia_de] (cached); [enrich_1] to [enrich_4] https://en.wikipedia.org/wiki/Titans_season_1, …_2, …_3, …_4 (plots of all 49 episodes); fan wiki pages at https://titans.fandom.com/wiki/: [enrich_5] Eve_Watson, [enrich_6] Niles_Caulder, [enrich_7] Jonathan_Crane, [enrich_8] Cadmus_Laboratories, [enrich_9] Leslie_Thompkins, [enrich_10] Adamson, [enrich_11] Agnews_Asylum, [enrich_12] Arthur_Holmwood, [enrich_13] Justin_Cole, [enrich_14] Lex_Luthor, [enrich_15] Mercy_Graves; the episodes' own pages, under `[<episode_id> enrich_n]`; the dialogue of the episodes.
Dialogue check: works/sources/tt1043813/dialogue/opus_en.txt: matches one episode only, S4E3 "Jinx" (Jinx, S.T.A.R. Labs, Rachel without her powers), and does not stand for the series. The OPUS texts of the 22 episodes with a dossier (cache/opus/texts/<episode_id>.txt.gz) match; the names that decided are in each dossier. The texts of the other 27 episodes were searched for the words of the fields; those quoted below match.
Dialogue wanted: none (all 49 episodes are in the corpus).

## The stories of each field

How they were found: the season articles [enrich_1] [enrich_2] [enrich_3] [enrich_4] give the plot of every episode; the dialogue of all 49 was searched for the words of each field; the fan wiki pages of the people led to the rest.

| Story | Field | Kind | Episodes | Episode dossiers |
|---|---|---|---|---|
| Caulder treats and studies his patients; Gar's cure and its origin | medical, medical_research, genetic | arc "Caulder" | S1E4, S4E9 (talked of in S2E10, S4E5, S4E10) | tt7342436, tt23221718 |
| Agnews Asylum: drugs, shocks and surgery on prisoners | medical_research; mind, not stated | episode (its victim shown in S1E5) | S1E7 | tt7342442 |
| Hank's concussions; Dawn's coma; grief counselling | medical, psychological | episode | S1E9 | tt7342448 |
| Conner, the clone made by Cadmus for Lex Luthor | genetic, medical | arc "Conner" | S1E11 (coda), S2E6, S2E7, S2E10, S2E13, S4E1 | tt9225720, tt9225722, tt9225728, tt10883300, tt15698938 |
| Cadmus's brain surgery on Gar and Conner | psychiatric, medical_research | arc "Brainwashing" | S2E10 to S2E13 | tt9225728, tt9225730, tt9225734, tt10883300 |
| The military enhancement of Slade Wilson and what his children inherit | medical_research, genetic | arc "Slade" | S2E3 (file), S2E8, S2E12 | tt9225724, tt9225734 |
| Dr. Justin Cole, psychiatrist, and Kory | psychiatric | arc "Justin" | S2E11, S3E1, S3E2, S3E4 (telephone calls) | tt9225730, tt11265782 |
| The stolen Ebola strain, "the Clench" | genetic | opening action of an episode | S3E1 | tt11265782 |
| Crane's and Jason's drug against fear | medical_research | arc "Crane" | S3E1, S3E5 to S3E8, S3E10 to S3E13 | tt11265782, tt13851778, tt14135952, tt14094034, tt14135956, tt14795422 |
| The bomb in Hank's chest | medical | episode | S3E3 | tt13606778 |
| Jason's therapy with Leslie Thompkins | psychological | episode | S3E5 | tt13851778 |
| The operation broken off for a machine | medical | episode | S3E6 | tt14135952 |
| Crane and his mother | mind, not stated | one scene | S3E8 | tt14135956 |
| Luthor's kryptonite poisoning | medical, medical_research | episode (afterwards told in S4E2) | S4E1 | tt15698938 |
| The mutation shared by the victims and Sebastian | genetic | episode | S4E3 | tt22640478 |
| Gar as a virus inside Conner | medical, genetic | episode | S4E5 | tt22640484 |
| Conner revived with red kryptonite | medical | episode | S4E12 | tt23221722 |
| **Only a mention**: Nuclear Stepdad drugged and reprogrammed, "I can unzip my DNA" | mind, genetic | mention | S1E5 | – |
| **Only a mention**: Dawn critically injured; Gar's sickness, healed by Trigon's magic | medical | mention | S1E2, S1E10 | – |
| **Only a mention**: remarks on heredity; Rose's healing before its explanation | genetic | mention | S2E1, S2E2, S2E3, S2E5 | – |
| **Only a mention**: Conner's awakening | genetic | mention | S2E9 | – |
| **Only a mention**: the drug pump in an attacker's arm; Justin's advice; "Test tube, actually" | medical_research, psychiatric, genetic | mention | S3E2 | – |
| **Only a mention**: aliens held at Dr. Kind's facility; Crane on becoming a doctor | medical_research, medical | mention | S3E4 | – |
| **Only a mention**: Tim revived; the drugged city; Batman's profile of Crane | medical, medical_research, psychological | mention | S3E9, S3E10, S3E11, S3E12 | – |
| **Only a mention**: "a genetic aberration"; Luthor's disease | genetic, medical | mention | S4E2 | – |
| **Only a mention**: search for a common marker; Sebastian's birth in 1998 | genetic, medical | mention | S4E4 | – |
| **Only a mention**: a town kept docile by receivers and music | mind (doubtful) | see the feedback file | S4E8 | – |
| **Only a mention**: "You can't just recode DNA with a spell"; Bernard's coma | genetic, medical | mention | S4E10 | – |

No story was found on reproductive, veterinary or nature_study. Raising the dead by the Lazarus Pit, by magic or in the afterlife (S3E5, S3E9, S3E12, S3E13) belongs to no field.

**Arc "Caulder" (S1E4, S4E9).** Dr. Niles Caulder saves a dying boy, Gar, with an injection whose side effect is that he can turn into a tiger [enrich_1] [dialogue: tt7342436]. He keeps him and three others he saved in a hidden house, calls it "an incubation chamber, an experiment", and straps Rachel down to remove what is inside her when she no longer wants it; she breaks his back, and Gar leaves [dialogue: tt7342436]. In S2E10, Mercy tells Gar that Caulder saved him for his own purposes [dialogue: tt9225728]. In S4E5 Gar uses what Caulder told him of his DNA to save Conner [dialogue: tt22640484]. In S4E9 a vision shows him that the disease which killed his parents came from Caulder's own laboratory: he released a re-engineered virus knowing that dozens would die, in search of eternal life [dialogue: tt23221718] [enrich_4]. In S4E10 Gar tells his friends: "He didn't save my life." / "He created the virus that killed my parents." [dialogue: tt23221716]. He says that he is making peace with it [dialogue: tt23221716].

**Arc "Conner" (S1E11, S2E6, S2E7, S2E10, S2E13, S4E1).** Subject 13 escapes from Cadmus in Metropolis with a dog [enrich_1] [enrich_2]. Dr. Eve Watson, who gave Luthor the idea of mixing his DNA with Superman's, finds him, tells him what he is and shows him the twelve half-grown clones before him [dialogue: tt9225720] [tt9225720 enrich_1]. He is shot with kryptonite after saving Jason; Eve, dismissed by Cadmus, explains how to save him, and Kory does it with her solar energy [enrich_2] [dialogue: tt9225722]. After he attacks policemen, Mercy Graves persuades him to go back so that Cadmus can "fix" him [enrich_2] [dialogue: tt9225728]. He is operated on, controlled and offered to buyers as a super soldier; the Titans free him, and he joins them [enrich_2] [dialogue: tt10883300]. In season 4 he meets Luthor, who is dying and tells him that he created him to see his dream of being Superman come true; Luthor is killed by a magic snake before Conner can know him [dialogue: tt15698938] [tt15698938 enrich_1]. Conner is accused and cleared, for a time resembles Luthor in temper, takes over LexCorp, is killed, and is revived [enrich_4].

**Arc "Brainwashing" (S2E10 to S2E13).** Cadmus captures Gar with Conner. Its doctors operate on Gar's brain while he imagines himself at home; at a piece of violin music he turns into a tiger and kills the scientist with him [tt9225730 enrich_1]. He is then set on a coffee shop, as "A little test", and Cadmus is hired to protect the city [dialogue: tt9225734]. Walter Hawn admits, under Donna's lasso, that both were operated on and are controlled [dialogue: tt9225734]. At a carnival the two are made to fight in front of buyers. Rachel, Donna and Dick bring them back to themselves by touch, magic and words [tt10883300 enrich_1].

**Arc "Slade" (S2E3, S2E8, S2E12).** A file says that soldiers "underwent a series of experimental bio-enhancements" and that Slade Wilson was the only survivor of 35 [dialogue: tt9225712]. A flashback shows him in pain under the treatment [tt9225724 enrich_1]. His son Jericho can enter other people's bodies, which Slade takes as inherited from his "experiments" [dialogue: tt9225724]. His daughter Rose heals at once; he seeks her out, trains her and uses her against the Titans [tt9225734 enrich_1]. She kills him in S2E13 [enrich_2].

**Arc "Justin" (S2E11, S3E1, S3E2, S3E4).** Kory picks up a man in Las Vegas who turns out to be a psychiatrist; he offers to listen, and she sends him away [dialogue: tt9225730]. He telephones when he sees her on television [dialogue: tt11265782]. She calls him about her blackouts; he speaks of "a violent parasomnia episode" and says that he might prescribe something [dialogue: tt14067480]. On her last call he tries to reassure her that her feelings are human; she says that she is not human and hangs up [enrich_13].

**Arc "Crane" (S3E1, S3E5 to S3E8, S3E10 to S3E13).** After Jason's death Dick finds that he was making an unknown drug [dialogue: tt11265782]. S3E5 tells how it began: afraid and barred from being Robin, Jason asked the prisoner Jonathan Crane to help him reverse his fear gas, took the result, attacked the Joker and died; Crane revived him by magic and keeps him drugged [dialogue: tt13851778] [enrich_3]. Crane steals a medical machine to multiply the drug [enrich_3]; a trial on the streets leaves a dozen dead [dialogue: tt14094034]; the Titans destroy the factory, and he pours the concentrate into the city's water [enrich_3]. The poisoned citizens turn on one another and on the Titans; Crane has a breakdown and kills [enrich_3] [enrich_7]. He explodes one of ten bombs of toxin before he is taken; a magic rain revives the dead [enrich_3] [dialogue: tt14795422].

## How each person doing the work of a field is presented

**Dr. Niles Caulder (medical, medical_research, genetic).** "The greatest doctor in the world" to Gar in S1E4 [dialogue: tt7342436]; "medical scientist" [enrich_1].
- Attitude: "I help people that others have given up on" [dialogue: tt7342436]. No regret is shown.
- Treating and research: he acts to save the dying, and calls those he saved an experiment [dialogue: tt7342436]. He does not stop when Rachel refuses, and shoots Gar with a dart [enrich_1].
- How others speak of him: his patients thank him, though Cliff jokes about his help [dialogue: tt7342436]; Mercy calls him brilliant but "not entirely altruistic" [dialogue: tt9225728]; Gar later "A lunatic called the Chief" [dialogue: tt23221718].
- Described as "very charismatic", with "genuine care" and "a mysterious underlying nature" by [tt7342436 enrich_1] (a review); his conduct to Gar as "classic abusive behavior" by [tt7342436 enrich_2] (a review).

**Dr. Eve Watson (genetic, medical).** "I have a PhD in genetics" [dialogue: tt9225720].
- Life: six years of work "day and night", without partner or children, according to Mercy; drinks [dialogue: tt9225720].
- Attitude: changes from "There's no such thing as a bad scientific experiment" to "Of course there is" in one episode; says that she only wanted to see if they could do it [dialogue: tt9225720].
- Treatment of Conner: tells him the truth, calls him a person, steals back Krypto and comes to save him; leaves to get away from LexCorp [dialogue: tt9225720] [dialogue: tt9225722].
- Described as "a guilt-ridden alcoholic scientist" by [tt9225720 enrich_2] (a review).

**Lex Luthor (orders it; genetic, medical_research).** "He's a scientist like I was", says his father [dialogue: tt9225720]; "a well-known billionaire and scientist" [enrich_14].
- Aim: "To see my dream of becoming Superman come true" [dialogue: tt15698938]. Eve says that he ignored her warning [dialogue: tt9225720].
- To Conner he apologises, and asks him to stay and choose for himself [dialogue: tt15698938].
- His father says that he lacked "A moral compass" [dialogue: tt9225720]. Conner, after his death, says that he never thought him capable of this [dialogue: tt22640470; speaker by scene].

**Mercy Graves (directs; genetic, psychiatric, medical_research).** "Personal Security Specialist to Mr. Luthor" [dialogue: tt9225720]. No scientific profession stated.
- Life: a wife and two daughters, a board game cancelled for a raid [dialogue: tt9225728].
- Treatment of those worked on: promises Conner that they can fix him; calls Gar "pet" after he has killed; tells Conner "You belong to me" [dialogue: tt9225728] [dialogue: tt9225734] [dialogue: tt10883300].
- Called "a suitably ominous presence" by [tt9225720 enrich_2] (a review).

**Walter Hawn (manages).** "Vice President of Special Projects" [dialogue: tt9225720]. Loses his authority to Mercy, gives Cadmus away under the lasso, and is killed on her order [dialogue: tt9225728] [dialogue: tt9225734] [tt10883300 enrich_1].

**Dr. Jonathan Crane (medical_research).** "A brilliant graduate student" once [dialogue: tt13851778]; "when I was a med student" [dialogue: tt14135952]; "A criminal psychologist" [wikipedia_en]; paid consultant of the police while in Arkham [dialogue: tt13851778].
- Obsession and state: "Obsessed with fear" in Leslie's words [dialogue: tt13851778]; he weeps before his mother and speaks of terror [dialogue: tt14135956]; he has a psychotic break in S3E11 [enrich_3].
- Method: wants the dose right, tries the drug on the streets, adjusts it [dialogue: tt14135952] [dialogue: tt14094034].
- Treatment of the subject: "Trust your doctor" to Jason [dialogue: tt13851778]; "my prize possession" of him [dialogue: tt14135956].

**Jason Todd (makes the drug and takes it).** No profession. Wants to stop being afraid; later blames the drugs for what he did [dialogue: tt13851778] [dialogue: tt14135956].

**Dr. Leslie Thompkins (psychological).** "A psychologist" [dialogue: tt13851778]; "a psychiatrist" [enrich_9]. Speaks frankly of her own fear, keeps Jason's confidence, and tells him that being afraid does not mean being broken [dialogue: tt13851778].

**Dr. Justin Cole (psychiatric).** "I'm a psychiatrist" [dialogue: tt9225730]; "I'm a therapist" [dialogue: tt11265782]. Offers help unasked, takes her calls and flirts with her: "if it doesn't happen again, you can call me anyway" [dialogue: tt14067480]. The fan wiki calls him compassionate and "somewhat" unprofessional for flirting [enrich_13] (fan wiki).

**The asylum doctor and the surgeons (S1E7).** Unnamed; they drug, shock and cut prisoners and say that they are there to help [dialogue: tt7342442].

**Dr. Myers (medical_research, genetic).** Dissects living apes for data for Caulder; has an ape's mouth taped [dialogue: tt23221718].

**Dr. Kraft (medical).** Examines Hank, warns him and does not force the pills on him [dialogue: tt7342448].

**Dr. Arthur Holmwood (medical).** "The world's leading expert in kryptonite poisoning" [dialogue: tt15698938] and Luthor's personal physician [dialogue: tt22640470]. "He trusted a madman", says one of the Titans [dialogue: tt22640470; unlabelled]. He belongs to the cult, drains men of blood, and burns himself [enrich_4].

**Bernard Fitzmartin (genetic, medical).** "Director of Special Projects" at S.T.A.R. Labs [dialogue: tt15698938]. Runs the blood analysis, reads Sebastian's records without permission, helps to save Conner [dialogue: tt22640478] [dialogue: tt22640484].

## What characters say about the practice

- Caulder to Rachel, S1E4 (medical): "I go beyond what medical science is willing to do... because I believe in hope." [dialogue: tt7342436]
- Eve to Conner, S2E6 (genetic): "There's no such thing as a bad scientific experiment." and later "Tuskegee, MK-Ultra, the Nazis, and this." [dialogue: tt9225720]
- Eve to Conner, S2E6 (genetic): "You're not a monster." / "You're a person." [dialogue: tt9225720]
- Mercy to Eve, S2E7 (genetic): "A thing made from even a little of Lex Luthor's DNA... that's super?" [dialogue: tt9225722]
- Slade to Jericho, S2E8 (heredity): "You must have inherited one of my... experiments." [dialogue: tt9225724]
- Mercy to Conner, S2E10 (genetic): "After all, we created you." / "We can fix you." [dialogue: tt9225728]
- Walter, S2E12 (psychiatric): "We control them now." [dialogue: tt9225734]
- Dick, S2E13 (heredity): "One bound not by DNA... but by a collective sense of duty and devotion to another." [dialogue: tt10883300]
- Leslie to Jason, S3E5 (psychological): "Just because you're afraid, doesn't mean you're broken." [dialogue: tt13851778]
- Crane, S3E7 (medical_research): "Call it a social experiment." [dialogue: tt14094034]
- Luthor to Conner, S4E1 (genetic): "To see my dream of becoming Superman come true." [dialogue: tt15698938]
- Reporter quoting LexCorp, S4E2 (genetic): "a genetic aberration," [dialogue: tt22640470]
- Dominic to Gar, S4E9 (medical_research): "He released the virus knowing dozens would die." [dialogue: tt23221718]
- Unlabelled, S4E10 (genetic): "You can't just recode DNA with a spell." [dialogue: tt23221716]

## How usual or new the practice is in the story

- **Cloning a person with Superman's DNA**: never done before; Eve did not expect it to be done [dialogue: tt9225720]. Twelve half-grown clones came before [tt9225720 enrich_1]. Secret from Superman; public by S4E2 [dialogue: tt22640470].
- **Caulder's cures**: tried where other doctors had given up; secret [dialogue: tt7342436].
- **Brain surgery to control**: new, under test, secret [dialogue: tt9225734].
- **The drug against fear**: new, tried first by its maker on himself, then on unknowing people [dialogue: tt13851778] [dialogue: tt14094034].
- **Enhancement of soldiers**: "experimental", with one survivor of 35 [dialogue: tt9225712].
- **Therapy and psychiatry**: ordinary professions [dialogue: tt13851778] [dialogue: tt9225730].
- **Genetic analysis of blood**: done as a matter of course in a research laboratory [dialogue: tt22640478].
- **Treating kryptonite poisoning**: no cure; transfusions are a theory [dialogue: tt15698938]. Kory's cure of Conner is improvised [dialogue: tt9225722].
- **Reviving Conner in S4E12**: with a mixture that has "never been used" [dialogue: tt23221722].

## Corrections to the dossier

- "Deathstroke kills Jason by throwing him off a building", followed by "Jason is saved by Conner": Jason is not killed there. He falls when Deathstroke sets off explosives, and Conner catches him [enrich_2].
- "saved by Dr. Eve Watson": Eve explains what is needed; Kory's solar energy, contained by Rachel, cures him [enrich_2] [dialogue: tt9225722].
- Eve Watson, "Aims: Not stated": she states them: "My whole point was to see if I could actually create a person..." [dialogue: tt9225720]. Her profession is a PhD in genetics [dialogue: tt9225720]. Her fate: she leaves to get away from LexCorp [dialogue: tt9225722].
- Lex Luthor, "Aims: Not stated": he says that he created Conner and why [dialogue: tt15698938]; his DNA was used [dialogue: tt9225720]. "Murdered", with no circumstances: he dies when a magic serpent comes out of his mouth [enrich_4].
- Gar "is healed by Trigon after dying from the side effects of the serum" [wikipedia_de]: that source says that he falls ill for mysterious reasons ("aus mysteriösen Gründen") and is dying, not of the serum. The English article suggests a soup prepared by Angela [enrich_1].
- Gar's cure "not necessarily genetic engineering": the dossier leaves out that the series puts his power in terms of DNA, "I can unzip my DNA and rearrange it" [dialogue: tt7342438], and that characters dispute his origin: a disease caught from a primate in S1E4, a virus made and released by Caulder in S4E9 [dialogue: tt7342436] [dialogue: tt23221718].
- Left out: Dr. Niles Caulder as a person of the fields; the brain surgery on Gar and Conner; the asylum of S1E7; Leslie Thompkins and Justin Cole; the drug of Crane and Jason (the dossier speaks only of the use of phobias); the shared mutation of S4E3; the virus of S4E5; Luthor's illness [enrich_1] [enrich_2] [enrich_3] [enrich_4].
- Rose's abilities "likely due to biological enhancement similar to her father": in S2E12 Slade says that he was altered in the military, and that she, like him, is hard to kill; no treatment of her own is mentioned [dialogue: tt9225734]. Slade's end is known: she kills him in S2E13 [enrich_2].
- "Dick Grayson (Nightwing)" in season 1: he is Robin until S2E13 [enrich_1] [enrich_2].
- The entries "How the work presents them: Villainous / Sympathetic" are the dossier's own characterisations, not the sources'.

## Uncertainties

- The profession of Leslie Thompkins (psychologist in the dialogue, psychiatrist in the fan wiki), of the asylum doctor and of Crane's mother.
- How the disease that Caulder made (called Sakutia, a plague, a re-engineered virus) relates to the "mutant Anthrax bacillus" of the ape [dialogue: tt23221718].
- Many subtitle files lack speaker labels; attributions by scene are marked in the episode dossiers.
- Several of the fan wiki's episode pages give little beyond the cast, so many scenes rest on the dialogue alone. Reviews used cover only S1E4, S2E6, S3E5 and S4E9.
