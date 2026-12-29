You are practitioner coder practitioners-b05-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0097053 — Cheetah — dossier `runs/shared/run_p/dossiers/tt0097053.md`; enrichment `runs/shared/run_p/dossiers/tt0097053.enrichment.md`
    TE (Ted Johnson; lay; fields: nature_practice)
    SU (Susan Johnson; lay; fields: nature_practice)
    EA (Earl Johnson; scientist; fields: nature_practice)
    LA (Larry; authority; fields: nature_practice)
    - fields: nature_practice (central)
- tt0097371 — Food of the Gods II — dossier `runs/shared/run_p/dossiers/tt0097371.md`; enrichment `runs/shared/run_p/dossiers/tt0097371.enrichment.md`
    NE (Dr. Neil Hamilton; scientist; fields: medical_research, nature_practice)
    TR (Dr. Kate Travis; scientist, clinician; fields: medical, medical_research)
    DE (Professor Edmund Delhurst; scientist, authority; fields: medical_research)
    JO (Joshua; scientist; fields: medical_research, nature_practice)
    BR (Brett; scientist; fields: medical_research)
    WH (Dean White; authority; fields: nature_practice)
    - fields: genetic (mention), medical (relevant), medical_research (central), nature_study (mention), nature_practice (relevant)
- tt0100067 — Love or Money — dossier `runs/shared/run_p/dossiers/tt0100067.md`; enrichment `runs/shared/run_p/dossiers/tt0100067.enrichment.md`
    JE (Jennifer Reed; scientist; fields: nature_study, nature_practice)
    - fields: medical (mention), nature_study (relevant), nature_practice (relevant)
- tt0101628 — Critters 4 — dossier `runs/shared/run_p/dossiers/tt0101628.md`; enrichment `runs/shared/run_p/dossiers/tt0101628.enrichment.md`
    UG (Ug; authority; fields: nature_practice)
    MC (Dr. McCormick; scientist; fields: genetic)
    TT (Counselor Tetra; authority; fields: genetic)
    - fields: genetic (relevant), nature_practice (relevant)
- tt0105298 — Running Wild — dossier `runs/shared/run_p/dossiers/tt0105298.md`; enrichment `runs/shared/run_p/dossiers/tt0105298.enrichment.md`
    JV (John Varty (J.V.); lay; fields: nature_study, nature_practice)
    EL (Elmon; lay; fields: nature_study, nature_practice)
    CS (Christine Shaye; lay; fields: nature_study)
    DW (Dan Walker; authority; fields: nature_study)
    VH (Van Heerden; authority; fields: nature_practice)
    - fields: nature_study (central), nature_practice (central)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b05-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b05-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
