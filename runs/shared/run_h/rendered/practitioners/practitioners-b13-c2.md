You are practitioner coder practitioners-b13-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt13964142 — Well Played, Crackers — dossier `runs/shared/run_h/dossiers/tt13964142.md`; enrichment `runs/shared/run_h/dossiers/tt13964142.enrichment.md`
    DR (the sketch doctor; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central), medical_research (relevant)
- tt1463481 — Chapter 8: Xing xing — dossier `runs/shared/run_h/dossiers/tt1463481.md`; enrichment `runs/shared/run_h/dossiers/tt1463481.enrichment.md`
    NU (the nurse; clinician; fields: medical)
    DR (the doctor who explains the scans; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)
- tt15048078 — Die gong mie shu — dossier `runs/shared/run_h/dossiers/tt15048078.md`; enrichment `runs/shared/run_h/dossiers/tt15048078.enrichment.md`
    LU (Lu Zhishuo; clinician, scientist; fields: medical, medical_research)
    SI (Lu Siniang; clinician; fields: medical, medical_research)
    YA (Yang Qingtian, prefect of Bingzhou; authority; fields: medical_research)
    - fields: medical (relevant), medical_research (central)
- tt15048614 — Blurr — dossier `runs/shared/run_h/dossiers/tt15048614.md`; enrichment `runs/shared/run_h/dossiers/tt15048614.enrichment.md`
    GY (Gayatri; scientist; fields: none)
    DR (the eye doctor (Dr. Aman / Dr. Raman); clinician; fields: medical)
    CH (Chander, posing as the nurse Deepak; clinician; fields: medical)
    DP (the real Deepak Joshi; clinician; fields: none)
    - fields: medical (relevant)
- tt1526744 — Déchaînées — dossier `runs/shared/run_h/dossiers/tt1526744.md`; enrichment `runs/shared/run_h/dossiers/tt1526744.enrichment.md`
    
    - fields: medical (relevant), psychiatric (mention), mind_not_stated (mention)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b13-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b13-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
