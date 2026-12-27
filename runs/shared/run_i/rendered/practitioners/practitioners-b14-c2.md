You are practitioner coder practitioners-b14-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt1363468 — Zenith — dossier `runs/shared/run_i/dossiers/tt1363468.md`; enrichment `runs/shared/run_i/dossiers/tt1363468.enrichment.md`
    BE (Rudolf Berger; authority; fields: genetic)
    - fields: genetic (relevant), medical (relevant), medical_research (relevant), psychological (mention), mind_not_stated (mention)
- tt13648286 — Jango — dossier `runs/shared/run_i/dossiers/tt13648286.md`; enrichment `runs/shared/run_i/dossiers/tt13648286.enrichment.md`
    GA (Gautham; clinician; fields: medical)
    MI (Michael; scientist; fields: medical_research)
    DO (the doctor who examines the rescued woman; clinician; fields: medical)
    - fields: medical (relevant), medical_research (relevant)
- tt13834006 — Stuck Together — dossier `runs/shared/run_i/dossiers/tt13834006.md`; enrichment `runs/shared/run_i/dossiers/tt13834006.enrichment.md`
    GB (Jean-Paul Gabriel; scientist, clinician; fields: medical, medical_research)
    LE (Leila; clinician; fields: medical)
    - fields: genetic (mention), medical (central), medical_research (relevant)
- tt15574988 — Harlem's Renaissance Man — dossier `runs/shared/run_i/dossiers/tt15574988.md`; enrichment `runs/shared/run_i/dossiers/tt15574988.enrichment.md`
    AN (Andre Davis; clinician, scientist; fields: medical, medical_research)
    WE (Dr. Weavers; scientist, authority; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), medical_research (central), psychological (mention), mind_not_stated (mention)
- tt1560356 — Episode #1.2 — dossier `runs/shared/run_i/dossiers/tt1560356.md`; enrichment `runs/shared/run_i/dossiers/tt1560356.enrichment.md`
    DA (Dan Paley; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b14-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b14-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
