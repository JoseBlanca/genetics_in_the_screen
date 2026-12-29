You are practitioner coder practitioners-b03-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0069698 — Alvin Purple — dossier `runs/shared/run_r/dossiers/tt0069698.md`; enrichment `runs/shared/run_r/dossiers/tt0069698.enrichment.md`
    AL (Alvin Purple; lay; fields: psychiatric)
    SO (Dr Liz Sort; clinician; fields: psychiatric)
    MC (Dr McBurney; clinician, authority; fields: psychiatric)
    - fields: psychiatric (central)
- tt0071211 — Between Wars — dossier `runs/shared/run_r/dossiers/tt0071211.md`; enrichment `runs/shared/run_r/dossiers/tt0071211.enrichment.md`
    TR (Edward Trenbow; clinician; fields: medical, psychiatric)
    SC (Karl Schneider; clinician; fields: psychiatric)
    AV (Peter Avante; clinician, scientist; fields: medical, medical_research)
    ST (Colonel Steele; clinician, authority; fields: medical)
    DI (the asylum director; authority; fields: medical, medical_research, psychiatric)
    - fields: medical (relevant), medical_research (relevant), psychiatric (central)
- tt0075194 — The Seven-Per-Cent Solution — dossier `runs/shared/run_r/dossiers/tt0075194.md`; enrichment `runs/shared/run_r/dossiers/tt0075194.enrichment.md`
    FR (Sigmund Freud; clinician, scientist; fields: psychiatric)
    WA (Dr John Watson; clinician; fields: psychiatric)
    - fields: medical (mention), medical_research (mention), psychiatric (central)
- tt0075923 — The Death of Richie — dossier `runs/shared/run_r/dossiers/tt0075923.md`; enrichment `runs/shared/run_r/dossiers/tt0075923.enrichment.md`
    LE (the parents' group leader; clinician; fields: mind_not_stated)
    FK (Miss Franklin; clinician; fields: none)
    PS (the psychiatrist; clinician; fields: none)
    - fields: medical (mention), psychiatric (mention), psychological (mention), mind_not_stated (relevant), veterinary (mention)
- tt0080691 — The Inventor — dossier `runs/shared/run_r/dossiers/tt0080691.md`; enrichment `runs/shared/run_r/dossiers/tt0080691.enrichment.md`
    HA (Dr Haberli; clinician; fields: psychiatric)
    PS (the asylum's pastor; authority; fields: psychiatric)
    - fields: medical (mention), psychiatric (relevant)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b03-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b03-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
