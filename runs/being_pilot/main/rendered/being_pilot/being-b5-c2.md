You are coder being-b5-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/being.md` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for the stories your beings appear in; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt0452718 · Surface (2005, series): `works/dossiers/tt0452718.md`, `works/dossiers/tt0452718.enrichment.md`
  - being `CR`: the sea creatures. Made or changed: The creature was engineered, by her and about 2,500 others. Asked why, she answers: "Because we could."
  - being `LE`: Davis Lee. Made or changed: We know his research made those things in the ocean. Just like he made you.
  - being `MI`: Miles Barnett. Made or changed: after Nim licks his wounds Miles develops some of the creatures' abilities
- tt2215797 · Zero Hour (2013, series): `works/dossiers/tt2215797.md`, `works/dossiers/tt2215797.enrichment.md`
  - being `CL`: the clone of Christ carried by Lynch. Made or changed: the girls were only "the first round of experiments", and she will carry the child herself
  - being `CA`: the clone of Christ carried by Alima. Made or changed: Then Alima recovers, "like someone rebooted her system", and the implant is viable
  - being `CY`: the clone of Christ implanted in Yamin. Made or changed: The implanted girl's heart stops, and the attempt fails
- tt8707622 · Rogue Trooper (2026, film): `works/dossiers/tt8707622.md`, `works/dossiers/tt8707622.enrichment.md`
  - being `RT`: 19, "Rogue". Made or changed: They created the "genetic infantryman"
  - being `SQ`: Helm, Bagman and Gunnar, 19's squad mates. Made or changed: They created the "genetic infantryman"
  - being `GI`: the Genetic Infantrymen. Made or changed: They created the "genetic infantryman"
- tt5515212 · Big Hero 6: The Series (2017, series): `works/dossiers/tt5515212.md`, `works/dossiers/tt5515212.enrichment.md`
  - being `CH`: Chris. Made or changed: the wiki's statement that Di made him, a genetically engineered human
  - being `DI`: Diane "Di" Amara. Made or changed: with weeks to live she made a clone of herself, Diane, to find the cure, and went into cryo-stasis
  - being `HI`: Hiro Hamada. Made or changed: Chris overpowers her, and Di puts the patch on Hiro.
- tt0201391 · Roswell (1999, series): `works/dossiers/tt0201391.md`, `works/dossiers/tt0201391.enrichment.md`
  - being `MAX`: Max Evans. Made or changed: She says they lived before and died in the war that enslaves their planet, and that they were cloned, mixed with human genetic material and made again as human beings
  - being `MIC`: Michael Guerin. Made or changed: She says they lived before and died in the war that enslaves their planet, and that they were cloned, mixed with human genetic material and made again as human beings
  - being `TES`: Tess Harding. Made or changed: She says they lived before and died in the war that enslaves their planet, and that they were cloned, mixed with human genetic material and made again as human beings
- tt0684950 · Eat My Cookies/Ren's Bitter Half (1994, episode): `works/dossiers/tt0684950.md`, `works/dossiers/tt0684950.enrichment.md`
  - being `EV`: Evil Ren. Made or changed: Ren steals the substance and shakes it, and it erupts on him
  - being `ST`: Stimpy. Made or changed: I'm a genetic engineer, Ren, and I've been toying with the very fabric of life. ... I've got thrice the heinie now. And I did it all with my new genetic recipe: the xb49 gene splicing formula.
  - being `IN`: Indifferent Ren. Made or changed: Ren steals the substance and shakes it, and it erupts on him
- tt0094074 · Superman IV: The Quest for Peace (1987, film): `works/dossiers/tt0094074.md`, `works/dossiers/tt0094074.enrichment.md`
  - being `NU`: Nuclear Man. Made or changed: Lex Luthor steals a strand of Superman’s hair and uses it to create a "genetic matrix" (or "genetic stew"). This matrix is attached to a nuclear missile. When Superman throws the missile into the Sun, the matrix interacts with the solar energy to create Nuclear Man, a superhuman entity.
- tt0052969 · The Killer Shrews (1959, film): `works/dossiers/tt0052969.md`, `works/dossiers/tt0052969.enrichment.md`
  - being `SH`: the giant shrews. Made or changed: His experiments have produced mutant, wolf-sized shrews that escaped through Jerry's drunken negligence and are breeding in the wild [wikipedia_en].
- tt6656238 · The Rain (2018, series): `works/dossiers/tt6656238.md`, `works/dossiers/tt6656238.enrichment.md`
  - being `RA`: Rasmus Andersen. Made or changed: when Rasmus had an unknown illness Frederik injected doses of a virus into him, curing him, and that this virus was later found to be the one in the rain
  - being `FI`: Fie. Made or changed: Rasmus has Fie prepped for "the transformation" against her protests
  - being `SA`: Sarah. Made or changed: At the end Sarah's body opens its eyes and gasps, the virus spreading through her veins
- tt5296406 · Designated Survivor (2016, series): `works/dossiers/tt5296406.md`, `works/dossiers/tt5296406.enrichment.md`
  - being `ST`: Stephanie Kapoor. Made or changed: Stephanie Kapoor, conceived with sperm he sold as a student, finds him through it

**Write**, in `runs/being_pilot/main/coders/being-b5-c2/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py runs/being_pilot/main/coders/being-b5-c2` and fix every error until it reports none; do not open its source.

Helper files only in `runs/being_pilot/main/coders/being-b5-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
