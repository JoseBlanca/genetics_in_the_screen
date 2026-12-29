You are coder {AGENT} in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently. Follow your sheet exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
1. your sheet, `runs/being_pilot/sheets/{SHEET}` (in full, first);
2. for each work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for {SERIES}; skip the episodes marked "genetics mentioned only".

Do not open any other file: not `docs/`, not `works/entries/`, not `works/codings/`, not `results/`, nothing else in `runs/` outside your own folder, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works ({N}):**
{WORKS}

**Write**, in `{OUTDIR}/` only: one `<imdb_id>.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the field). Write each work's file as soon as you have read that work. Then run `uv run runs/being_pilot/check.py {OUTDIR}` and fix every error until it reports none; do not open its source.

Helper files only in `{OUTDIR}/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
