You are practitioner coder practitioners-b03-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0076271 — Kingdom of the Spiders — dossier `runs/shared/run_k/dossiers/tt0076271.md`; enrichment `runs/shared/run_k/dossiers/tt0076271.enrichment.md`
    HA (Robert "Rack" Hansen; clinician; fields: veterinary)
    DA (Diane Ashley; scientist; fields: nature_study)
    - fields: genetic (mention), medical (mention), veterinary (relevant), nature_study (relevant)
- tt0078203 — Sasquatch: The Legend of Bigfoot — dossier `runs/shared/run_k/dossiers/tt0078203.md`; enrichment `runs/shared/run_k/dossiers/tt0078203.enrichment.md`
    CE (Chuck Evans; scientist, authority; fields: nature_study)
    PM (Dr. Paul Markham; scientist; fields: nature_study)
    TB (Techka Blackhawk; lay; fields: nature_study)
    HP (Hank Parshall; lay; fields: nature_study)
    - fields: medical (mention), nature_study (central)
- tt0078350 — The Swarm — dossier `runs/shared/run_k/dossiers/tt0078350.md`; enrichment `runs/shared/run_k/dossiers/tt0078350.enrichment.md`
    CR (Dr. Bradford Crane; scientist, authority; fields: medical_research, nature_study)
    HA (Captain Helena Anderson; clinician; fields: medical)
    KR (Dr. Walter Krim; scientist, clinician; fields: medical, medical_research)
    HU (Dr. Hubbard; scientist; fields: nature_study)
    NE (Dr. Newman; scientist; fields: nature_study)
    - fields: genetic (mention), medical (relevant), medical_research (relevant), nature_study (central)
- tt0079718 — Flatfoot in Egypt — dossier `runs/shared/run_k/dossiers/tt0079718.md`; enrichment `runs/shared/run_k/dossiers/tt0079718.enrichment.md`
    CP (Professor Coriolano Cerullo; scientist; fields: nature_study)
    - fields: medical (mention), nature_study (central)
- tt0080715 — The Falls — dossier `runs/shared/run_k/dossiers/tt0080715.md`; enrichment `runs/shared/run_k/dossiers/tt0080715.enrichment.md`
    OF (Orchard Falla; lay; fields: nature_study)
    SF (Standard Fallaby; lay; fields: nature_study)
    AF (Appis Fallabus's father; lay; fields: nature_study)
    GO (Gandy Ova; lay; fields: nature_study)
    AC (Astra Fallcas; scientist; fields: nature_study)
    TH (Throper Fallcaster; lay; fields: nature_study)
    TO (Tolley Falluger; scientist; fields: nature_study)
    AM (Agostina Fallmutt; scientist; fields: nature_study)
    - fields: genetic (mention), medical (mention), medical_research (mention), mind_not_stated (mention), veterinary (mention), nature_study (relevant)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b03-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b03-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
