You are practitioner coder practitioners-b02-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0063465 — Project X — dossier `runs/shared/run_h/dossiers/tt0063465.md`; enrichment `runs/shared/run_h/dossiers/tt0063465.enrichment.md`
    HA (Hagen Arnold; scientist, operative; fields: none)
    CR (Dr. Crowther; scientist; fields: medical_research, psychological)
    LC (Dr. Lee Craig; scientist; fields: psychological)
    VE (Dr. Tony Verity; scientist, clinician; fields: psychological)
    TA (Dr. George Tarvin; scientist, clinician; fields: psychological)
    HO (Colonel Holt, head of Security; authority; fields: psychological)
    GA (Gregory Gallea; operative; fields: genetic)
    - fields: genetic (central), medical (mention), medical_research (relevant), psychological (central)
- tt0064078 — Les libertines — dossier `runs/shared/run_h/dossiers/tt0064078.md`; enrichment `runs/shared/run_h/dossiers/tt0064078.enrichment.md`
    IS (Isabelle; clinician, authority; fields: medical, psychiatric)
    DE (Dr Delmas; clinician; fields: medical)
    IR (Irene; clinician; fields: medical)
    LA (Philippe Lansac; authority; fields: medical, psychiatric)
    - fields: medical (relevant), psychiatric (relevant)
- tt0065842 — Mr. Superinvisible — dossier `runs/shared/run_h/dossiers/tt0065842.md`; enrichment `runs/shared/run_h/dossiers/tt0065842.enrichment.md`
    DE (Dr. Peter Denwell; scientist; fields: genetic, medical_research)
    PK (Dr. Max Pochke (Kokofrecovitch); scientist; fields: genetic, medical_research)
    RA (Dr. Ranji; scientist; fields: medical_research)
    HA (Harold; scientist; fields: genetic)
    MS (Mamma Spot; authority; fields: genetic)
    - fields: genetic (relevant), medical_research (central)
- tt0069467 — Cries & Whispers — dossier `runs/shared/run_h/dossiers/tt0069467.md`; enrichment `runs/shared/run_h/dossiers/tt0069467.enrichment.md`
    AN (Anna; lay; fields: medical)
    DA (David, the doctor; clinician; fields: medical)
    - fields: medical (central)
- tt0074851 — The Man Who Fell to Earth — dossier `runs/shared/run_h/dossiers/tt0074851.md`; enrichment `runs/shared/run_h/dossiers/tt0074851.enrichment.md`
    BR (Dr Nathan Bryce; scientist, engineer; fields: none)
    - fields: medical_research (relevant)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b02-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
