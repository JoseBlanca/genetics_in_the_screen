You are practitioner coder practitioners-b11-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0909544 — The Very Beginning — dossier `runs/shared/run_i/dossiers/tt0909544.md`; enrichment `runs/shared/run_i/dossiers/tt0909544.enrichment.md`
    DK (Director Kakuzawa; authority; fields: genetic, medical_research)
    PK (Professor Kakuzawa; scientist; fields: genetic, medical_research)
    AR (Arakawa; scientist; fields: genetic, medical_research)
    KU (Kurama; authority; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (mention), medical_research (relevant)
- tt0910935 — A Parting Shot — dossier `runs/shared/run_i/dossiers/tt0910935.md`; enrichment `runs/shared/run_i/dossiers/tt0910935.enrichment.md`
    FR (Frédérique (Fred); clinician; fields: medical)
    CL (Claude; clinician; fields: medical)
    - fields: medical (central)
- tt0951357 — Devil Species — dossier `runs/shared/run_i/dossiers/tt0951357.md`; enrichment `runs/shared/run_i/dossiers/tt0951357.enrichment.md`
    DI (Dr. Diana; scientist; fields: genetic, medical_research)
    RU (Dr. Rung; scientist; fields: genetic, medical_research)
    HE (Hem; scientist; fields: genetic, medical_research)
    AL (Dr. Alberto; scientist; fields: genetic, medical_research)
    CA (the camper who gives the medicine; lay; fields: genetic)
    - fields: genetic (central), medical (mention), medical_research (central)
- tt10231326 — Lie Detector — dossier `runs/shared/run_i/dossiers/tt10231326.md`; enrichment `runs/shared/run_i/dossiers/tt10231326.enrichment.md`
    LI ("Liv Amara", the impostor who runs Sycorax; scientist, clinician, authority; fields: genetic, medical, medical_research)
    CH (Chris; lay; fields: genetic)
    BX (Baymax; clinician, operative; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (relevant), medical_research (relevant)
- tt10247678 — Sensation — dossier `runs/shared/run_i/dossiers/tt10247678.md`; enrichment `runs/shared/run_i/dossiers/tt10247678.enrichment.md`
    MR (Dr. Daniel Marinus; scientist, authority; fields: genetic, medical_research, psychological)
    NA (Nadia; scientist, authority; fields: medical_research, psychological)
    MY (May; operative; fields: medical_research, psychological)
    QU (the unnamed questioner; investigator; fields: psychological)
    - fields: genetic (relevant), medical_research (relevant), psychiatric (mention), psychological (central)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b11-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b11-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
