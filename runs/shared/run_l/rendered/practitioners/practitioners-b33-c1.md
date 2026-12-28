You are practitioner coder practitioners-b33-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt4378456 — Second Chance — dossier `runs/shared/run_l/dossiers/tt4378456.md`; enrichment `runs/shared/run_l/dossiers/tt4378456.enrichment.md`
    OT (Otto Goodwin; scientist, clinician, engineer; fields: genetic, medical, medical_research; units: Regeneration, Mary's cure)
    MA (Mary Goodwin; scientist, authority; fields: genetic, medical_research; units: Regeneration, Mary's cure)
    CO (Connor Graff; authority; fields: genetic, medical_research; units: Regeneration)
    GL (Gloria Mundy; scientist; fields: none; units: Regeneration)
    ON (Mary's oncologist; clinician; fields: medical; units: Mary's cure)
    LE (Dr. Lesueur; clinician; fields: medical_research; units: Ep 6 "Palimpsest")
    - fields: Regeneration: genetic (central), medical_research (central), psychiatric (mention), psychological (mention), mind_not_stated (mention); Mary's cure: genetic (relevant), medical (central), medical_research (relevant); Ep 6 "Palimpsest": medical (mention), medical_research (central)
    - settled storylines (units): Regeneration (arc: tt4471892, tt5004000, tt5003998, tt5003980, tt5003982, tt5003996, tt5004006, tt5004010, tt5003978, tt5003984); Mary's cure (arc: tt4471892, tt5004000, tt5003998, tt5003982, tt5003996, tt5004006, tt5004010); Ep 6 "Palimpsest" (episode: tt5003996)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b33-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b33-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
