You are practitioner coder practitioners-b12-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt12280196 — Labor, Lies and Murder — dossier `runs/shared/run_h/dossiers/tt12280196.md`; enrichment `runs/shared/run_h/dossiers/tt12280196.enrichment.md`
    JA (Jade Goddard; clinician; fields: none)
    BE (Bea Wexford; clinician; fields: medical)
    RI (Riley Bishop; clinician; fields: medical)
    DR (the scan doctor; clinician; fields: medical)
    - fields: genetic (mention), medical (central), psychological (mention)
- tt1270096 — The Invisible Chronicles — dossier `runs/shared/run_h/dossiers/tt1270096.md`; enrichment `runs/shared/run_h/dossiers/tt1270096.enrichment.md`
    GR (Griffin; scientist; fields: medical_research)
    TO (Tom; scientist; fields: medical_research)
    KE (Dr. Kemp; clinician; fields: psychological)
    - fields: medical_research (central), psychological (relevant)
- tt1274586 — Dying of the Light — dossier `runs/shared/run_h/dossiers/tt1274586.md`; enrichment `runs/shared/run_h/dossiers/tt1274586.enrichment.md`
    CL (the diagnosing doctor, apparently Dr. Clayborne; clinician; fields: medical)
    DS (Dr. Sanjar; clinician; fields: medical)
    CO (Iulian Cornel; scientist, clinician; fields: medical)
    - fields: genetic (mention), medical (relevant), medical_research (mention), psychological (mention)
- tt12876244 — Party Unity — dossier `runs/shared/run_h/dossiers/tt12876244.md`; enrichment `runs/shared/run_h/dossiers/tt12876244.enrichment.md`
    DJ (Don Jr.; lay; fields: medical_research)
    ER (Eric Trump; lay; fields: medical_research)
    FA (Dr. Anthony Fauci; clinician; fields: none)
    LI (Mike Lindell; lay; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), medical_research (relevant)
- tt1353097 — Kennedy's Brain — dossier `runs/shared/run_h/dossiers/tt1353097.md`; enrichment `runs/shared/run_h/dossiers/tt1353097.enrichment.md`
    LO (Louise Cantor; scientist; fields: none)
    HE (Henrik Cantor; investigator; fields: medical)
    HO (Dr. Christian Holloway; clinician, authority, scientist; fields: genetic, medical, medical_research)
    HK (Lars Hakansson; authority; fields: genetic, medical_research)
    LU (Lucinda; clinician; fields: medical)
    - fields: genetic (central), medical (relevant), medical_research (central)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b12-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b12-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
