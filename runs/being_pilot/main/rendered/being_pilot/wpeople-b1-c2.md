You are coder wpeople-b1-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/warning_people.md` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for its genetic stories; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt0109791 · Felidae (1994, film): `works/dossiers/tt0109791.md`, `works/dossiers/tt0109791.enrichment.md`
- tt0102709 · Primal Rage (1988, film): `works/dossiers/tt0102709.md`, `works/dossiers/tt0102709.enrichment.md`
- tt8589698 · Teenage Mutant Ninja Turtles: Mutant Mayhem (2023, film): `works/dossiers/tt8589698.md`, `works/dossiers/tt8589698.enrichment.md`
- tt5884052 · Pokémon: Detective Pikachu (2019, film): `works/dossiers/tt5884052.md`, `works/dossiers/tt5884052.enrichment.md`
- tt15360764 · Mutation on Mars (2021, film): `works/dossiers/tt15360764.md`, `works/dossiers/tt15360764.enrichment.md`
- tt1234462 · The Pilot Episode Sanction (2008, episode): `works/dossiers/tt1234462.md`, `works/dossiers/tt1234462.enrichment.md`
- tt5957644 · Medusa (2016, episode): `works/dossiers/tt5957644.md`, `works/dossiers/tt5957644.enrichment.md`
- tt0260136 · The Avenging Fist (2001, film): `works/dossiers/tt0260136.md`, `works/dossiers/tt0260136.enrichment.md`
- tt0096804 · American Ninja 3: Blood Hunt (1989, film): `works/dossiers/tt0096804.md`, `works/dossiers/tt0096804.enrichment.md`
- tt1587807 · Mega Piranha (2010, film): `works/dossiers/tt1587807.md`, `works/dossiers/tt1587807.enrichment.md`

**Write**, in `runs/being_pilot/main/coders/wpeople-b1-c2/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py runs/being_pilot/main/coders/wpeople-b1-c2` and fix every error until it reports none; do not open its source.

Helper files only in `runs/being_pilot/main/coders/wpeople-b1-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
