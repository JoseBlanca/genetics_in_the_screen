You are coder wpeople-b4-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/warning_people.md` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for its genetic stories; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works (10):**
- tt0146233 · Repligator (1996, film): `works/dossiers/tt0146233.md`, `works/dossiers/tt0146233.enrichment.md`
- tt0100904 · Watchers II (1990, film): `works/dossiers/tt0100904.md`, `works/dossiers/tt0100904.enrichment.md`
- tt0439533 · Dead Leaves (2004, film): `works/dossiers/tt0439533.md`, `works/dossiers/tt0439533.enrichment.md`
- tt0434694 · Mobile Suit Gundam SEED Destiny (2004, series): `works/dossiers/tt0434694.md`, `works/dossiers/tt0434694.enrichment.md`
- tt0318819 · WXIII: Patlabor the Movie 3 (2001, film): `works/dossiers/tt0318819.md`, `works/dossiers/tt0318819.enrichment.md`
- tt0095525 · Light Years (1987, film): `works/dossiers/tt0095525.md`, `works/dossiers/tt0095525.enrichment.md`
- tt0189973 · Lupin the 3rd: Crisis in Tokyo (1998, film): `works/dossiers/tt0189973.md`, `works/dossiers/tt0189973.enrichment.md`
- tt2679042 · Hitman: Agent 47 (2015, film): `works/dossiers/tt2679042.md`, `works/dossiers/tt2679042.enrichment.md`
- tt1871717 · Mr. Tickleschmootz (2011, episode): `works/dossiers/tt1871717.md`, `works/dossiers/tt1871717.enrichment.md`
- tt26785742 · Ape vs. Mecha Ape (2023, film): `works/dossiers/tt26785742.md`, `works/dossiers/tt26785742.enrichment.md`

**Write**, in `runs/being_pilot/main/coders/wpeople-b4-c2/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py runs/being_pilot/main/coders/wpeople-b4-c2` and fix every error until it reports none; do not open its source.

Helper files only in `runs/being_pilot/main/coders/wpeople-b4-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
