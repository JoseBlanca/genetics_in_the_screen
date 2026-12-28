You are practitioner coder practitioners-b02-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0264429 — Black Mask 2: City of Masks — dossier `runs/shared/run_l/dossiers/tt0264429.md`; enrichment `runs/shared/run_l/dossiers/tt0264429.enrichment.md`
    ZE (Zeus, leader of the Shadow Group; scientist, authority; fields: genetic)
    LA (Lang; operative; fields: genetic)
    MO (Dr. Moloch; scientist; fields: genetic, medical_research)
    ML (Dr. Marco Leung; scientist, clinician; fields: genetic, medical, medical_research)
    - fields: genetic (central), medical (relevant), medical_research (central), mind_not_stated (mention)
- tt0290095 — The Tuxedo — dossier `runs/shared/run_l/dossiers/tt0290095.md`; enrichment `runs/shared/run_l/dossiers/tt0290095.enrichment.md`
    DB (Dietrich Banning; authority; fields: genetic)
    SI (Dr. Simms; scientist; fields: genetic)
    DE (Delilah "Del" Blaine; scientist, operative; fields: none)
    - fields: genetic (central), medical (mention), medical_research (mention), nature_study (mention)
- tt0290884 — Tail Sting — dossier `runs/shared/run_l/dossiers/tt0290884.md`; enrichment `runs/shared/run_l/dossiers/tt0290884.enrichment.md`
    PS (Dr. Phillip Stewart; scientist; fields: genetic, medical_research)
    JR (Dr. Jennifer Ryan; scientist; fields: genetic, medical_research)
    SC (Scott, Dr. Millhouse; scientist; fields: genetic, medical_research)
    - fields: genetic (central), medical (mention), medical_research (relevant), nature_study (mention)
- tt0304564 — Pokémon: Mewtwo Returns — dossier `runs/shared/run_l/dossiers/tt0304564.md`; enrichment `runs/shared/run_l/dossiers/tt0304564.enrichment.md`
    MW (Mewtwo; not_applicable; fields: genetic)
    GI (Giovanni, leader of Team Rocket; authority; fields: genetic)
    LU (Luna Carson; scientist; fields: medical_research)
    CU (Cullen Calix; scientist; fields: medical_research)
    - fields: genetic (central), medical_research (relevant), veterinary (relevant), nature_study (mention)
- tt0318627 — Resident Evil: Apocalypse — dossier `runs/shared/run_l/dossiers/tt0318627.md`; enrichment `runs/shared/run_l/dossiers/tt0318627.enrichment.md`
    AS (Dr. Charles Ashford; scientist; fields: genetic, medical, medical_research)
    CA (Major Timothy Cain; authority, operative; fields: genetic, medical_research)
    IS (Dr. Alexander Isaacs; scientist, clinician; fields: medical, medical_research)
    - fields: genetic (central), medical (relevant), medical_research (relevant)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b02-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b02-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
