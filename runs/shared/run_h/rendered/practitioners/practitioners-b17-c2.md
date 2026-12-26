You are practitioner coder practitioners-b17-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt3949936 — The Secret Society of Souptown — dossier `runs/shared/run_h/dossiers/tt3949936.md`; enrichment `runs/shared/run_h/dossiers/tt3949936.enrichment.md`
    KR (Uncle Kristjan; scientist; fields: medical_research)
    VE (Paul Veenre; scientist; fields: medical_research)
    PE (Grandfather Peeter; scientist; fields: medical_research)
    KA (Kadri, the Mask; scientist; fields: medical_research)
    HA (Doctor Haljandi, Mari's mother; clinician; fields: medical)
    - fields: medical (relevant), medical_research (central)
- tt4218998 — Inhumane — dossier `runs/shared/run_h/dossiers/tt4218998.md`; enrichment `runs/shared/run_h/dossiers/tt4218998.enrichment.md`
    RM (Rachel Moreno; scientist, clinician, authority; fields: medical_research, psychological)
    GD (Gavin Demy; scientist; fields: medical_research)
    AA (Aaron Graybor; scientist, clinician; fields: medical_research, psychological)
    BG (Beverly Gale; clinician; fields: medical_research)
    MG (Maggie Richards; scientist, clinician; fields: medical_research, psychological)
    - fields: medical (mention), medical_research (relevant), psychological (central)
- tt4935110 — Collective Invention — dossier `runs/shared/run_h/dossiers/tt4935110.md`; enrichment `runs/shared/run_h/dossiers/tt4935110.enrichment.md`
    BY (Dr. Byun; scientist; fields: genetic, medical, medical_research)
    CM (the Chairman of Ogwang; authority; fields: genetic, medical_research)
    - fields: genetic (central), medical (relevant), medical_research (central)
- tt5370828 — The Art of Loving: Story of Michalina Wislocka — dossier `runs/shared/run_h/dossiers/tt5370828.md`; enrichment `runs/shared/run_h/dossiers/tt5370828.enrichment.md`
    MW (Michalina Wisłocka; scientist; fields: medical, medical_research)
    WA (Wanda; lay; fields: medical_research)
    PF (the professor of the cycle research; scientist, authority; fields: medical_research)
    - fields: medical (central), medical_research (relevant)
- tt5481404 — Dead Rising: Endgame — dossier `runs/shared/run_h/dossiers/tt5481404.md`; enrichment `runs/shared/run_h/dossiers/tt5481404.enrichment.md`
    RA (Dr. Leon Rand; scientist; fields: genetic, medical_research)
    SI (Susan Ingot; authority; fields: genetic, medical, medical_research)
    LY (General Lyons; authority, operative; fields: genetic, medical, medical_research)
    - fields: genetic (central), medical (relevant), medical_research (relevant)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b17-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b17-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
