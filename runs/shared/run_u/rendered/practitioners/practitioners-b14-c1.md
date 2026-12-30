You are practitioner coder practitioners-b14-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt2353433 — Journey to the Center of Twayne — dossier `runs/shared/run_u/dossiers/tt2353433.md`; enrichment `runs/shared/run_u/dossiers/tt2353433.enrichment.md`
    ML (Mark Lilly; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychological (central)
- tt2419354 — Camp Dread — dossier `runs/shared/run_u/dossiers/tt2419354.md`; enrichment `runs/shared/run_u/dossiers/tt2419354.enrichment.md`
    JU (Julian Barrett; lay; fields: psychological)
    RS (Rachel Steel; clinician; fields: psychological)
    - fields: medical (mention), psychiatric (mention), psychological (relevant)
- tt2459792 — Eye for an Eye — dossier `runs/shared/run_u/dossiers/tt2459792.md`; enrichment `runs/shared/run_u/dossiers/tt2459792.enrichment.md`
    TM (Trent Marsh; clinician; fields: psychological)
    MH (Megan Hunt; investigator, clinician; fields: genetic)
    TS (Tommy Sullivan; investigator; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant; identification: yes), psychological (central)
- tt2475226 — Crackdown Mission — dossier `runs/shared/run_u/dossiers/tt2475226.md`; enrichment `runs/shared/run_u/dossiers/tt2475226.enrichment.md`
    OL (Dr. Oliver; clinician, authority; fields: psychological)
    BR (Dr. Breslow; clinician; fields: psychological)
    - fields: psychological (central)
- tt2582502 — Fathers & Daughters — dossier `runs/shared/run_u/dossiers/tt2582502.md`; enrichment `runs/shared/run_u/dossiers/tt2582502.enrichment.md`
    KA (Katie Davis; lay; fields: psychological)
    DO (Jake's doctor; clinician; fields: psychiatric)
    TH (Katie's therapist; clinician; fields: psychological)
    SU (Katie's superior; authority; fields: psychological)
    - fields: medical (mention), psychiatric (relevant), psychological (relevant)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b14-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b14-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
