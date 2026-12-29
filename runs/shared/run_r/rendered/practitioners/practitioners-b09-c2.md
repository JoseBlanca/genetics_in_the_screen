You are practitioner coder practitioners-b09-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0315312 — Borderline — dossier `runs/shared/run_r/dossiers/tt0315312.md`; enrichment `runs/shared/run_r/dossiers/tt0315312.enrichment.md`
    LI (Dr Lila Coletti; clinician; fields: psychiatric)
    BU (Alma / Dr Burke; clinician; fields: mind_not_stated)
    KE (Dr Karen Kendler; clinician; fields: psychiatric)
    - fields: psychiatric (central), mind_not_stated (relevant)
- tt0335163 — Hunger Point — dossier `runs/shared/run_r/dossiers/tt0335163.md`; enrichment `runs/shared/run_r/dossiers/tt0335163.enrichment.md`
    ML (Marilyn, Shelly's therapist; clinician; fields: psychiatric, psychological)
    - fields: medical (mention), psychiatric (relevant), psychological (relevant)
- tt0402249 — The Dark Hours — dossier `runs/shared/run_r/dossiers/tt0402249.md`; enrichment `runs/shared/run_r/dossiers/tt0402249.enrichment.md`
    SA (Dr Samantha (Sam) Goodman; clinician, scientist; fields: medical_research, psychiatric)
    CL (the colleague who reads the scans; clinician; fields: medical)
    - fields: medical (relevant), medical_research (central), psychiatric (relevant)
- tt0407236 — Lunacy — dossier `runs/shared/run_r/dossiers/tt0407236.md`; enrichment `runs/shared/run_r/dossiers/tt0407236.enrichment.md`
    MQ (the Marquis; lay; fields: mind_not_stated)
    MU (Dr Murlloppe; clinician, authority; fields: psychiatric)
    CO (Dr Coulmiere; clinician, authority; fields: psychiatric)
    CH (Charlotte; clinician; fields: psychiatric)
    DR (the doctor in the Marquis's story; clinician; fields: none)
    - fields: medical (mention), psychiatric (central), mind_not_stated (relevant)
- tt0430912 — Basic Instinct 2 — dossier `runs/shared/run_r/dossiers/tt0430912.md`; enrichment `runs/shared/run_r/dossiers/tt0430912.enrichment.md`
    GL (Dr Michael Glass; clinician, scientist; fields: psychiatric)
    GA (Dr Milena Gardosh; clinician; fields: psychiatric)
    GE (Dr Jakob Gerst; scientist, authority; fields: none)
    - fields: medical (mention), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b09-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b09-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
