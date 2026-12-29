You are coder being-b2-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/being.md` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for the stories your beings appear in; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt2299206 · Blood Glacier (2013, film): `works/dossiers/tt2299206.md`, `works/dossiers/tt2299206.enrichment.md`
  - being `HY`: the hybrid creatures. Made or changed: The organism takes root in an animal's stomach and combines the DNA of the host with whatever it has eaten, producing hybrids that burst out of the host's body
- tt0218791 · Sherlock Holmes in the 22nd Century (1999, series): `works/dossiers/tt0218791.md`, `works/dossiers/tt0218791.enrichment.md`
  - being `CM`: Chapman's chimeras, Agnes among them. Made or changed: Chapman's answer to lost species was to breed new ones "through genetic manipulation"
  - being `HO`: Sherlock Holmes. Made or changed: Using DNA Washer, Holmes transforms himself into the likeness of Dr. Blessington
  - being `FE`: Martin Fenwick. Made or changed: his machine "uses nano-mechanics to adjust human DNA retroactively" so the DNA is "unrecognizable"
- tt6162158 · Jungle Emperor: The Brave Can Change the Future (2009, film): `works/dossiers/tt6162158.md`, `works/dossiers/tt6162158.enrichment.md`
  - being `TO`: Toto. Made or changed: I am one of the many black panther clones they made.
- tt10365998 · Infinity Pool (2023, film): `works/dossiers/tt10365998.md`, `works/dossiers/tt10365998.enrichment.md`
  - being `D3`: James's double called "the dog". Made or changed: The clone is described as not capable of intent and programmed to behave like a dog
  - being `D1`: James's first double, executed. Made or changed: foreign nationals can pay a hefty fee to have themselves copied; the duplicate is then executed in the original's place
- tt0075859 · The Clones of Bruce Lee (1980, film): `works/dossiers/tt0075859.md`, `works/dossiers/tt0075859.enrichment.md`
  - being `C1`: Bruce Lee 1. Made or changed: Professor Lucas utilizes these samples to create three perfect clones of Bruce Lee, designated as Bruce Lee #1, Bruce Lee #2, and Bruce Lee #3
  - being `C2`: Bruce Lee 2. Made or changed: Professor Lucas utilizes these samples to create three perfect clones of Bruce Lee, designated as Bruce Lee #1, Bruce Lee #2, and Bruce Lee #3
  - being `C3`: Bruce Lee 3. Made or changed: Professor Lucas utilizes these samples to create three perfect clones of Bruce Lee, designated as Bruce Lee #1, Bruce Lee #2, and Bruce Lee #3
- tt0113950 · Nemesis 3: Prey Harder (1996, film): `works/dossiers/tt0113950.md`, `works/dossiers/tt0113950.enrichment.md`
  - being `AL`: Alex. Made or changed: She is the first of the DNA mutants. Others have been created like her, but Alex's molecular structure is unique.
  - being `RN`: Raine. Made or changed: She is the first of the DNA mutants. Others have been created like her, but Alex's molecular structure is unique.
- tt0091343 · The Kindred (1987, film): `works/dossiers/tt0091343.md`, `works/dossiers/tt0091343.enrichment.md`
  - being `AN`: Anthony. Made or changed: Apparently she spliced them into some animal species of some kind, God only knows what. She made a hybrid.
  - being `ME`: Melissa Leftridge. Made or changed: Ill from handling hemocyanin; Lloyd is the only doctor willing to treat her; turns into a fish-like creature with gills
  - being `MU`: the kidnapped people Lloyd turns into mutants. Made or changed: Leads experiments involving kidnapping people (such as the Porsche driver) for modification
- tt0076190 · The Incredible Hulk (1977, film): `works/dossiers/tt0076190.md`, `works/dossiers/tt0076190.enrichment.md`
  - being `DA`: Dr. David Banner / the creature. Made or changed: impatient, exposes himself to gamma radiation, unaware that the recalibrated machine gives him a far higher dose
- tt0079758 · Prophecy (1979, film): `works/dossiers/tt0079758.md`, `works/dossiers/tt0079758.enrichment.md`
  - being `CU`: the mutant bear cub Verne keeps alive. Made or changed: the paper mill uses mercury as a fungicide, a mutagen that causes birth defects and does not show up in water purity tests
  - being `KT`: Katahdin, the mutant mother bear. Made or changed: the paper mill uses mercury as a fungicide, a mutagen that causes birth defects and does not show up in water purity tests
  - being `MG`: Maggie Verne. Made or changed: Maggie tells Verne she is pregnant and has eaten contaminated fish.
- tt14906826 · Dogs in Space (2021, series): `works/dossiers/tt14906826.md`, `works/dossiers/tt14906826.enrichment.md`
  - being `KI`: Kira. Made or changed: the heroes exist because human scientists genetically enhanced dogs to give them intelligence, speech and hands, and sent them out to find a new planet for humanity
  - being `DU`: Duchess. Made or changed: Everyone, except Kira has been turned back into regular dogs.
  - being `LU`: Luke. Made or changed: The malfunction: Luke is transformed into a monster, called a "mutant", and restored by the same machine

**Write**, in `runs/being_pilot/main/coders/being-b2-c2/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py runs/being_pilot/main/coders/being-b2-c2` and fix every error until it reports none; do not open its source.

Helper files only in `runs/being_pilot/main/coders/being-b2-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
