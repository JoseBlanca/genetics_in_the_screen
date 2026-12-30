You are practitioner coder practitioners-b17-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (4), each with the people to code (id, name, expertise, fields, units):**
- tt7821116 — Case 347 — dossier `runs/shared/run_u/dossiers/tt7821116.md`; enrichment `runs/shared/run_u/dossiers/tt7821116.enrichment.md`
    MJ (Dr. Mia Jansen; clinician, scientist; fields: psychological)
    TJ (Dr. Thomas Jansen; clinician, scientist; fields: psychiatric)
    GB (Dr. Gustaf Berchum; clinician, investigator; fields: none)
    IN (the person who films Mia's session; clinician; fields: none)
    - fields: medical (mention), psychiatric (relevant), psychological (central), mind_not_stated (mention)
- tt7916422 — Episode #2.10 — dossier `runs/shared/run_u/dossiers/tt7916422.md`; enrichment `runs/shared/run_u/dossiers/tt7916422.enrichment.md`
    RE (Reuven; clinician; fields: psychological)
    RA (Rabbi, the station commander; authority; fields: psychological)
    DR (the doctor who diagnosed Danny; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychological (central)
- tt9675324 — En lykkelig barndom — dossier `runs/shared/run_u/dossiers/tt9675324.md`; enrichment `runs/shared/run_u/dossiers/tt9675324.enrichment.md`
    BO (Professor Bach-Olsen, the psychologist; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychological (relevant)
- tt9892276 — Episode #1.1 — dossier `runs/shared/run_u/dossiers/tt9892276.md`; enrichment `runs/shared/run_u/dossiers/tt9892276.enrichment.md`
    SY (Wei Sung-yen; clinician; fields: psychological)
    ZY (Liu Zao-yun; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychological (central)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b17-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b17-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
