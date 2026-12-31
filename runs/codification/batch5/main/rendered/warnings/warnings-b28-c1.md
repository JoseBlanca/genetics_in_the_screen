You are warnings coder warnings-b28-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to genetics, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `docs/agent_docs/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `works/dossiers/episodes/` that its table "The genetic stories" names for it, in episode order; skip the episodes the table marks "genetics mentioned only". A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder and the fact codings listed with your works. Do not search the web or download anything. Work from the files, not from memory of the works. Run `code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt5296406 Designated Survivor: works/dossiers/tt5296406.md, works/dossiers/tt5296406.enrichment.md, runs/codification/batch5/main/codings/tt5296406/facts.json; units: The engineered flu, Ep S1E8 "The Results", Seth's donor-conceived daughter, Moss and the Alzheimer's gene
    - settled storylines (units): The engineered flu (arc: tt8962246, tt8962248, tt8962250, tt8962252, tt8962254, tt8962256, tt8962260, tt8962262, tt8962264); Ep S1E8 "The Results" (episode: tt6136690); Seth's donor-conceived daughter (arc: tt8962246, tt8962248, tt8962250, tt8962252, tt8962262, tt8962264); Moss and the Alzheimer's gene (arc: tt8962248, tt8962264)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run code/warning_coding.py check runs/codification/batch5/main/warnings/warnings-b28-c1 --codings runs/codification/batch5/main/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/codification/batch5/main/warnings/warnings-b28-c1/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/codification/batch5/main/warnings/warnings-b28-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
