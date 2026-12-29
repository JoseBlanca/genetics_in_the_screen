You are practitioner coder practitioners-b12-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0901504 — Psych:9 — dossier `runs/shared/run_r/dossiers/tt0901504.md`; enrichment `runs/shared/run_r/dossiers/tt0901504.enrichment.md`
    CL (Dr. Irvin Clement; clinician; fields: psychiatric)
    BE (Beth; clinician; fields: none)
    - fields: medical (mention), psychiatric (central)
- tt10804102 — Part I — dossier `runs/shared/run_r/dossiers/tt10804102.md`; enrichment `runs/shared/run_r/dossiers/tt10804102.enrichment.md`
    DA (David Eberlin; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (relevant), psychological (mention)
- tt11405300 — Episode #1.1 — dossier `runs/shared/run_r/dossiers/tt11405300.md`; enrichment `runs/shared/run_r/dossiers/tt11405300.enrichment.md`
    LU (Lui Man-fung; clinician; fields: medical)
    D1 (the doctor who reports the tumour; clinician; fields: medical)
    GF (Yip Man; clinician; fields: none)
    KN (Dr. Korn; clinician, scientist; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central), psychiatric (relevant)
- tt1140918 — Corporal Punishment — dossier `runs/shared/run_r/dossiers/tt1140918.md`; enrichment `runs/shared/run_r/dossiers/tt1140918.enrichment.md`
    DL (Dr. Adrian De La Casa; clinician; fields: medical, psychiatric)
    DU (Dr. Donald Mallard (Ducky); clinician, investigator; fields: medical)
    AB (Abby Sciuto; scientist, investigator; fields: medical)
    SU (Karen Sutherland; scientist, engineer; fields: medical, medical_research)
    JE (Chris Jenkins; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), medical_research (central), psychiatric (relevant)
- tt1156173 — Vincere — dossier `runs/shared/run_r/dossiers/tt1156173.md`; enrichment `runs/shared/run_r/dossiers/tt1156173.enrichment.md`
    CA (Doctor Cappelletti; clinician; fields: psychiatric)
    EX (the examiner of January 1927; investigator; fields: psychiatric)
    NU (the young nun; clinician; fields: none)
    - fields: medical (mention), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b12-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b12-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
