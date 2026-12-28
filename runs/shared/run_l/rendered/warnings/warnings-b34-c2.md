You are warnings coder warnings-b34-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to the fields that drive its story, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `runs/shared/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that its table of stories names for it, in episode order; skip the episodes the table marks as only a mention. A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Work from the files, not from memory of the works. Run `runs/shared/code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt6135682 Marvel's Spider-Man: runs/shared/run_l/dossiers/tt6135682.md, runs/shared/run_l/dossiers/tt6135682.enrichment.md, runs/shared/run_l/codings/tt6135682/facts.json; units: Jackal's spider army, Rhino, Ep S1E11 "Halloween Moon", Lizard, Hobgoblin, Ep S2E5 "School of Hard Knocks", Ep S2E18 "Cloak and Dagger", Synthetic symbiote and Dark Goblin
    - fields: Jackal's spider army: genetic (central), medical (relevant), medical_research (relevant); Rhino: genetic (central), medical (relevant), medical_research (relevant), nature_study (mention); Ep S1E11 "Halloween Moon": genetic (central), medical (relevant), medical_research (relevant); Lizard: genetic (central), medical (relevant), medical_research (relevant); Hobgoblin: genetic (relevant), medical (relevant), medical_research (central); Ep S2E5 "School of Hard Knocks": genetic (relevant), medical_research (central); Ep S2E18 "Cloak and Dagger": medical_research (relevant); Synthetic symbiote and Dark Goblin: genetic (central), medical (relevant), medical_research (relevant)
    - settled storylines (units): Jackal's spider army (arc: tt7082912, tt7275002, tt7275008, tt7772376, tt7772378, tt7866166, tt7866168, tt7866174, tt7866178, tt7866180); Rhino (arc: tt7274994, tt7274992, tt7772376, tt8539594, tt12810280); Ep S1E11 "Halloween Moon" (episode: tt7287124); Lizard (arc: tt7772374, tt12935760); Hobgoblin (arc: tt7866182, tt7866184); Ep S2E5 "School of Hard Knocks" (episode: tt8592028); Ep S2E18 "Cloak and Dagger" (episode: tt11000944); Synthetic symbiote and Dark Goblin (arc: tt12128334, tt12360828, tt12810280, tt12935760)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run runs/shared/code/warning_coding.py check runs/shared/run_l/warnings/warnings-b34-c2 --codings runs/shared/run_l/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/shared/run_l/warnings/warnings-b34-c2/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/shared/run_l/warnings/warnings-b34-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
