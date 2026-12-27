You are practitioner coder practitioners-b19-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt5352888 — Doctor X: Gekai Daimon Michiko Special — dossier `runs/shared/run_i/dossiers/tt5352888.md`; enrichment `runs/shared/run_i/dossiers/tt5352888.enrichment.md`
    DM (Daimon Michiko; clinician; fields: medical)
    KU (Kurosu Kantaro; clinician, authority; fields: medical, medical_research)
    JO (Jonouchi Hiromi; clinician; fields: medical)
    KI (Kikawada Takayuki; clinician; fields: medical, medical_research)
    AO (Aoyagi Tadashi; authority; fields: medical, medical_research)
    KJ (Kaji Hideki; clinician; fields: medical)
    HA (Hara Mamoru; clinician; fields: medical)
    - fields: medical (central), medical_research (relevant)
- tt5389980 — The Glass Boy — dossier `runs/shared/run_i/dossiers/tt5389980.md`; enrichment `runs/shared/run_i/dossiers/tt5389980.enrichment.md`
    KO (Kotoko; clinician; fields: medical)
    IR (Naoki Irie; clinician; fields: medical)
    DO (the operating doctor; clinician; fields: medical)
    HN (the head nurse; clinician, authority; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt5545674 — The Constitution — dossier `runs/shared/run_i/dossiers/tt5545674.md`; enrichment `runs/shared/run_i/dossiers/tt5545674.enrichment.md`
    MA (Maja Samardžić; clinician; fields: medical)
    - fields: medical (relevant)
- tt6164212 — Suitcases of Memories — dossier `runs/shared/run_i/dossiers/tt6164212.md`; enrichment `runs/shared/run_i/dossiers/tt6164212.enrichment.md`
    BR (Brooke Monroe; scientist, authority; fields: genetic, medical_research)
    ED (Edward Monroe; scientist; fields: genetic, medical_research)
    DA (David Anders; not_stated; fields: medical_research)
    JS (John Stevenson; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (mention), medical_research (relevant)
- tt6676480 — Episode #1.15 — dossier `runs/shared/run_i/dossiers/tt6676480.md`; enrichment `runs/shared/run_i/dossiers/tt6676480.enrichment.md`
    NB (the neighbour with the ointment; clinician; fields: medical)
    DO (the doctor at Seongdong Hospital; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b19-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b19-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
