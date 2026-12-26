You are practitioner coder practitioners-b05-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0119657 — Men with Guns — dossier `runs/shared/run_h/dossiers/tt0119657.md`; enrichment `runs/shared/run_h/dossiers/tt0119657.enrichment.md`
    FU (Dr. Humberto Fuentes; clinician; fields: medical)
    DO (Domingo; clinician, operative; fields: medical)
    BR (Bravo; clinician; fields: medical)
    CI (Dr. Cienfuegos; clinician; fields: medical)
    AR (Dr. Arenas; clinician; fields: medical)
    DE (Dr. De Soto; clinician; fields: medical)
    HI (Dr. Hidalgo; clinician; fields: medical)
    - fields: medical (central)
- tt0137362 — Anuradha — dossier `runs/shared/run_h/dossiers/tt0137362.md`; enrichment `runs/shared/run_h/dossiers/tt0137362.enrichment.md`
    NI (Dr. Nirmal Chaudhary; clinician, scientist; fields: medical)
    CT (Colonel Trivedi; clinician; fields: medical)
    - fields: medical (central), medical_research (mention)
- tt0151785 — The Night Is My Kingdom — dossier `runs/shared/run_h/dossiers/tt0151785.md`; enrichment `runs/shared/run_h/dossiers/tt0151785.enrichment.md`
    VA (Dr. Vaugeois; clinician; fields: medical)
    ED (the eye doctor who examines Sister Gabrielle; clinician; fields: medical)
    - fields: medical (relevant)
- tt0167360 — Race to Space — dossier `runs/shared/run_h/dossiers/tt0167360.md`; enrichment `runs/shared/run_h/dossiers/tt0167360.enrichment.md`
    BI (Billy von Huber; lay; fields: medical_research)
    HU (Dr. Wilhelm von Huber; scientist, engineer; fields: medical_research)
    MG (Dr. Donni McGuinness; scientist, clinician; fields: medical_research)
    - fields: medical_research (central), veterinary (mention)
- tt0167832 — Cold Harvest — dossier `runs/shared/run_h/dossiers/tt0167832.md`; enrichment `runs/shared/run_h/dossiers/tt0167832.enrichment.md`
    VI (Victor; scientist; fields: genetic, medical_research)
    RV (the research virologist; scientist; fields: genetic, medical_research)
    - fields: genetic (relevant), medical_research (relevant)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b05-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b05-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
