You are practitioner coder practitioners-b17-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt2464366 — Dragon Flower — dossier `runs/shared/run_k/dossiers/tt2464366.md`; enrichment `runs/shared/run_k/dossiers/tt2464366.enrichment.md`
    FI (Fishlegs; lay; fields: nature_study)
    GT (Gothi; clinician; fields: veterinary)
    GB (Gobber; lay, clinician; fields: veterinary)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), veterinary (central), nature_study (relevant)
- tt2570858 — The Duke of Burgundy — dossier `runs/shared/run_k/dossiers/tt2570858.md`; enrichment `runs/shared/run_k/dossiers/tt2570858.enrichment.md`
    CY (Cynthia; scientist; fields: nature_study)
    EV (Evelyn; lay; fields: nature_study)
    VD (Dr. Viridana; scientist; fields: nature_study)
    SH (Dr. Schuller; scientist; fields: nature_study)
    - fields: medical (mention), nature_study (relevant)
- tt27572862 — Megalodon: The Frenzy — dossier `runs/shared/run_k/dossiers/tt27572862.md`; enrichment `runs/shared/run_k/dossiers/tt27572862.enrichment.md`
    CL (Dr. Rylie Clark; scientist, engineer, authority; fields: nature_study)
    HL (Dr. John Hilton; scientist; fields: nature_study)
    - fields: nature_study (relevant)
- tt28133314 — Go With the Lava Flow/An Un-Bee-Lievable Rosh Hashanah — dossier `runs/shared/run_k/dossiers/tt28133314.md`; enrichment `runs/shared/run_k/dossiers/tt28133314.enrichment.md`
    IS (Isla Coralton; scientist; fields: nature_study)
    MI (Miles (Spin); lay, operative; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (relevant)
- tt28133763 — The Royal Bake Off — dossier `runs/shared/run_k/dossiers/tt28133763.md`; enrichment `runs/shared/run_k/dossiers/tt28133763.enrichment.md`
    JA (Prince James of Samavia; scientist; fields: nature_study)
    AL (Allie Loman; lay; fields: nature_study)
    LM (Lady Marion, James's mother; scientist; fields: nature_study)
    - fields: genetic (mention), veterinary (mention), nature_study (relevant)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b17-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b17-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
