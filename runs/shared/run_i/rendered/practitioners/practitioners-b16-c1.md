You are practitioner coder practitioners-b16-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt1757769 — Painless — dossier `runs/shared/run_i/dossiers/tt1757769.md`; enrichment `runs/shared/run_i/dossiers/tt1757769.enrichment.md`
    CA (Dr. Carcedo; clinician, authority; fields: medical)
    HO (Professor Hubert Holzmann; scientist, clinician; fields: medical, medical_research)
    DA (David Martel; not_applicable; fields: none)
    - fields: genetic (mention), medical (central), medical_research (relevant)
- tt1798181 — Enemy at the Dead End — dossier `runs/shared/run_i/dossiers/tt1798181.md`; enrichment `runs/shared/run_i/dossiers/tt1798181.enrichment.md`
    DP (Dr. Paik; clinician, scientist; fields: medical, medical_research)
    DC (Dr. Choi; clinician; fields: medical)
    NH (Nurse Ha; clinician; fields: medical)
    - fields: genetic (mention), medical (central), medical_research (relevant), psychiatric (mention)
- tt18988202 — El Justiciero — dossier `runs/shared/run_i/dossiers/tt18988202.md`; enrichment `runs/shared/run_i/dossiers/tt18988202.enrichment.md`
    DO (the doctor at whose practice Lucía was seen; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (relevant)
- tt19882022 — Episode #1.7 — dossier `runs/shared/run_i/dossiers/tt19882022.md`; enrichment `runs/shared/run_i/dossiers/tt19882022.enrichment.md`
    SY (Sara Yilmaz; scientist; fields: medical_research)
    JK (Jakob Kroos; authority; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), medical_research (relevant)
- tt23872910 — Episode #2.1 — dossier `runs/shared/run_i/dossiers/tt23872910.md`; enrichment `runs/shared/run_i/dossiers/tt23872910.enrichment.md`
    YS (Yoo Se-poong; clinician; fields: medical, medical_research, psychiatric)
    GY (Gye Ji-han; clinician, authority; fields: medical, medical_research)
    SE (Seo Eun-woo; clinician; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central), medical_research (relevant), psychiatric (relevant)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b16-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b16-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
