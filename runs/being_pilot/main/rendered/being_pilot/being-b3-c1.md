You are coder being-b3-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/being.md` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for the stories your beings appear in; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt7588054 · Roswell, New Mexico (2019, series): `works/dossiers/tt7588054.md`, `works/dossiers/tt7588054.enrichment.md`
  - being `PAT`: Patricia Harris DeLuca. Made or changed: Maria's new ability explained by her family: experiments at Caulfield "warped your family's alien ability"
  - being `LIZ`: Liz Ortecho. Made or changed: Shivani exposes them both to the mist
  - being `MAX`: Max Evans. Made or changed: Theo, Nora and Louise then stole Jones's DNA, made Max and altered him so that he could not be cloned; through the bond Jones was altered too
- tt0076649 · SS Hell Camp (1977, film): `works/dossiers/tt0076649.md`, `works/dossiers/tt0076649.enrichment.md`
  - being `BE`: the Beast. Made or changed: This involves the creation of a genetic, incubus-like mutant human beast, described as a "subspecies of human being" that represents a step forward in the creation of the "perfect race"
- tt14169960 · All of Us Are Dead (2022, series): `works/dossiers/tt14169960.md`, `works/dossiers/tt14169960.enrichment.md`
  - being `JS`: Lee Jin-su. Made or changed: He injected Jin-su with the virus, hoping to remove his fear so he could stand up to tormentors.
  - being `CS`: Lee Cheong-san. Made or changed: Cheong-san, who caused Gwi-nam's infection, argues that Nam-ra is infected; she does not turn, but says she wanted to bite Su-hyeok and offers to leave [series enrich_1] [dialogue].
  - being `GN`: Gwi-nam. Made or changed: Students who are bitten but stay conscious, with cold hands but more strength and keen senses, appear: the bully Gwi-nam, the outcast Eun-ji and class president Nam-ra ("half-bie", a word made up by Dae-su) [enrich_1] [dialogue: tt16861722].
- tt0636177 · Unnatural Selection (2000, episode): `works/dossiers/tt0636177.md`, `works/dossiers/tt0636177.enrichment.md`
  - being `RN`: Renata. Made or changed: Renata is revealed to be a human–ape hybrid made from Hargrove's genes ("Your my blood; my genes") whose mother was an ape-woman
  - being `AP`: the altered ape-men. Made or changed: For instance this creature over the years I've been altering his genetic structure.
- tt0684172 · Polymorph (1989, episode): `works/dossiers/tt0684172.md`, `works/dossiers/tt0684172.enrichment.md`
  - being `PM`: the first polymorph. Made or changed: Apparently, it was an attempt to create the ultimate warrior, a mutant that changes shape to deceive its enemies.
- tt1972022 · Clone Wars (2011, episode): `works/dossiers/tt1972022.md`, `works/dossiers/tt1972022.enrichment.md`
  - being `MC`: the evil Mecnun clone. Made or changed: Professor, you will clone a person named Mecnun. We will bring his blood to you. You will mix a little bit of my blood into his and this way we will get -an evil Mecnun.
- tt0965394 · Sanctuary (2008, series): `works/dossiers/tt0965394.md`, `works/dossiers/tt0965394.enrichment.md`
  - being `CEN`: the giant centipedes. Made or changed: Wikipedia says that it "caused the blood to contaminate the centipedes and mutated them"
  - being `CRE`: the parasite that becomes a new life form. Made or changed: She proposes to implant the larva of a segmented worm in Abby's stomach wall, in the hope that the invading DNA will move into the simpler life form.
  - being `MAG`: Dr. Helen Magnus. Made or changed: Each of the Five was changed: Griffin's molecules became photosensitive, Watson's mind grew, Druitt could teleport, Magnus gained longevity, and in Tesla the blood brought out vampire traits dormant in his genes
- tt0130423 · The Third Twin (1997, film): `works/dossiers/tt0130423.md`, `works/dossiers/tt0130423.enrichment.md`
  - being `SL`: Steve Logan. Made or changed: These clones were placed in future mothers’ wombs behind their backs as part of a plan to create enhanced soldiers.
  - being `RA`: the rapist, Jones's adopted son. Made or changed: These clones were placed in future mothers’ wombs behind their backs as part of a plan to create enhanced soldiers.
- tt0149027 · Soy leyenda (1967, film): `works/dossiers/tt0149027.md`, `works/dossiers/tt0149027.enrichment.md`
  - being `VM`: the vampires. Made or changed: Transformation of human tissue. Until the emergence of a new being formerly legendary but now real: The vampire.
  - being `VI`: Virginia, Neville's wife. Made or changed: Flashbacks show the illness of his wife Virginia, her illegal burial and her return
- tt0486761 · Leroy & Stitch (2006, film): `works/dossiers/tt0486761.md`, `works/dossiers/tt0486761.enrichment.md`
  - being `ST`: Stitch (Experiment 626). Made or changed: their mission to capture and repurpose Jumba’s 624 experiments on Earth
  - being `LE`: Leroy (Experiment 629). Made or changed: Jumba creates Leroy using Stitch’s genetic template under threat from Hämsterviel
  - being `EX`: Jumba's other experiments on Earth. Made or changed: their mission to capture and repurpose Jumba’s 624 experiments on Earth

**Write**, in `runs/being_pilot/main/coders/being-b3-c1/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py runs/being_pilot/main/coders/being-b3-c1` and fix every error until it reports none; do not open its source.

Helper files only in `runs/being_pilot/main/coders/being-b3-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
