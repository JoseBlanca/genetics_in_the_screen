You are coder wpeople-b6-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/warning_people.md` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for its genetic stories; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt0432021 · Resident Evil: Extinction (2007, film): `works/dossiers/tt0432021.md`, `works/dossiers/tt0432021.enrichment.md`
- tt3257582 · Pokémon the Movie: Genesect and the Legend Awakened (2013, film): `works/dossiers/tt3257582.md`, `works/dossiers/tt3257582.enrichment.md`
- tt6638240 · Evolution Rock (2017, episode): `works/dossiers/tt6638240.md`, `works/dossiers/tt6638240.enrichment.md`
- tt3450958 · War for the Planet of the Apes (2017, film): `works/dossiers/tt3450958.md`, `works/dossiers/tt3450958.enrichment.md`
- tt1483013 · Oblivion (2013, film): `works/dossiers/tt1483013.md`, `works/dossiers/tt1483013.enrichment.md`
- tt0101962 · Godzilla vs. King Ghidorah (1991, film): `works/dossiers/tt0101962.md`, `works/dossiers/tt0101962.enrichment.md`
- tt0374455 · Stargate Atlantis (2004, series): `works/dossiers/tt0374455.md`, `works/dossiers/tt0374455.enrichment.md`
- tt14202642 · Breakfast and Dinner (2013, film): `works/dossiers/tt14202642.md`, `works/dossiers/tt14202642.enrichment.md`
- tt0123816 · Earth: Final Conflict (1997, series): `works/dossiers/tt0123816.md`, `works/dossiers/tt0123816.enrichment.md`
- tt0131613 · Teenage Mutant Ninja Turtles (1987, series): `works/dossiers/tt0131613.md`, `works/dossiers/tt0131613.enrichment.md`

**Write**, in `runs/being_pilot/main/coders/wpeople-b6-c1/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py runs/being_pilot/main/coders/wpeople-b6-c1` and fix every error until it reports none; do not open its source.

Helper files only in `runs/being_pilot/main/coders/wpeople-b6-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
