You are warnings coder warnings-b29-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to the fields that drive its story, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `runs/shared/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that its table of stories names for it, in episode order; skip the episodes the table marks as only a mention. A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Work from the files, not from memory of the works. Run `runs/shared/code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt1740299 The Man in the High Castle: runs/shared/run_l/dossiers/tt1740299.md, runs/shared/run_l/dossiers/tt1740299.enrichment.md, runs/shared/run_l/codings/tt1740299/facts.json; units: Thomas Smith's inherited disease, Lebensborn, Helen's analysis with Dr. Ryan
    - fields: Thomas Smith's inherited disease: genetic (central), medical (relevant); Lebensborn: genetic (relevant), mind_not_stated (mention); Helen's analysis with Dr. Ryan: genetic (mention), psychiatric (central)
    - settled storylines (units): Thomas Smith's inherited disease (arc: tt4845296, tt5646866, tt5673892, tt5880462, tt5880476, tt6039452, tt5952350, tt6386614, tt6386620, tt6386624, tt6386632, tt6386636, tt6386638, tt6386640); Lebensborn (arc: tt5833860, tt5880462, tt6386614, tt6386620, tt6386632, tt6386630, tt6386636); Helen's analysis with Dr. Ryan (arc: tt6386620, tt6386624, tt6386632, tt6386630, tt6386634, tt6386636)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run runs/shared/code/warning_coding.py check runs/shared/run_l/warnings/warnings-b29-c2 --codings runs/shared/run_l/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/shared/run_l/warnings/warnings-b29-c2/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/shared/run_l/warnings/warnings-b29-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
