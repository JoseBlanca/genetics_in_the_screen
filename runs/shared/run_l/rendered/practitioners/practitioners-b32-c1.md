You are practitioner coder practitioners-b32-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt3155320 — Extant — dossier `runs/shared/run_l/dossiers/tt3155320.md`; enrichment `runs/shared/run_l/dossiers/tt3155320.enrichment.md`
    MO (Molly Woods; scientist; fields: genetic)
    SB (Sam Barton; clinician; fields: medical)
    SP (Alan Sparks; authority; fields: reproductive, medical_research)
    YA (Hideki Yasumoto; authority; fields: medical_research)
    AN (Anton; scientist; fields: medical_research)
    BE (Dr Gavin Beck; clinician; fields: medical)
    ME (Dr Meehan; scientist; fields: reproductive, medical_research)
    CA (Dr Calder; scientist; fields: reproductive, medical_research)
    DV (Dr Davis; scientist; fields: reproductive, medical_research)
    SH (General Tobias Shepherd; authority; fields: genetic, medical, medical_research)
    NM (Nate Malone; scientist, clinician; fields: genetic, medical, medical_research)
    TA (TAALR; authority; fields: genetic)
    LU (Lucy; operative; fields: genetic)
    - fields: genetic (central), reproductive (relevant), medical (relevant), medical_research (relevant), psychiatric (relevant), psychological (mention), mind_not_stated (mention), nature_study (mention)
    - settled storylines: the whole series is one storyline (units: [])

**Write**, in `runs/shared/run_l/practitioners/practitioners-b32-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b32-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
