You are practitioner coder practitioners-b15-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt15727244 — Nature Hates Jerks — dossier `runs/shared/run_k/dossiers/tt15727244.md`; enrichment `runs/shared/run_k/dossiers/tt15727244.enrichment.md`
    BTG (Bradley Trevor Greive (BTG); scientist; fields: nature_study)
    BO (Bonnie; lay; fields: nature_study)
    DI (Dietrich; scientist; fields: nature_study)
    UL (Ulrich; scientist; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), veterinary (mention), nature_study (central)
- tt1580030 — Turkles — dossier `runs/shared/run_k/dossiers/tt1580030.md`; enrichment `runs/shared/run_k/dossiers/tt1580030.enrichment.md`
    DA (David; lay; fields: nature_study)
    JE (Jen; lay; fields: nature_study)
    - fields: genetic (mention), veterinary (mention), nature_study (central)
- tt1582465 — A Birder's Guide to Everything — dossier `runs/shared/run_k/dossiers/tt1582465.md`; enrichment `runs/shared/run_k/dossiers/tt1582465.enrichment.md`
    DA (David Portnoy; lay; fields: nature_study)
    PE (Peter Nessbaum; lay; fields: nature_study)
    TI (Timmy Barsky; lay; fields: nature_study)
    EL (Ellen Reeves; lay; fields: nature_study)
    KO (Dr. Lawrence Konrad; scientist; fields: nature_study)
    DO (Dorothy Portnoy; scientist; fields: nature_study)
    - fields: medical (mention), mind_not_stated (mention), nature_study (central)
- tt1684927 — Swamp Shark — dossier `runs/shared/run_k/dossiers/tt1684927.md`; enrichment `runs/shared/run_k/dossiers/tt1684927.enrichment.md`
    RA (Rachel Broussard; lay; fields: nature_study)
    MA (Martin; lay; fields: nature_study)
    TO (Tommy Breysler; investigator, authority; fields: nature_study)
    - fields: medical (mention), nature_study (relevant)
- tt1712931 — Lost: Epilogue - The New Man in Charge — dossier `runs/shared/run_k/dossiers/tt1712931.md`; enrichment `runs/shared/run_k/dossiers/tt1712931.enrichment.md`
    CH (Dr. Pierre Chang; scientist; fields: nature_study)
    - fields: genetic (mention), psychiatric (mention), psychological (mention), nature_study (relevant)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b15-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b15-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
