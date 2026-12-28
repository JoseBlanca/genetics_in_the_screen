You are practitioner coder practitioners-b03-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0376753 — Shark Attack in the Mediterranean — dossier `runs/shared/run_l/dossiers/tt0376753.md`; enrichment `runs/shared/run_l/dossiers/tt0376753.enrichment.md`
    BR (Dr. Verena Brandauer; scientist, authority; fields: genetic, medical_research)
    BE (Dr. Julia Bennet; scientist; fields: medical_research)
    HA (Sven Hansen; lay; fields: nature_study)
    - fields: genetic (central), medical (mention), medical_research (relevant), nature_study (relevant)
- tt0400944 — The Witches Hammer — dossier `runs/shared/run_l/dossiers/tt0400944.md`; enrichment `runs/shared/run_l/dossiers/tt0400944.enrichment.md`
    
    - fields: genetic (relevant)
- tt0412412 — Animal — dossier `runs/shared/run_l/dossiers/tt0412412.md`; enrichment `runs/shared/run_l/dossiers/tt0412412.enrichment.md`
    TN (Dr. Thomas Nielsen; scientist; fields: genetic, medical_research)
    JU (Dr. Justine Keller; scientist; fields: nature_study)
    SE (Dr. Sebastian Delnick; scientist, authority; fields: genetic, medical_research)
    GE (David Getner, Vincent's therapist; clinician; fields: none)
    - fields: genetic (central), medical (mention), medical_research (central), psychological (mention), nature_study (relevant)
- tt0418879 — Memory — dossier `runs/shared/run_l/dossiers/tt0418879.md`; enrichment `runs/shared/run_l/dossiers/tt0418879.enrichment.md`
    TB (Dr. Taylor Briggs; scientist, clinician; fields: genetic, medical, medical_research)
    DC (Dr. Deepra Chang ("Deep"); scientist, clinician; fields: genetic, medical, medical_research)
    WT (William Terrel; scientist; fields: genetic)
    CO (Dr. Costas; clinician; fields: medical)
    SL (Dr. Salvo; clinician; fields: medical)
    - fields: genetic (central), medical (relevant), medical_research (relevant), psychiatric (mention)
- tt0489279 — Razortooth — dossier `runs/shared/run_l/dossiers/tt0489279.md`; enrichment `runs/shared/run_l/dossiers/tt0489279.enrichment.md`
    SA (Dr. Soren Abramson; scientist, authority; fields: genetic, nature_study)
    DE (Delmar Coates; authority; fields: nature_study)
    - fields: genetic (central), medical (mention), veterinary (mention), nature_study (relevant)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b03-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b03-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
