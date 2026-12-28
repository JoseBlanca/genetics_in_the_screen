You are practitioner coder practitioners-b12-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt3011164 — Viyabari — dossier `runs/shared/run_l/dossiers/tt3011164.md`; enrichment `runs/shared/run_l/dossiers/tt3011164.enrichment.md`
    SR (Stephen Raj; scientist; fields: genetic)
    SU (Suryaprakash; lay; fields: genetic)
    - fields: genetic (central), medical (mention)
- tt3077818 — Fonzy — dossier `runs/shared/run_l/dossiers/tt3077818.md`; enrichment `runs/shared/run_l/dossiers/tt3077818.enrichment.md`
    DC (Diego Costa (Fonzy); lay; fields: reproductive)
    - fields: genetic (mention), reproductive (central), medical (mention), mind_not_stated (mention)
- tt3104304 — Ice Soldiers — dossier `runs/shared/run_l/dossiers/tt3104304.md`; enrichment `runs/shared/run_l/dossiers/tt3104304.enrichment.md`
    ST (Ditmos Stempky; scientist; fields: genetic)
    JU (Juliet Malraux; scientist, clinician; fields: medical_research)
    AM (Andrew Malraux; scientist; fields: genetic, medical_research)
    LO (Vladimir Lobokoff; scientist; fields: genetic, medical_research)
    JF (Jane Frazer; authority; fields: genetic, medical_research)
    - fields: genetic (central), medical (mention), medical_research (relevant)
- tt33249097 — Affection — dossier `runs/shared/run_l/dossiers/tt33249097.md`; enrichment `runs/shared/run_l/dossiers/tt33249097.enrichment.md`
    OB (the original Bruce Carter; scientist; fields: genetic)
    BR (Bruce Carter; scientist; fields: genetic)
    - fields: genetic (central)
- tt40210362 — The Last Temptation of Becky — dossier `runs/shared/run_l/dossiers/tt40210362.md`; enrichment `runs/shared/run_l/dossiers/tt40210362.enrichment.md`
    WR (General Wilhelm Reuss; authority; fields: genetic)
    MZ (Friedrich Metzger; scientist; fields: genetic)
    - fields: genetic (relevant), mind_not_stated (mention)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b12-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b12-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
