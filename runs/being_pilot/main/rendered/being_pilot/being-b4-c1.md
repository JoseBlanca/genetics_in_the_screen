You are coder being-b4-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/being.md` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for the stories your beings appear in; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt26785742 · Ape vs. Mecha Ape (2023, film): `works/dossiers/tt26785742.md`, `works/dossiers/tt26785742.enrichment.md`
  - being `AE`: Abraham, the giant ape. Made or changed: returns to Earth and has grown to giant size because of a green substance on the capsule
- tt1871717 · Mr. Tickleschmootz (2011, episode): `works/dossiers/tt1871717.md`, `works/dossiers/tt1871717.enrichment.md`
  - being `CL`: the clone of the hamster. Made or changed: A replacement hamster would have to be exactly the same. Exactly the same. That's it, I'll give her a clone!
- tt2679042 · Hitman: Agent 47 (2015, film): `works/dossiers/tt2679042.md`, `works/dossiers/tt2679042.enrichment.md`
  - being `A47`: Agent 47. Made or changed: The resulting Agents were genetically enhanced humans who were stronger, faster, and more intelligent than normal humans, and were programmed to feel no emotion or remorse
  - being `KA`: Katia van Dees. Made or changed: 47 explains to Katia that she is also an Agent, designed by her father to be better than 47
- tt0189973 · Lupin the 3rd: Crisis in Tokyo (1998, film): `works/dossiers/tt0189973.md`, `works/dossiers/tt0189973.enrichment.md`
  - being `MA`: Mariya Isshiki (Maria). Made or changed: cured his daughter's serious illness with gene therapy and found, as a by-product, the gene sequence for precognition
  - being `SU`: Michael Suzuki (the real one, posing as the bodyguard Gondo). Made or changed: The real Suzuki turns out to be his bodyguard Gondō, whose body is genetically modified
  - being `DB`: the double of Suzuki. Made or changed: the "Suzuki" shot by Jigen was a double, implied to be his clone
- tt0095525 · Light Years (1987, film): `works/dossiers/tt0095525.md`, `works/dossiers/tt0095525.enrichment.md`
  - being `MT`: Metamorphis (Metamorph). Made or changed: Result of an ancient genetic experiment by Gandaharian scientists that escaped control
  - being `DF`: the Deformed (the Transformed). Made or changed: The Deformed were "accidentally created via genetic experimentation by Gandahar's scientists"
  - being `MM`: the Men of Metal. Made or changed: the aged Metamorphis, whose cells can no longer regenerate, created the Men of Metal to travel back in time and capture Gandaharians
- tt0318819 · WXIII: Patlabor the Movie 3 (2001, film): `works/dossiers/tt0318819.md`, `works/dossiers/tt0318819.enrichment.md`
  - being `WX`: Wasted XIII, the creature. Made or changed: She has been conducting secret experiments, synthesizing a biological entity (WXIII) using her daughter’s cancer cells and the Nishiwaki Cell
- tt0434694 · Mobile Suit Gundam SEED Destiny (2004, series): `works/dossiers/tt0434694.md`, `works/dossiers/tt0434694.enrichment.md`
  - being `KI`: Kira Yamato. Made or changed: A man answers that with the ultimate technology he will make his son "the ultimate Coordinator"
  - being `RZ`: Rey Za Burrel. Made or changed: Two sources say that he and Rau Le Creuset are clones of Al Da Flaga, sold to pay for the Ultimate Coordinator project
  - being `RL`: Rau Le Creuset. Made or changed: Two sources say that he and Rau Le Creuset are clones of Al Da Flaga, sold to pay for the Ultimate Coordinator project
- tt0439533 · Dead Leaves (2004, film): `works/dossiers/tt0439533.md`, `works/dossiers/tt0439533.enrichment.md`
  - being `GL`: Galactica. Made or changed: Pandy gives birth to Retro's mutant child, who kills Galactica and, after she absorbs 666 and 777 and turns into a giant caterpillar, destroys her and the station
  - being `IN`: the inmates. Made or changed: Galactica oversees cloning and genetic engineering experiments that produce deformed, expendable inmates
  - being `SS`: the guards 666 and 777. Made or changed: 666 and 777 are products of the prison's bio-weapons experiments
- tt0100904 · Watchers II (1990, film): `works/dossiers/tt0100904.md`, `works/dossiers/tt0100904.enrichment.md`
  - being `EI`: Einstein, the dog (AE73). Made or changed: AE73 was the first of the Aesop experiments, "Splicing the genetic material of mammals and humans."
  - being `AE`: the Outsider (AE74). Made or changed: AE73 was the first of the Aesop experiments, "Splicing the genetic material of mammals and humans."
- tt0146233 · Repligator (1996, film): `works/dossiers/tt0146233.md`, `works/dossiers/tt0146233.enrichment.md`
  - being `OL`: Dr. Stan Oliver. Made or changed: takes over the project and combines the two lines of research, using the replicator to turn men into brainwashed women or make homely women beautiful
  - being `SO`: the soldier of the demonstration, later Gator Babe. Made or changed: During the coding process, we stretched out the male elements, leaving just the female genetic elements.
  - being `HA`: Dr. Laurel Hardy. Made or changed: takes over the project and combines the two lines of research, using the replicator to turn men into brainwashed women or make homely women beautiful

**Write**, in `runs/being_pilot/main/coders/being-b4-c1/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py runs/being_pilot/main/coders/being-b4-c1` and fix every error until it reports none; do not open its source.

Helper files only in `runs/being_pilot/main/coders/being-b4-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
