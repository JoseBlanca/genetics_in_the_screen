You are storyline adjudicator split-adj-tt0318913 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two splitters divided the series below into storylines, independently, and their splits differ. You decide the split every later coder will use, following the rules exactly.

**Read, and read only:**
1. `runs/shared/sheets/facts.md`, section 2 only ("Fields, central_conflict and units"): the rows "whole work", "anthology", "units", "storylines", "setting only" and "thin series" are the rules;
2. the two splits listed with the series (`split analyst 1`, `split analyst 2`): their storylines, what they left out, and their doubts;
3. the series' enrichment file (its table of stories and the paragraphs on each story), its dossier, and the episode dossiers in `runs/shared/run_l/dossiers/episodes/<episode id>.md` where the two splits differ.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside the files named here and your own folder. Do not search the web or download anything.

**Your series (1):**
- tt0318913 — Teenage Mutant Ninja Turtles — dossier `runs/shared/run_l/dossiers/tt0318913.md`; enrichment `runs/shared/run_l/dossiers/tt0318913.enrichment.md`; split analyst 1 `runs/shared/run_l/split/split-b03-c1/tt0318913.storylines.json`; split analyst 2 `runs/shared/run_l/split/split-b03-c2/tt0318913.storylines.json`
    - fields: genetic (central), medical (relevant), medical_research (relevant), nature_study (relevant)
    - fields of its storylines: Origin by the Utrom mutagen (tt0719109, tt0719110, tt0719132): genetic (relevant), nature_study (mention); Underground (tt0719094, tt0719095, tt0719096, tt0719102): genetic (central), medical (relevant), medical_research (relevant); Tales of Leo (tt0888981): genetic (relevant), medical (relevant); The Monster Hunter (tt0888982): nature_study (central); Shredder clones (tt0719099, tt0719100): genetic (relevant), medical (mention); Leonardo poisoned (tt0719074, tt0719075): medical (relevant); Bishop's super soldiers (tt0719135, tt0719136, tt0719087, tt0719076, tt0719079): genetic (central), medical (mention), medical_research (central); Sons of the Silent Age (tt0719112): medical (relevant); Outbreak (tt0898044, tt0765997, tt0782628, tt0895626, tt0895627): genetic (central), medical (central), medical_research (relevant); Clone bodies (tt0765997, tt0883288, tt0782628): genetic (central), medical (relevant), medical_research (relevant); Gene seeds of Sh'Okanabo (tt0893252, tt0913895, tt1270235): genetic (central), medical (relevant), medical_research (mention); Dark Turtles (tt0893252, tt0982609, tt1270233, tt1019789): genetic (central), medical (relevant); Head of State (tt1117469): genetic (central), medical (mention), medical_research (relevant); Turtles Forever (tt38607298): genetic (relevant)

**How to settle:**
- Where the splits agree (the same storyline with the same episodes), keep it, with the first splitter's label.
- Where they differ (the basis, a storyline split or merged, an episode in or out, an arc's end), read the episodes concerned and decide by the rules: an arc runs as long as its central conflict does; a stand-alone episode is a storyline only when an act of a field, or a claim about it, drives its plot; similar stand-alone episodes are never grouped. Never split the difference.

**Write**, in `runs/shared/run_l/split/split-adj-tt0318913/` only, one `<imdb_id>.storylines.json` per series, in the splitters' format, with `"agent": "split-adj-tt0318913"` and your own remaining doubts; and `adjudications.md`: one line per difference you settled (what each splitter did, what you chose, and why in a few words). Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_l --stage split --agent split-adj-tt0318913` and fix every error it reports (do not open its source: the rules and this format are yours).

Helper files only in `runs/shared/run_l/split/split-adj-tt0318913/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: the settled basis and storylines, how many differences, and which splitter each went to.
