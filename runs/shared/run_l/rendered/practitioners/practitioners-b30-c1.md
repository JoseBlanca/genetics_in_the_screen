You are practitioner coder practitioners-b30-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt1779872 — Aidan 5 — dossier `runs/shared/run_l/dossiers/tt1779872.md`; enrichment `runs/shared/run_l/dossiers/tt1779872.enrichment.md`
    HU (Edward Hughes; authority; fields: genetic; units: The fifth clone)
    MB (Charles Mabon; authority; fields: genetic; units: The fifth clone)
    KE (Senator Kendrick; authority; fields: genetic; units: The fifth clone)
    EX (the former Infinity employee, now an illegal cloner; scientist; fields: genetic; units: The fifth clone)
    - fields: The fifth clone: genetic (central), mind_not_stated (mention); Riley, an illegal clone: genetic (central), medical (mention)
    - settled storylines (units): The fifth clone (arc: tt1783806, tt1795712, tt2044113, tt2044111, tt2044110, tt2060644, tt1790006, tt1790007, tt2044928, tt2337274); Riley, an illegal clone (arc: tt2044114, tt2060644, tt1790007)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b30-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b30-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
