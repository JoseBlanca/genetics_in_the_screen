You are coder joint-b02-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics). Another coder codes the same works independently. Follow your sheets exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
- sheet 1, `runs/beings/coder/standing.md` (in full, first);
- sheet 2, `runs/beings/coder/events.md` (in full, first);
- then, work by work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for the stories your beings appear in; skip the episodes marked "genetics mentioned only". Read these files whole, not by searching for names.

Do not open any other file, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt0149027 · Soy leyenda (1967, film): `works/dossiers/tt0149027.md`, `works/dossiers/tt0149027.enrichment.md`
  - being `VM`: the vampires. Made or changed: Transformation of human tissue. Until the emergence of a new being formerly legendary but now real: The vampire.
  - being `VI`: Virginia, Neville's wife. Made or changed: Flashbacks show the illness of his wife Virginia, her illegal burial and her return
- tt0760437 · Ben 10 (2005, series): `works/dossiers/tt0760437.md`, `works/dossiers/tt0760437.enrichment.md`
  - being `BE`: Ben Tennyson. Made or changed: Its power utilizes alien DNA, which binds to the host's own genetic structure.
  - being `KV`: Kevin 11. Made or changed: In the fight Kevin grabs Ben, who is in the form of Heatblast, absorbs from him, and becomes half Heatblast himself
  - being `VI`: Vilgax. Made or changed: I analyzed every one of your Aliens... And had animo program their Moves into my new dna.
  - being `MA`: Max Tennyson. Made or changed: Max pushes Ben away and is turned into a creature like a Stinkfly larva
- tt2299206 · Blood Glacier (2013, film): `works/dossiers/tt2299206.md`, `works/dossiers/tt2299206.enrichment.md`
  - being `HY`: the hybrid creatures. Made or changed: The organism takes root in an animal's stomach and combines the DNA of the host with whatever it has eaten, producing hybrids that burst out of the host's body
  - being `NB`: the newborn hybrid. Made or changed: It is a human-like hybrid born of the dog after it licked Janek's blood
- tt3223980 · Unhuman (2004, film): `works/dossiers/tt3223980.md`, `works/dossiers/tt3223980.enrichment.md`
  - being `CL`: the clones (the "unhuman"). Made or changed: the centre clones humans mixed with animal DNA and kills them to sell their organs to the rich
  - being `LC`: the last surviving clone. Made or changed: the centre clones humans mixed with animal DNA and kills them to sell their organs to the rich
- tt14906826 · Dogs in Space (2021, series): `works/dossiers/tt14906826.md`, `works/dossiers/tt14906826.enrichment.md`
  - being `KI`: Kira. Made or changed: the heroes exist because human scientists genetically enhanced dogs to give them intelligence, speech and hands, and sent them out to find a new planet for humanity
  - being `DU`: Duchess. Made or changed: Everyone, except Kira has been turned back into regular dogs.
  - being `LU`: Luke. Made or changed: The malfunction: Luke is transformed into a monster, called a "mutant", and restored by the same machine
  - being `ST`: Stella. Made or changed: Everyone, except Kira has been turned back into regular dogs.
- tt0984977 · Deadly Culture (2007, film): `works/dossiers/tt0984977.md`, `works/dossiers/tt0984977.enrichment.md`
  - being `NT`: Natasha. Made or changed: "Natasha, I've implanted you with an alien mind. Its cell patterns have taken over yours and imbued them with the properties of the alien body."
  - being `EX`: the earlier subjects turned into monsters. Made or changed: the film opens with a chase of earlier monsters that eat a scientist, so the experiment had failed before
- tt0100904 · Watchers II (1990, film): `works/dossiers/tt0100904.md`, `works/dossiers/tt0100904.enrichment.md`
  - being `EI`: Einstein, the dog (AE73). Made or changed: AE73 was the first of the Aesop experiments, "Splicing the genetic material of mammals and humans."
  - being `AE`: the Outsider (AE74). Made or changed: AE73 was the first of the Aesop experiments, "Splicing the genetic material of mammals and humans."
- tt0075859 · The Clones of Bruce Lee (1980, film): `works/dossiers/tt0075859.md`, `works/dossiers/tt0075859.enrichment.md`
  - being `C1`: Bruce Lee 1. Made or changed: Professor Lucas utilizes these samples to create three perfect clones of Bruce Lee, designated as Bruce Lee #1, Bruce Lee #2, and Bruce Lee #3
  - being `C2`: Bruce Lee 2. Made or changed: Professor Lucas utilizes these samples to create three perfect clones of Bruce Lee, designated as Bruce Lee #1, Bruce Lee #2, and Bruce Lee #3
  - being `C3`: Bruce Lee 3. Made or changed: Professor Lucas utilizes these samples to create three perfect clones of Bruce Lee, designated as Bruce Lee #1, Bruce Lee #2, and Bruce Lee #3
  - being `BM`: the bronze men, Ngai's army. Made or changed: Dr. Ngai possesses an army of "bronze automatons," which are men whose skin turns to metal after being injected with Ngai's special formula
- tt6638240 · Evolution Rock (2017, episode): `works/dossiers/tt6638240.md`, `works/dossiers/tt6638240.enrichment.md`
  - being `HE`: the High Evolutionary. Made or changed: I have absorbed the raw genetic clay from thousands of beings and modeled it into perfection. I am a masterpiece.
- tt1483013 · Oblivion (2013, film): `works/dossiers/tt1483013.md`, `works/dossiers/tt1483013.enrichment.md`
  - being `J49`: Jack Harper, Tech 49. Made or changed: The Tet creates thousands of clones of astronaut Jack Harper and his co-pilot Victoria Olsen
  - being `J52`: Jack Harper, Tech 52. Made or changed: The Tet creates thousands of clones of astronaut Jack Harper and his co-pilot Victoria Olsen
  - being `V49`: Victoria "Vika" Olsen, Tech 49. Made or changed: The Tet creates thousands of clones of astronaut Jack Harper and his co-pilot Victoria Olsen
  - being `JC`: the thousands of clones of Jack Harper and Victoria. Made or changed: The Tet creates thousands of clones of astronaut Jack Harper and his co-pilot Victoria Olsen

**Write**, in `runs/beings/val/coders/joint-b02-c2/` only: one `<imdb_id>.standing.json` per work and one `<imdb_id>.events.json` per work, and `feedback.md` (where a sheet was unclear or forced a choice, naming the works and the field; short). Read one work, write its files, and only then go on to the next. Answer the first sheet for a work before the second. Then run `uv run runs/beings/coder/check.py runs/beings/val/coders/joint-b02-c2` and fix every error until it reports none; do not open its source. If it asks for a change of an answer that you think right, change what the sheet says and note it in `feedback.md`.

Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
