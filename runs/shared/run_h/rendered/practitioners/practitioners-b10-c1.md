You are practitioner coder practitioners-b10-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0928177 — One Out of Two — dossier `runs/shared/run_h/dossiers/tt0928177.md`; enrichment `runs/shared/run_h/dossiers/tt0928177.enrichment.md`
    HN (the head of neurosurgery; clinician, authority; fields: medical)
    - fields: medical (central)
- tt10187680 — Forensic — dossier `runs/shared/run_h/dossiers/tt10187680.md`; enrichment `runs/shared/run_h/dossiers/tt10187680.enrichment.md`
    SA (Samuel John Kattookkaaran; scientist, investigator; fields: genetic)
    AL (Dr. Alphonse Kurien; clinician; fields: psychiatric)
    SH (Shikha; scientist, investigator; fields: genetic)
    AW (Abdul Wahab; investigator; fields: genetic)
    - fields: genetic (relevant; identification: yes), medical (relevant), psychiatric (relevant), psychological (mention)
- tt1045772 — I Love You Phillip Morris — dossier `runs/shared/run_h/dossiers/tt1045772.md`; enrichment `runs/shared/run_h/dossiers/tt1045772.enrichment.md`
    
    - fields: medical (relevant), medical_research (mention)
- tt1048159 — Happiness — dossier `runs/shared/run_h/dossiers/tt1048159.md`; enrichment `runs/shared/run_h/dossiers/tt1048159.enrichment.md`
    
    - fields: medical (central)
- tt1073118 — Haïti chérie — dossier `runs/shared/run_h/dossiers/tt1073118.md`; enrichment `runs/shared/run_h/dossiers/tt1073118.enrichment.md`
    ER (Ernesto, the batey's doctor; clinician; fields: medical)
    MA (Mario, the doctor's assistant; clinician; fields: medical)
    - fields: medical (relevant)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b10-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b10-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
