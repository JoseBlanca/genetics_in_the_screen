You are practitioner coder practitioners-b19-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt7033090 — Story Eight — dossier `runs/shared/run_h/dossiers/tt7033090.md`; enrichment `runs/shared/run_h/dossiers/tt7033090.enrichment.md`
    LA (Dr. Laurie Gallif; clinician, scientist; fields: medical, medical_research)
    NU (the nurse (Darnell); clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central), medical_research (central)
- tt7233106 — The Amaranth — dossier `runs/shared/run_h/dossiers/tt7233106.md`; enrichment `runs/shared/run_h/dossiers/tt7233106.enrichment.md`
    CA (Dr. Alan Campbell; clinician, scientist, authority; fields: reproductive, medical, medical_research)
    RI (Richard Kendrick; lay; fields: reproductive)
    RM (Rima; clinician; fields: medical)
    PA (Patsy Howard; authority; fields: medical, medical_research)
    - fields: reproductive (relevant), medical (central), medical_research (central), veterinary (mention)
- tt7323718 — Nawab — dossier `runs/shared/run_h/dossiers/tt7323718.md`; enrichment `runs/shared/run_h/dossiers/tt7323718.enrichment.md`
    DC (the doctor who campaigns in the election; clinician; fields: medical)
    HD (the hospital doctor; clinician; fields: medical)
    - fields: medical (relevant)
- tt8189142 — Episode #1.26 — dossier `runs/shared/run_h/dossiers/tt8189142.md`; enrichment `runs/shared/run_h/dossiers/tt8189142.enrichment.md`
    IM (the Indian monk; scientist; fields: medical_research)
    YD (Yideng; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central), medical_research (relevant)
- tt8513044 — Nonsense — dossier `runs/shared/run_h/dossiers/tt8513044.md`; enrichment `runs/shared/run_h/dossiers/tt8513044.enrichment.md`
    CD (the casualty doctor; clinician; fields: medical)
    SD (the surgeon who explains the outcome; clinician; fields: medical)
    NU (the nurse; clinician; fields: medical)
    - fields: medical (central)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b19-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b19-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
