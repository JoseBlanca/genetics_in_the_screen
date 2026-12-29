You are practitioner coder practitioners-b19-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt7575480 — Penguin Rescue — dossier `runs/shared/run_p/dossiers/tt7575480.md`; enrichment `runs/shared/run_p/dossiers/tt7575480.enrichment.md`
    NI (Nick; operative; fields: nature_study, nature_practice)
    SA (Sammy; operative; fields: nature_study, nature_practice)
    CK (Cup-K; operative; fields: nature_study)
    SK (Skya; operative; fields: nature_study, nature_practice)
    MA (Captain Maya; authority; fields: nature_practice)
    GR (Commander Gruff; authority; fields: nature_study, nature_practice)
    - fields: nature_study (relevant), nature_practice (central)
- tt8329296 — Fatuma — dossier `runs/shared/run_p/dossiers/tt8329296.md`; enrichment `runs/shared/run_p/dossiers/tt8329296.enrichment.md`
    FA (Fatuma; lay; fields: nature_practice)
    NE (Neema; lay; fields: nature_practice)
    - fields: medical (mention), nature_practice (relevant)
- tt9035000 — Notzilla — dossier `runs/shared/run_p/dossiers/tt9035000.md`; enrichment `runs/shared/run_p/dossiers/tt9035000.enrichment.md`
    HI (Hiro Honda; scientist; fields: nature_study, nature_practice)
    SH (Shirley Yujest; scientist; fields: nature_study, nature_practice)
    BU (Butay; scientist; fields: none)
    GS (General Specific; authority; fields: nature_practice)
    - fields: nature_study (relevant), nature_practice (central)
- tt9077038 — Monster — dossier `runs/shared/run_p/dossiers/tt9077038.md`; enrichment `runs/shared/run_p/dossiers/tt9077038.enrichment.md`
    AN (Anjanam; engineer; fields: nature_practice)
    MK (Mekala; lay; fields: nature_practice)
    SA (Sarath; operative; fields: nature_practice)
    DR (the doctor; clinician; fields: none)
    - fields: medical (mention), nature_study (mention), nature_practice (central)
- tt9144838 — The Prince's Voyage — dossier `runs/shared/run_p/dossiers/tt9144838.md`; enrichment `runs/shared/run_p/dossiers/tt9144838.enrichment.md`
    TO (Tom; lay; fields: nature_study)
    AB (Professor Abervrach; scientist; fields: nature_study)
    EL (Elisabeth; scientist; fields: nature_study)
    NE (Nelly; not_stated; fields: nature_study)
    - fields: medical (mention), nature_study (relevant), nature_practice (mention)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b19-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b19-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
