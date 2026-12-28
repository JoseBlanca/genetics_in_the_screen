You are storyline adjudicator split-adj-tt13159924 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two splitters divided the series below into storylines, independently, and their splits differ. You decide the split every later coder will use, following the rules exactly.

**Read, and read only:**
1. `runs/shared/sheets/facts.md`, section 2 only ("Fields, central_conflict and units"): the rows "whole work", "anthology", "units", "storylines", "setting only" and "thin series" are the rules;
2. the two splits listed with the series (`split analyst 1`, `split analyst 2`): their storylines, what they left out, and their doubts;
3. the series' enrichment file (its table of stories and the paragraphs on each story), its dossier, and the episode dossiers in `runs/shared/run_l/dossiers/episodes/<episode id>.md` where the two splits differ.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside the files named here and your own folder. Do not search the web or download anything.

**Your series (1):**
- tt13159924 — Gen V — dossier `runs/shared/run_l/dossiers/tt13159924.md`; enrichment `runs/shared/run_l/dossiers/tt13159924.enrichment.md`; split analyst 1 `runs/shared/run_l/split/split-b09-c1/tt13159924.storylines.json`; split analyst 2 `runs/shared/run_l/split/split-b09-c2/tt13159924.storylines.json`
    - fields: genetic (central), reproductive (relevant), medical (relevant), medical_research (central), psychiatric (mention), psychological (relevant)
    - fields of its storylines: The Woods (tt13186092, tt28485900, tt28485898, tt28485903, tt28485904, tt28485906, tt28485908, tt28485909): medical_research (central); The virus (tt28485904, tt28485906, tt28485908, tt28485909): genetic (central), medical_research (central); Shetty, Marie and Cate (tt28485900, tt28485904, tt28485906, tt28485908, tt28485909): psychological (central); Sam (tt28485900, tt28485898, tt28485903, tt28485909, tt37138961, tt37156972): genetic (mention), medical_research (relevant), psychiatric (mention); Polarity and Andre (tt28485908, tt28485909, tt29571844, tt37157011, tt37157061): medical (relevant); Project Odessa (tt29550655, tt29571844, tt37138961, tt37156972, tt37157011, tt37157061, tt37157097): genetic (central), reproductive (relevant), medical_research (central)

**How to settle:**
- Where the splits agree (the same storyline with the same episodes), keep it, with the first splitter's label.
- Where they differ (the basis, a storyline split or merged, an episode in or out, an arc's end), read the episodes concerned and decide by the rules: an arc runs as long as its central conflict does; a stand-alone episode is a storyline only when an act of a field, or a claim about it, drives its plot; similar stand-alone episodes are never grouped. Never split the difference.

**Write**, in `runs/shared/run_l/split/split-adj-tt13159924/` only, one `<imdb_id>.storylines.json` per series, in the splitters' format, with `"agent": "split-adj-tt13159924"` and your own remaining doubts; and `adjudications.md`: one line per difference you settled (what each splitter did, what you chose, and why in a few words). Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_l --stage split --agent split-adj-tt13159924` and fix every error it reports (do not open its source: the rules and this format are yours).

Helper files only in `runs/shared/run_l/split/split-adj-tt13159924/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: the settled basis and storylines, how many differences, and which splitter each went to.
