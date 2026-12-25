You are practitioner coder practitioners-b04-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_a/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt13546518 — 6 — dossier `runs/shared/run_a/dossiers/tt13546518.md`; enrichment `runs/shared/run_a/dossiers/tt13546518.enrichment.md`
    BA (Bayan Najm al-Din; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), psychological (mention)
- tt13711904 — F Is for Fire — dossier `runs/shared/run_a/dossiers/tt13711904.md`; enrichment `runs/shared/run_a/dossiers/tt13711904.enrichment.md`
    KR (Kristen Bouchard; clinician; fields: psychological)
    BG (Kurt Boggs; clinician; fields: psychiatric)
    TH (Mathilda's therapist; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: reproductive (mention), psychiatric (relevant), psychological (relevant)
- tt1379395 — An Honest Mistake — dossier `runs/shared/run_a/dossiers/tt1379395.md`; enrichment `runs/shared/run_a/dossiers/tt1379395.enrichment.md`
    DS (Derek Shepherd; clinician; fields: medical)
    AM (Addison Montgomery; clinician; fields: medical)
    RW (Richard Webber; clinician, authority; fields: medical)
    MC (Margaret Campbell; clinician; fields: medical)
    CY (Cristina Yang; clinician; fields: medical)
    OH (Owen Hunt; clinician; fields: medical)
    IS (Izzie Stevens; clinician; fields: medical)
    PE (Daisy Pepman; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt14229058 — Chuzhal — dossier `runs/shared/run_a/dossiers/tt14229058.md`; enrichment `runs/shared/run_a/dossiers/tt14229058.enrichment.md`
    FA (the girl's father; lay; fields: medical)
    MO (the girl's mother; lay; fields: medical)
    DR (the doctor of the local hospital; clinician; fields: medical)
    - fields: medical (relevant)
- tt17023920 — Don't Forget I Love You — dossier `runs/shared/run_a/dossiers/tt17023920.md`; enrichment `runs/shared/run_a/dossiers/tt17023920.enrichment.md`
    XX (Xu Xingyue; clinician, scientist; fields: psychological)
    LH (Lu Hong; clinician; fields: none)
    PH (Lu Yao's attending physician; clinician; fields: medical)
    SU (the surgeon who operated on Lu Yao; clinician; fields: medical)
    SV (the psychology supervisor; scientist, authority; fields: psychological)
    - fields: medical (central), psychological (relevant)

**Write**, in `runs/shared/run_a/practitioners/practitioners-b04-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_a/practitioners/practitioners-b04-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
