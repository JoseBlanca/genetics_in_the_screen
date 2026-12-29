You are coder wbeings-b2-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/warning_beings.md` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for its genetic stories; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt2299206 · Blood Glacier (2013, film): `works/dossiers/tt2299206.md`, `works/dossiers/tt2299206.enrichment.md`
- tt0218791 · Sherlock Holmes in the 22nd Century (1999, series): `works/dossiers/tt0218791.md`, `works/dossiers/tt0218791.enrichment.md`
- tt6162158 · Jungle Emperor: The Brave Can Change the Future (2009, film): `works/dossiers/tt6162158.md`, `works/dossiers/tt6162158.enrichment.md`
- tt10365998 · Infinity Pool (2023, film): `works/dossiers/tt10365998.md`, `works/dossiers/tt10365998.enrichment.md`
- tt0075859 · The Clones of Bruce Lee (1980, film): `works/dossiers/tt0075859.md`, `works/dossiers/tt0075859.enrichment.md`
- tt0113950 · Nemesis 3: Prey Harder (1996, film): `works/dossiers/tt0113950.md`, `works/dossiers/tt0113950.enrichment.md`
- tt0091343 · The Kindred (1987, film): `works/dossiers/tt0091343.md`, `works/dossiers/tt0091343.enrichment.md`
- tt0076190 · The Incredible Hulk (1977, film): `works/dossiers/tt0076190.md`, `works/dossiers/tt0076190.enrichment.md`
- tt0079758 · Prophecy (1979, film): `works/dossiers/tt0079758.md`, `works/dossiers/tt0079758.enrichment.md`
- tt14906826 · Dogs in Space (2021, series): `works/dossiers/tt14906826.md`, `works/dossiers/tt14906826.enrichment.md`

**Write**, in `runs/being_pilot/main/coders/wbeings-b2-c2/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py runs/being_pilot/main/coders/wbeings-b2-c2` and fix every error until it reports none; do not open its source.

Helper files only in `runs/being_pilot/main/coders/wbeings-b2-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
