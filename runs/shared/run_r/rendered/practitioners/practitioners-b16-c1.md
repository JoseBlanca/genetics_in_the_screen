You are practitioner coder practitioners-b16-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt3461252 — The Blue Elephant — dossier `runs/shared/run_r/dossiers/tt3461252.md`; enrichment `runs/shared/run_r/dossiers/tt3461252.enrichment.md`
    YE (Yehia Rashed; clinician; fields: psychiatric)
    SH (Sherif Al Kurdi; clinician; fields: none)
    SM (Sameh Zidan; clinician; fields: psychiatric)
    SF (Dr. Safaa; clinician, authority; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)
- tt3832126 — Crazy Famous — dossier `runs/shared/run_r/dossiers/tt3832126.md`; enrichment `runs/shared/run_r/dossiers/tt3832126.enrichment.md`
    DO (the intake doctor; clinician; fields: psychiatric)
    IN (the interrogator who drugs and shocks Smith; clinician; fields: psychiatric)
    MU (Agent Mustang, the man in charge; operative, authority; fields: psychiatric)
    - fields: medical (mention), medical_research (mention), psychiatric (relevant)
- tt3970874 — Luciferous — dossier `runs/shared/run_r/dossiers/tt3970874.md`; enrichment `runs/shared/run_r/dossiers/tt3970874.enrichment.md`
    NU (the visiting nurse; clinician; fields: medical)
    DS (the doctor of the six bottles; clinician; fields: medical)
    AN (Dr. Anderson; clinician; fields: medical)
    - fields: medical (relevant), psychiatric (mention)
- tt4459156 — 55 Steps — dossier `runs/shared/run_r/dossiers/tt4459156.md`; enrichment `runs/shared/run_r/dossiers/tt4459156.enrichment.md`
    UD (the doctor who tries the Riese decision; clinician; fields: psychiatric)
    WE (Dr. Wells; clinician; fields: none)
    DN (Dr. Donnelly; clinician; fields: none)
    - fields: medical (mention), medical_research (mention), psychiatric (central)
- tt4560970 — Showdown — dossier `runs/shared/run_r/dossiers/tt4560970.md`; enrichment `runs/shared/run_r/dossiers/tt4560970.enrichment.md`
    PO (Dr. Daniel Powell; clinician; fields: psychiatric)
    CA (Dr. Carolyn Tyler; clinician, investigator; fields: none)
    ZE (Dr. Zedan Badawi; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b16-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b16-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
