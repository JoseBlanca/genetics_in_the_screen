You are warnings coder warnings-b21-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to genetics, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `docs/agent_docs/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `works/dossiers/episodes/` that its table "The genetic stories" names for it, in episode order; skip the episodes the table marks "genetics mentioned only". A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder and the fact codings listed with your works. Do not search the web or download anything. Work from the files, not from memory of the works. Run `code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt0213327 Andromeda: works/dossiers/tt0213327.md, works/dossiers/tt0213327.enrichment.md, runs/codification/batch4/main/codings/tt0213327/facts.json; units: Ep 1.5 "Double Helix", Ep 1.9 "A Rose in the Ashes", The reincarnated Progenitor, Ep 1.15 "Forced Perspective", Ep 1.18 "The Devil Take the Hindmost", Ep 2.8 "Home Fires", Genetic purity: Genites and Templars, Ep 3.14 "The Right Horse", Ep 4.14 "The Others", Ep 5.3 "Phear Phactor Phenom", The mother of the Nietzscheans
    - settled storylines (units): Ep 1.5 "Double Helix" (episode: tt0512235); Ep 1.9 "A Rose in the Ashes" (episode: tt0512215); The reincarnated Progenitor (arc: tt0512256, tt0512310, tt0512246, tt0512312, tt0512233, tt0512231, tt0512265, tt0512302); Ep 1.15 "Forced Perspective" (episode: tt0512242); Ep 1.18 "The Devil Take the Hindmost" (episode: tt0512271); Ep 2.8 "Home Fires" (episode: tt0512245); Genetic purity: Genites and Templars (arc: tt0512246, tt0512309, tt0512217); Ep 3.14 "The Right Horse" (episode: tt0512288); Ep 4.14 "The Others" (episode: tt0512285); Ep 5.3 "Phear Phactor Phenom" (episode: tt0512260); The mother of the Nietzscheans (arc: tt0512264, tt0512255, tt0512259, tt0512257, tt0512277)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run code/warning_coding.py check runs/codification/batch4/main/warnings/warnings-b21-c1 --codings runs/codification/batch4/main/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/codification/batch4/main/warnings/warnings-b21-c1/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/codification/batch4/main/warnings/warnings-b21-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
