You are coder joint-b01-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics). Another coder codes the same works independently. Follow your sheets exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
- sheet 1, `runs/beings/coder/standing.md` (in full, first);
- sheet 2, `runs/beings/coder/events.md` (in full, first);
- then, work by work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for the stories your beings appear in; skip the episodes marked "genetics mentioned only". Read these files whole, not by searching for names.

Do not open any other file, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt7086706 · Deep Blue Sea 2 (2018, film): `works/dossiers/tt7086706.md`, `works/dossiers/tt7086706.enrichment.md`
  - being `BE`: Bella, the alpha shark. Made or changed: He explains that he has genetically altered the brains of five bull sharks to increase their intelligence, which concerns Misty [wikipedia_en].
  - being `DU`: Carl Durant. Made or changed: Trent reveals to Misty that Carl has been experimenting on himself with a genetics-altering liquid to increase his own intelligence, driven by a phobia that technology will one day rule the world [wikipedia_en].
  - being `SH`: the five engineered bull sharks. Made or changed: He explains that he has genetically altered the brains of five bull sharks to increase their intelligence, which concerns Misty [wikipedia_en].
- tt0076190 · The Incredible Hulk (1977, film): `works/dossiers/tt0076190.md`, `works/dossiers/tt0076190.enrichment.md`
  - being `DA`: Dr. David Banner / the creature. Made or changed: impatient, exposes himself to gamma radiation, unaware that the recalibrated machine gives him a far higher dose
- tt0439533 · Dead Leaves (2004, film): `works/dossiers/tt0439533.md`, `works/dossiers/tt0439533.enrichment.md`
  - being `GL`: Galactica. Made or changed: Pandy gives birth to Retro's mutant child, who kills Galactica and, after she absorbs 666 and 777 and turns into a giant caterpillar, destroys her and the station
  - being `SS`: the guards 666 and 777. Made or changed: 666 and 777 are products of the prison's bio-weapons experiments
  - being `IN`: the inmates. Made or changed: Galactica oversees cloning and genetic engineering experiments that produce deformed, expendable inmates
- tt0318819 · WXIII: Patlabor the Movie 3 (2001, film): `works/dossiers/tt0318819.md`, `works/dossiers/tt0318819.enrichment.md`
  - being `WX`: Wasted XIII, the creature. Made or changed: She has been conducting secret experiments, synthesizing a biological entity (WXIII) using her daughter’s cancer cells and the Nishiwaki Cell
- tt0374454 · The SoulTaker (2001, series): `works/dossiers/tt0374454.md`, `works/dossiers/tt0374454.enrichment.md`
  - being `KY`: Kyosuke Date. Made or changed: And by creating both male and female mutants the aim was to breed them and produce a pure mutant. [tt0374454.enrichment]
  - being `RU`: Runa Tokisaka. Made or changed: And by creating both male and female mutants the aim was to breed them and produce a pure mutant. [tt0374454.enrichment]
  - being `DA`: Daigo Tokisaka. Made or changed: It alters your genetic make-up and transforms humanity into mutants. [tt0374454]
  - being `RV`: Richard Vincent. Made or changed: It alters your genetic make-up and transforms humanity into mutants. [tt0374454]
- tt14169960 · All of Us Are Dead (2022, series): `works/dossiers/tt14169960.md`, `works/dossiers/tt14169960.enrichment.md`
  - being `CS`: Lee Cheong-san. Made or changed: Cheong-san, who caused Gwi-nam's infection, argues that Nam-ra is infected; she does not turn, but says she wanted to bite Su-hyeok and offers to leave [series enrich_1] [dialogue].
  - being `GN`: Gwi-nam. Made or changed: Students who are bitten but stay conscious, with cold hands but more strength and keen senses, appear: the bully Gwi-nam, the outcast Eun-ji and class president Nam-ra ("half-bie", a word made up by Dae-su) [enrich_1] [dialogue: tt16861722].
  - being `NR`: Choi Nam-ra. Made or changed: Cheong-san, who caused Gwi-nam's infection, argues that Nam-ra is infected; she does not turn, but says she wanted to bite Su-hyeok and offers to leave [series enrich_1] [dialogue].
  - being `JS`: Lee Jin-su. Made or changed: He injected Jin-su with the virus, hoping to remove his fear so he could stand up to tormentors.
- tt8322060 · Tremors: Shrieker Island (2020, film): `works/dossiers/tt8322060.md`, `works/dossiers/tt8322060.enrichment.md`
  - being `GR`: the enhanced Graboids. Made or changed: Bill genetically bred the Graboids on the island, making them more powerful and intelligent for his hunt.
  - being `QU`: The Queen. Made or changed: Bill genetically bred the Graboids on the island, making them more powerful and intelligent for his hunt.
- tt1136608 · District 9 (2009, film): `works/dossiers/tt1136608.md`, `works/dossiers/tt1136608.enrichment.md`
  - being `WI`: Wikus van de Merwe. Made or changed: Wikus inspects it and accidentally sprays a black fluid into his face
- tt0096804 · American Ninja 3: Blood Hunt (1989, film): `works/dossiers/tt0096804.md`, `works/dossiers/tt0096804.enrichment.md`
  - being `NI`: the ninja clones. Made or changed: The English source states that Dr. Saxon leads an "army of genetically-engineered ninja clones"
- tt1619880 · Sharktopus (2010, film): `works/dossiers/tt1619880.md`, `works/dossiers/tt1619880.enrichment.md`
  - being `SH`: S-11, the Sharktopus. Made or changed: They succeed in creating an intelligent shark with octopus tentacles, dubbed S-11

**Write**, in `runs/beings/val/coders/joint-b01-c2/` only: one `<imdb_id>.standing.json` per work and one `<imdb_id>.events.json` per work, and `feedback.md` (where a sheet was unclear or forced a choice, naming the works and the field; short). Read one work, write its files, and only then go on to the next. Answer the first sheet for a work before the second. Then run `uv run runs/beings/coder/check.py runs/beings/val/coders/joint-b01-c2` and fix every error until it reports none; do not open its source. If it asks for a change of an answer that you think right, change what the sheet says and note it in `feedback.md`.

Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
