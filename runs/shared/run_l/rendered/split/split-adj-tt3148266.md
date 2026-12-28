You are storyline adjudicator split-adj-tt3148266 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two splitters divided the series below into storylines, independently, and their splits differ. You decide the split every later coder will use, following the rules exactly.

**Read, and read only:**
1. `runs/shared/sheets/facts.md`, section 2 only ("Fields, central_conflict and units"): the rows "whole work", "anthology", "units", "storylines", "setting only" and "thin series" are the rules;
2. the two splits listed with the series (`split analyst 1`, `split analyst 2`): their storylines, what they left out, and their doubts;
3. the series' enrichment file (its table of stories and the paragraphs on each story), its dossier, and the episode dossiers in `runs/shared/run_l/dossiers/episodes/<episode id>.md` where the two splits differ.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside the files named here and your own folder. Do not search the web or download anything.

**Your series (1):**
- tt3148266 — 12 Monkeys — dossier `runs/shared/run_l/dossiers/tt3148266.md`; enrichment `runs/shared/run_l/dossiers/tt3148266.enrichment.md`; split analyst 1 `runs/shared/run_l/split/split-b14-c1/tt3148266.storylines.json`; split analyst 2 `runs/shared/run_l/split/split-b14-c2/tt3148266.storylines.json`
    - fields: genetic (central), reproductive (mention), medical (relevant), medical_research (relevant), psychiatric (relevant), psychological (relevant)
    - fields of its storylines: The virus (tt4135892, tt4135886, tt4135904, tt4135960, tt4136010, tt4146402, tt4188922, tt4189068, tt4520928, tt4700858, tt5248858, tt7067018, tt8400858): genetic (central); Olivia and the Messengers (tt4189068, tt5248862, tt6165682, tt7178250, tt8400858): genetic (central), reproductive (mention); The search for a cure (tt4131526, tt4129690, tt5248858): genetic (mention), medical_research (central); Jones's serum and test subjects (tt4135892, tt4135960, tt4146402, tt5210560, tt7013660): genetic (mention), medical_research (relevant); Cole's cure (tt4189062): genetic (relevant), medical (central); Fever in Haiti (tt4135904): genetic (mention), medical (central); Patients of the mission (tt4520928, tt4866402, tt5248854, tt5248880, tt6659954, tt7178256): medical (relevant); Athan and Eliza (tt6165756): medical (relevant); Jennifer and the asylums (tt4135886, tt4188922, tt4866400, tt4866402, tt4866406, tt5248858): psychiatric (central); What made the Witness (tt5964102, tt6165730, tt6165742, tt6165750): genetic (relevant), psychological (relevant)

**How to settle:**
- Where the splits agree (the same storyline with the same episodes), keep it, with the first splitter's label.
- Where they differ (the basis, a storyline split or merged, an episode in or out, an arc's end), read the episodes concerned and decide by the rules: an arc runs as long as its central conflict does; a stand-alone episode is a storyline only when an act of a field, or a claim about it, drives its plot; similar stand-alone episodes are never grouped. Never split the difference.

**Write**, in `runs/shared/run_l/split/split-adj-tt3148266/` only, one `<imdb_id>.storylines.json` per series, in the splitters' format, with `"agent": "split-adj-tt3148266"` and your own remaining doubts; and `adjudications.md`: one line per difference you settled (what each splitter did, what you chose, and why in a few words). Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_l --stage split --agent split-adj-tt3148266` and fix every error it reports (do not open its source: the rules and this format are yours).

Helper files only in `runs/shared/run_l/split/split-adj-tt3148266/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 100 words: the settled basis and storylines, how many differences, and which splitter each went to.
