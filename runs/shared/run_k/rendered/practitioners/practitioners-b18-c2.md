You are practitioner coder practitioners-b18-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt3033080 — Extinction — dossier `runs/shared/run_k/dossiers/tt3033080.md`; enrichment `runs/shared/run_k/dossiers/tt3033080.enrichment.md`
    HO (Professor John Howson; scientist; fields: nature_study)
    RO (Rob; scientist; fields: nature_study)
    LI (Lisa; scientist; fields: nature_study)
    TI (Tim; scientist; fields: nature_study)
    JA (James; lay; fields: nature_study)
    - fields: genetic (mention), medical (mention), nature_study (central)
- tt31113157 — Tell Me Why These Things Are So Beautiful — dossier `runs/shared/run_k/dossiers/tt31113157.md`; enrichment `runs/shared/run_k/dossiers/tt31113157.enrichment.md`
    MV (Brother Marie-Victorin; scientist; fields: medical_research, nature_study)
    MG (Marcelle Gauvreau; lay; fields: medical_research, nature_study)
    - fields: medical (mention), medical_research (relevant), nature_study (central)
- tt3296870 — Time Collectors — dossier `runs/shared/run_k/dossiers/tt3296870.md`; enrichment `runs/shared/run_k/dossiers/tt3296870.enrichment.md`
    SA (Sam Adams; scientist; fields: nature_study)
    BR (Brad Adams; lay; fields: nature_study)
    MA (Maria; clinician; fields: nature_study)
    JO (Joe Taylor; scientist; fields: nature_study)
    - fields: medical (mention), nature_study (central)
- tt3778130 — Episode #1.9 — dossier `runs/shared/run_k/dossiers/tt3778130.md`; enrichment `runs/shared/run_k/dossiers/tt3778130.enrichment.md`
    VR (Vincent Rattrey; scientist; fields: medical_research, nature_study)
    NY (Natalie Yelburton; scientist; fields: medical_research, nature_study)
    ST (Professor Charlie Stoddart; scientist, authority; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), medical_research (relevant), mind_not_stated (mention), nature_study (relevant)
- tt4309834 — Away and Back — dossier `runs/shared/run_k/dossiers/tt4309834.md`; enrichment `runs/shared/run_k/dossiers/tt4309834.enrichment.md`
    GN (Ginny Newsom; scientist, clinician; fields: nature_study)
    FK (Frankie; lay; fields: nature_study)
    KY (Kyle; lay; fields: nature_study)
    - fields: medical (mention), veterinary (mention), nature_study (central)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b18-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b18-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
