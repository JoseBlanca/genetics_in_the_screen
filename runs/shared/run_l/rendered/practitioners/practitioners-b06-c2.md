You are practitioner coder practitioners-b06-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt10545296 — The Hunger Games: The Ballad of Songbirds & Snakes — dossier `runs/shared/run_l/dossiers/tt10545296.md`; enrichment `runs/shared/run_l/dossiers/tt10545296.enrichment.md`
    VG (Dr. Volumnia Gaul; scientist, authority; fields: genetic)
    - fields: genetic (relevant), medical (mention), medical_research (mention)
- tt10603260 — Mike Tyson Mysteries "The Bucket List" — dossier `runs/shared/run_l/dossiers/tt10603260.md`; enrichment `runs/shared/run_l/dossiers/tt10603260.enrichment.md`
    HE (Herman, the father; scientist; fields: genetic)
    ST (Stella, the mother; lay; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central)
- tt12445718 — Scissor Seven "The Stan Trip" — dossier `runs/shared/run_l/dossiers/tt12445718.md`; enrichment `runs/shared/run_l/dossiers/tt12445718.enrichment.md`
    ZJ (Zhang Jiawen, Researcher Number 18; scientist; fields: genetic)
    PR (the Prince of Stan; authority; fields: genetic)
    MD (the Miracle Doctor; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (mention), medical_research (mention)
- tt1273116 — New Tricks "Couldn't Organise One" — dossier `runs/shared/run_l/dossiers/tt1273116.md`; enrichment `runs/shared/run_l/dossiers/tt1273116.enrichment.md`
    LI (Dr. Lilwall, "Steve"; scientist, investigator; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (mention)
- tt1277731 — Reptisaurus — dossier `runs/shared/run_l/dossiers/tt1277731.md`; enrichment `runs/shared/run_l/dossiers/tt1277731.enrichment.md`
    CA (Dr. Ann Carr; scientist; fields: genetic)
    SV (Dr. Stevens; scientist; fields: genetic)
    MG (General Morganstein; authority; fields: genetic)
    CG (the colleague killed by the first experiment; scientist; fields: none)
    - fields: genetic (central), medical (mention), nature_study (mention)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b06-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b06-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
