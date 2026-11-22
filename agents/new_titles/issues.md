# Issues raised by the text/evaluation agents (for the curator)

**Status (2026-11-22):** the data errors (titles, years, types) were checked and fixed; see `agents/fix_data/report.md`. Dune: the entry was the 1998 video game's IMDb ID (tt0165275) and was moved to the miniseries, tt0142032. Scope doubts were settled by the curator in `agents/review_doubts/`.

## Scope membership looks weak (check)
- Whispers (DS9, tt0708664): the copy is a "replicant", not a clone, per the episode and the writer.
- 28 Years Later, Happiness, Black Crab: included only under the lab/weaponised pathogen rule, and the evidence is weak.
- Shark Attack (tt0161970): hormones in one source, "genetically modified" in Moria.

## Data errors suspected
- The Invisible Boy – Second Generation (tt5981944): released 2018-01-04, not 2017; title uses a colon.
- Teleios (tt3198000): the Italian Wikipedia page describes a different plot (left out).
- Alraune (tt0017621): Moria says the professor wants to prove that heredity has no influence.

## Dossier quality
- Qwen dossiers built from thin sources add details that are not in the sources (The Gift, Tao of Rodney). Texts were written from the raw sources.

## Rubric fit
- Affiliation has no value for mixed expeditions or organisations (Atlantis Expedition, NERV, the X-Files Syndicate), so they were given `other`.

## From batch t4
- Titles changed: tt0102709 "Animal Rage" → title.en "Primal Rage" (title.original may be wrong; Italian is "Rage, furia primitiva"); tt2093255 "The Eugenist" → title.en "Dark Medicine" (title.original may need a look too).
- Years: Golem tt0080806 (1979 or 1980); Emergency Declaration tt11535228 (2021 or 2022).
- The Accidental Spy tt0271946: the international cut replaced the bioweapon with a super-opium.
- Weak scope: Invincible (eugenics group, but the dossier has no breeding programme); Primal Rage (only a "rabid" lab monkey); Vengeance (the Iratus-bug experiments are not framed as genetic in the source).
- Rubric fit: affiliation for Starfleet and the Atlantis expedition; "curiosity" purpose scores neutral even when the film celebrates it (Distant Origin).
- Shared scratchpad: t4 ran a helper script that t7 had overwritten, which rebuilt t7's outputs from t7's own files. Check t7's outputs.

## From batch t1
- Titles changed: tt0076649 → "SS Hell Camp" (UK title); tt0165275 → "Frank Herbert's Dune".
- tt0165275: 3 of its 4 sources describe the 1998 video game "Dune 2000"; its type should be series (miniseries), and title.es "Dune 2000" is probably the game's title.
- Theodore Rex tt0114658: released 1995 (Germany) and 1996 (US). tt0110263: "The Killing Machine" or "Killing Man"? tt18413900: title.en "Mutant Ghost War Girl" vs original "Wargirl".
- The Mandalorian tt8111088: no genetics in the sources (genetics_summary left pending); check whether it belongs.
- Weak scope: The Last Ship (natural pandemic in the sources?); Relay (the GM cover-up may be a ruse, so possibly a mention); Train to Busan, The Cassandra Crossing, Unlocked, Planet Terror, Zombie Reddy (only under the pathogen rule).
- Keyword suggestions: bioweapons or biological_warfare (engineered_pathogens is being stretched); artificial_humans.

## From batch t2
- Title changed: tt22352854 "Gyeongseong Creature 2" → "Gyeongseong Creature". The year and dossier match season 1; title.original "京城 크리처2" looks wrong (Korean: 경성크리처). Check whether the ID is season 2's.
- tt0078187 "Mystery of Mamo" (full title: Lupin the 3rd: The Mystery of Mamo). Perfect Creature tt0403407: 2006 or 2007.
- Dossier hallucination: Watchmen tt7049682 had an invented ending; texts were written from the sources.
- Weak scope: Gyeongseong Creature ("biological", never "genetic"); The Andromeda Strain (no DNA, only the lab ruling); Aquarium of the Dead (virus only in the German source); Threshold (mutation from warp travel).
- Keyword suggestions: extraterrestrial_life, immortality.

## From batch t5
- Weak scope: Attack on Titan (eugenics group, but no breeding or sterilisation programme in the sources); That Forward Center Died at Dawn (the breeding claim rests on one critic); Star Trek: Picard (nothing genetic in the sources); 12 Monkeys, The Rain, The Stand, 28 Years Later: The Bone Temple (virus origin not stated).
- Rubric question: do doctors who cure a lab-made pathogen count as genetics practitioners?

## From batch t6
- Title changed: tt11815960 "Kola Superdeep" → "The Superdeep".
- Years: Wild, Wild Planet tt0059914 (1965 or 1966); Piranha II tt0082910 (1981 or 1982); WXIII tt0318819 (2001 or 2002); Woken tt21068514 (2023 or 2024).
- Weak scope: Sweet Tooth (hybrid origin not in the sources); The Superdeep (natural fungus; lab/bioweapon only); Grimsby; Leela's Homeworld (chemical mutation); Universal Soldier (the label only).
- Goliad: weighs upbringing against inheritance; consider adding it to the nature_nurture group.
- Keyword suggestions: reanimation, donor_conception.

## From batch t8
- Utopia (2020) tt8303474: its genetics_summary is pending and its evaluation is a placeholder ("NOT RATED FROM SOURCES"). The quick-search agent's Slate review (sterilising vaccine) is not in the cached sources: fetch it, rebuild the dossier, then redo the texts and evaluation.
- Astra Lost in Space tt10483250: the dossier missed the clone twist (it is in web_1.txt); regenerate the dossier.
- Weak scope: The Silent Sea ("lunar water", no cloning in the sources); 28 Weeks Later (no lab origin in the dossier); Godzilla Against Mechagodzilla (DNA-bearing bones); The Crazies (both), Sardar 2, Trench 11, Armageddon Game, Conviction (only under the pathogen rule).
- Titles: The Kindred tt0091343 (1986 or 1987); tt1706680 "The Terror Beneath" vs original "Seeds of Destruction"; tt15865914 "Aire: Just Breathe"; tt4536768 "The Osiris Child: Science Fiction Volume One".
- Plausibility sentences in the genetics summaries come from general knowledge, not the dossiers.
- Keyword suggestions: bioweapon, regeneration.

## From batch t7
- The Third Twin tt0130423: title.original "El tercer gemelo" should be "The Third Twin".
- tt21216104 "TRIGUN STARGAZE": should be "Trigun Stampede" (the sources describe Stampede).
- Genesis of the Daleks: the Wikipedia source never says the Dalek creation is genetic; only the Kaled purity (eugenics) is supported.
- Keyword suggestion: real historical atrocity (Wife of a Spy, Unit 731).
