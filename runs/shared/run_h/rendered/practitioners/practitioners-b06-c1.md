You are practitioner coder practitioners-b06-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0215225 — Surya Sikha — dossier `runs/shared/run_h/dossiers/tt0215225.md`; enrichment `runs/shared/run_h/dossiers/tt0215225.enrichment.md`
    DI (Dr. Dipto Roy; clinician; fields: medical)
    AC (Achena Bose; clinician; fields: medical)
    PA (Pankaj; clinician; fields: medical)
    CK (Dr. Chakraborty; clinician, authority; fields: medical)
    CD (Dr. Chaudhuri; clinician; fields: medical)
    BO (Dr. Bose; clinician; fields: none)
    GU (Pramila Guha; clinician; fields: medical)
    - fields: medical (central)
- tt0217498 — Forget Me Never — dossier `runs/shared/run_h/dossiers/tt0217498.md`; enrichment `runs/shared/run_h/dossiers/tt0217498.enrichment.md`
    FD (the first doctor; clinician; fields: medical)
    DN (the neurologist (Dr. Newman); clinician; fields: medical)
    - fields: medical (central)
- tt0242424 — Désiré — dossier `runs/shared/run_h/dossiers/tt0242424.md`; enrichment `runs/shared/run_h/dossiers/tt0242424.enrichment.md`
    DO (the doctor; clinician; fields: medical)
    - fields: medical (central)
- tt0277705 — Final — dossier `runs/shared/run_h/dossiers/tt0277705.md`; enrichment `runs/shared/run_h/dossiers/tt0277705.enrichment.md`
    AJ (Dr. Ann Johnson; clinician; fields: medical_research, psychiatric)
    HD (the supervisor (head doctor); clinician, authority; fields: medical_research, psychiatric)
    MG (Dr. Edward Manning; clinician; fields: medical_research, psychiatric)
    - fields: medical (relevant), medical_research (central), psychiatric (central)
- tt0279493 — Undercover Brother — dossier `runs/shared/run_h/dossiers/tt0279493.md`; enrichment `runs/shared/run_h/dossiers/tt0279493.enrichment.md`
    TM (The Man; authority; fields: medical_research)
    FE (Mr. Feather; operative; fields: medical_research)
    SM (Smart Brother; engineer, scientist; fields: medical_research)
    - fields: medical (relevant), medical_research (central), psychological (mention)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b06-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b06-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
