You are storyline adjudicator split-adj-tt12327578 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two splitters divided the series below into storylines, independently, and their splits differ. You decide the split every later coder will use, following the rules exactly.

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md`, section 2 only ("central_conflict and units"): the rows "whole work", "anthology", "units", "storylines", "setting only" and "thin series" are the rules;
2. the two splits listed with the series (`split analyst 1`, `split analyst 2`): their storylines, what they left out, and their doubts;
3. the series' enrichment file (its table "The genetic stories" and the paragraphs on each story), its dossier, and the episode dossiers in `works/dossiers/episodes/<episode id>.md` where the two splits differ.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside the files named here and your own folder. Do not search the web or download anything.

**Your series (1):**
- tt12327578 — Star Trek: Strange New Worlds — dossier `works/dossiers/tt12327578.md`; enrichment `works/dossiers/tt12327578.enrichment.md`; split analyst 1 `runs/codification/batch2/main/split/split-b11-c1/tt12327578.storylines.json`; split analyst 2 `runs/codification/batch2/main/split/split-b11-c2/tt12327578.storylines.json`

**How to settle:**
- Where the splits agree (the same storyline with the same episodes), keep it, with the first splitter's label.
- Where they differ (the basis, a storyline split or merged, an episode in or out, an arc's end), read the episodes concerned and decide by the rules: an arc runs as long as its central conflict does; a stand-alone episode is a storyline only when a genetic act or claim drives its plot; similar stand-alone episodes are never grouped. Never split the difference.

**Write**, in `runs/codification/batch2/main/split/split-adj-tt12327578/` only, one `<imdb_id>.storylines.json` per series, in the splitters' format, with `"agent": "split-adj-tt12327578"` and your own remaining doubts; and `adjudications.md`: one line per difference you settled (what each splitter did, what you chose, and why in a few words). Then run `uv run code/codify.py check --run runs/codification/batch2/main --stage split --agent split-adj-tt12327578` and fix every error it reports (do not open its source: the rules and this format are yours).

Helper files only in `runs/codification/batch2/main/split/split-adj-tt12327578/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: the settled basis and storylines, how many differences, and which splitter each went to.
