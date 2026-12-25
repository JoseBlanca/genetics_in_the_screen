You are storyline adjudicator split-adj-tt0112173 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two splitters divided the series below into storylines, independently, and their splits differ. You decide the split every later coder will use, following the rules exactly.

**Read, and read only:**
1. `runs/shared/sheets/facts.md`, section 2 only ("Fields, central_conflict and units"): the rows "whole work", "anthology", "units", "storylines", "setting only" and "thin series" are the rules;
2. the two splits listed with the series (`split analyst 1`, `split analyst 2`): their storylines, what they left out, and their doubts;
3. the series' enrichment file (its table of stories and the paragraphs on each story), its dossier, and the episode dossiers in `runs/shared/run_b/dossiers/episodes/<episode id>.md` where the two splits differ.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside the files named here and your own folder. Do not search the web or download anything.

**Your series (1):**
- tt0112173 — Space: Above and Beyond — dossier `runs/shared/run_b/dossiers/tt0112173.md`; enrichment `runs/shared/run_b/dossiers/tt0112173.enrichment.md`; split analyst 1 `runs/shared/run_b/split/split-b01-c1/tt0112173.storylines.json`; split analyst 2 `runs/shared/run_b/split/split-b01-c2/tt0112173.storylines.json`
    - fields: genetic (central), reproductive (central), medical (relevant), psychiatric (relevant), psychological (relevant), mind_not_stated (relevant)
    - fields of its storylines: In Vitroes (tt0706368, tt0706365, tt0706362, tt0706380, tt0706361): genetic (central), reproductive (central); Hawkes conditioned to kill (tt0706362): mind_not_stated (relevant); West's memory treatment (tt0706372): medical (mention), psychiatric (central); Damphousse tested by Psi Ops (tt0706364): medical (mention), psychological (central); McQueen's ear operation (tt0706374): genetic (mention), reproductive (mention), medical (relevant); Hawkes's addiction (tt0706369): genetic (mention), medical (relevant)

**How to settle:**
- Where the splits agree (the same storyline with the same episodes), keep it, with the first splitter's label.
- Where they differ (the basis, a storyline split or merged, an episode in or out, an arc's end), read the episodes concerned and decide by the rules: an arc runs as long as its central conflict does; a stand-alone episode is a storyline only when an act of a field, or a claim about it, drives its plot; similar stand-alone episodes are never grouped. Never split the difference.

**Write**, in `runs/shared/run_b/split/split-adj-tt0112173/` only, one `<imdb_id>.storylines.json` per series, in the splitters' format, with `"agent": "split-adj-tt0112173"` and your own remaining doubts; and `adjudications.md`: one line per difference you settled (what each splitter did, what you chose, and why in a few words). Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_b --stage split --agent split-adj-tt0112173` and fix every error it reports (do not open its source: the rules and this format are yours).

Helper files only in `runs/shared/run_b/split/split-adj-tt0112173/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: the settled basis and storylines, how many differences, and which splitter each went to.
