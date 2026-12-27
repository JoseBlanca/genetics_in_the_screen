You are practitioner coder practitioners-b13-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt11212786 — Maggots — dossier `runs/shared/run_k/dossiers/tt11212786.md`; enrichment `runs/shared/run_k/dossiers/tt11212786.enrichment.md`
    ST (Stan Baxter; scientist; fields: genetic, nature_study)
    MC (Professor McNeil; scientist; fields: nature_study)
    - fields: genetic (central), nature_study (relevant)
- tt1198396 — Chawz — dossier `runs/shared/run_k/dossiers/tt1198396.md`; enrichment `runs/shared/run_k/dossiers/tt1198396.enrichment.md`
    SR (Byun Soo-ryun; scientist; fields: nature_study)
    CO (Soo-ryun's research colleague; scientist; fields: nature_study)
    CH (Chun Il-man; lay; fields: nature_study)
    - fields: genetic (relevant), medical (mention), nature_study (relevant)
- tt12484516 — Ferret Quest — dossier `runs/shared/run_k/dossiers/tt12484516.md`; enrichment `runs/shared/run_k/dossiers/tt12484516.enrichment.md`
    WI (Wildernessa; lay; fields: nature_study)
    SK (Stacks; lay; fields: nature_study)
    KE (Kelsey; lay; fields: nature_study)
    CR (Craig; lay; fields: nature_study)
    JP (J.P.; lay; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (relevant)
- tt1291736 — Utter Nonsense/Endangered Species — dossier `runs/shared/run_k/dossiers/tt1291736.md`; enrichment `runs/shared/run_k/dossiers/tt1291736.enrichment.md`
    S1 (Scientist #1; scientist; fields: nature_study)
    PE (Pete; scientist; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (relevant)
- tt1305059 — Pelican Blood — dossier `runs/shared/run_k/dossiers/tt1305059.md`; enrichment `runs/shared/run_k/dossiers/tt1305059.enrichment.md`
    NI (Nikko; lay; fields: nature_study)
    ST (Stevie; lay; fields: nature_study)
    BI (Bish; lay; fields: nature_study)
    CA (Cameron; lay; fields: nature_study)
    GC (Gary Cooper; lay; fields: nature_study)
    OW (Owen Whittle; lay; fields: nature_study)
    - fields: psychiatric (mention), nature_study (central)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b13-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b13-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
