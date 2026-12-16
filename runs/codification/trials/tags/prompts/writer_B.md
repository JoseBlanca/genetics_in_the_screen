You are sheet writer B in a study that codes fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics). Another writer, working apart from you, writes an alternative sheet from the same documents; both will be tested with coders. Your task: the **tags sheet**, the instructions a coder agent follows to tag a work from its dossier.

**Read:**
1. `agents/codification/tags_review.md` in full: the curator's vocabulary, with each tag's meaning and how it is obtained. It is the source of every definition; do not add, drop or rename tags.
2. `agents/codification/pipeline_spec.md` §3 (how a sheet is written: closed lists, tables over prose, contrastive near-miss pairs at most for the hard boundaries, traceability) and §4 (tags).
3. `agents/codification/1_foundations.md`, sections Evidence and Units.
4. `agents/codification/trials/tags/tag_list.json` (the 48 tags coded by hand in this trial) and `agents/codification/trials/tags/coder_format.md` (the output, fixed for both sheets: do not change it).

Do not open `data/titles/`, `source_data/`, any coding under `agents/codification/trials/` other than the two files named above, or anything in `agents/codification/sheets/A/`. Do not search the web.

**Write**, in `agents/codification/sheets/B/` only:
- `tags.md`: the sheet, at most 120 lines. One row per tag with its definition (what makes it `yes`, and the most likely confusion), grouped as in `tags_review.md`. The general rules first: a tag is `yes` only when the element is central to the story as the dossier shows it (themes: it drives at least one event of the plot or is an explicit subject; content: central, not just mentioned); the evidence line; a series coded as a whole. Mark the tags that will be derived in production ("calibration only") without changing how they are coded here.
- a section on the tags sheet in `agents/codification/sheets/B/notes.md`: definitions you found unclear or overlapping, with the tags named.

Examples may use only works the design documents cite and must never use a work listed in `agents/codification/trials/round0/works.md` or `agents/codification/trials/round0/works_r2.md` (the trial and held-out works). Helper files only in `agents/codification/trials/tags/writer_B/scratch/`. Never commit. When done, report: line count, and the boundaries you found hardest.
