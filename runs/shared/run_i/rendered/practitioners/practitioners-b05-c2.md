You are practitioner coder practitioners-b05-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0096783 — Alien Nation (pilot of the series) — dossier `runs/shared/run_i/dossiers/tt0096783.md`; enrichment `runs/shared/run_i/dossiers/tt0096783.enrichment.md`
    CA (Cathy Frankel; scientist; fields: medical)
    RA (Ramna; scientist; fields: medical)
    HU (Dr. Hurwitz; scientist; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical (relevant), medical_research (mention)
- tt0100879 — Vital Signs — dossier `runs/shared/run_i/dossiers/tt0100879.md`; enrichment `runs/shared/run_i/dossiers/tt0100879.enrichment.md`
    MC (Michael Chatham; clinician; fields: medical)
    GW (Gina Wyler; clinician; fields: medical)
    KR (Kenny Rose; clinician; fields: medical)
    RE (Dr. David Redding; clinician, authority; fields: medical)
    BA (Dr. Donald Ballentine; clinician; fields: medical)
    FA (Michael's father; clinician; fields: medical)
    - fields: medical (central), psychiatric (mention)
- tt0101937 — Gawin — dossier `runs/shared/run_i/dossiers/tt0101937.md`; enrichment `runs/shared/run_i/dossiers/tt0101937.enrichment.md`
    NI (Nicolas Meyer, alias Gawin; clinician; fields: none)
    DO (Félix's doctor; clinician; fields: medical)
    XE (Pierre, alias Xerkès; clinician; fields: medical)
    - fields: medical (relevant), veterinary (mention)
- tt0102848 — Scanners II: The New Order — dossier `runs/shared/run_i/dossiers/tt0102848.md`; enrichment `runs/shared/run_i/dossiers/tt0102848.enrichment.md`
    FO (Commander Forrester; authority; fields: genetic, medical_research)
    MO (Dr. Morse; scientist; fields: genetic, medical_research)
    - fields: genetic (central), medical (relevant), medical_research (relevant), psychiatric (mention), veterinary (mention)
- tt0106421 — Black Jack: The Movie — dossier `runs/shared/run_i/dossiers/tt0106421.md`; enrichment `runs/shared/run_i/dossiers/tt0106421.enrichment.md`
    BJ (Black Jack (Kuroo Hazama); clinician, scientist; fields: medical, medical_research)
    JO (Jo Carroll Brane; scientist, authority; fields: genetic, medical_research)
    CB (Chairman Brane; authority; fields: genetic, reproductive, medical_research)
    TJ (Thomas Jonston; clinician, authority; fields: none)
    - fields: genetic (central), reproductive (relevant), medical (central), medical_research (central)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b05-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b05-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
