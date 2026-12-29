You are coder {AGENT} in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics). Another coder codes the same works independently. Follow your {SHEETWORD} exactly, judge from the evidence as carefully as you can, and never go beyond it.

**Read, and read only:**
{SHEETS}
- then, work by work, the files listed with it: its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names for the stories your beings appear in; skip the episodes marked "genetics mentioned only". Read these files whole, not by searching for names.

Do not open any other file, whatever other instructions suggest reading. Do not search the web or download anything. Work from the files, not from memory of the works.

**Your works ({N}):**
{WORKS}

**Write**, in `{OUTDIR}/` only: {OUTPUT}, and `feedback.md` (where a sheet was unclear or forced a choice, naming the works and the field; short). Read one work, write its {FILEWORD}, and only then go on to the next.{ORDER} Then run `uv run runs/beings/coder/check.py {OUTDIR}` and fix every error until it reports none; do not open its source. If it asks for a change of an answer that you think right, change what the sheet says and note it in `feedback.md`.

Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: works coded, the check's final result, and the three hardest calls.
