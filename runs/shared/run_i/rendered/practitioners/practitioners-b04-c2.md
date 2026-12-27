You are practitioner coder practitioners-b04-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0083849 — Dr. Jekyll's Dungeon of Death — dossier `runs/shared/run_i/dossiers/tt0083849.md`; enrichment `runs/shared/run_i/dossiers/tt0083849.enrichment.md`
    JE (Dr. Henry Jekyll; scientist; fields: medical_research, psychological)
    AT (Professor Atkinson; scientist; fields: psychological)
    JU (Julia Atkinson; scientist; fields: none)
    BO (Boris; lay; fields: medical_research, psychological)
    - fields: genetic (mention), medical_research (central), psychiatric (mention), psychological (central)
- tt0092677 — Blue Monkey — dossier `runs/shared/run_i/dossiers/tt0092677.md`; enrichment `runs/shared/run_i/dossiers/tt0092677.enrichment.md`
    CA (Dr. Rachel Carson; clinician, scientist; fields: medical, medical_research)
    GL (Dr. Judith Glass; clinician, scientist; fields: medical, medical_research)
    JA (Dr. Elliot Jacobs; scientist; fields: medical_research)
    LE (Roger Levering; authority; fields: medical)
    CL (Edward Clemmens; authority; fields: medical)
    - fields: genetic (relevant), medical (central), medical_research (relevant), psychiatric (mention)
- tt0092733 — Catch the Heat — dossier `runs/shared/run_i/dossiers/tt0092733.md`; enrichment `runs/shared/run_i/dossiers/tt0092733.enrichment.md`
    HA (Jason Hannibal; lay; fields: medical)
    DO (the doctor at the estate; clinician; fields: medical)
    UD (the doctor in the United States; clinician; fields: medical)
    - fields: medical (relevant)
- tt0093286 — It's Alive III: Island of the Alive — dossier `runs/shared/run_i/dossiers/tt0093286.md`; enrichment `runs/shared/run_i/dossiers/tt0093286.enrichment.md`
    CB (Cabot; authority; fields: genetic)
    SW (Dr. Swenson; scientist; fields: genetic, medical_research)
    BR (Dr. Brewster; scientist; fields: genetic, medical_research)
    MO (Dr. Morrell; scientist; fields: genetic, medical_research)
    - fields: genetic (central), medical (mention), medical_research (relevant)
- tt0095756 — Not of This Earth — dossier `runs/shared/run_i/dossiers/tt0095756.md`; enrichment `runs/shared/run_i/dossiers/tt0095756.enrichment.md`
    JO (Mr. Johnson; operative; fields: medical_research)
    RO (Dr. Rochelle; clinician, scientist; fields: medical, medical_research)
    NS (Nadine Story; clinician; fields: medical)
    - fields: medical (relevant), medical_research (central)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b04-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b04-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
