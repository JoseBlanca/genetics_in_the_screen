You are practitioner coder practitioners-b20-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (4), each with the people to code (id, name, expertise, fields, units):**
- tt8273982 — The Land Before Tim — dossier `runs/shared/run_k/dossiers/tt8273982.md`; enrichment `runs/shared/run_k/dossiers/tt8273982.enrichment.md`
    FR (Ms. Frizzle; lay; fields: nature_study)
    TI (Tim; lay; fields: nature_study)
    DA (DA (Dorothy Ann); lay; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (central)
- tt8327492 — Tito and the Birds — dossier `runs/shared/run_k/dossiers/tt8327492.md`; enrichment `runs/shared/run_k/dossiers/tt8327492.enrichment.md`
    TI (Tito; lay; fields: medical, medical_research, nature_study)
    RU (Dr. Rufus; scientist; fields: medical_research, nature_study)
    SA (Sara; lay; fields: medical_research, nature_study)
    BU (Buiú; lay, engineer; fields: nature_study)
    TE (Teo; lay, engineer; fields: medical_research, nature_study)
    AL (Alaor Souza; lay, authority; fields: medical_research)
    - fields: medical (relevant), medical_research (central), nature_study (central)
- tt8610126 — Drowning in Money — dossier `runs/shared/run_k/dossiers/tt8610126.md`; enrichment `runs/shared/run_k/dossiers/tt8610126.enrichment.md`
    HA (Violet Hart; scientist, investigator; fields: nature_study)
    SW (Mr. Sweeting; scientist; fields: nature_study)
    AL (Albert, Earl of Lincoln; scientist; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (relevant)
- tt9490476 — Episode #1.10 — dossier `runs/shared/run_k/dossiers/tt9490476.md`; enrichment `runs/shared/run_k/dossiers/tt9490476.enrichment.md`
    AI (Aikawa Kazuki; scientist; fields: nature_study)
    KA (Kashinoki Satoshi; scientist; fields: nature_study)
    SM (Samejima Shun; scientist, authority; fields: nature_study)
    NU (Numabukuro Junpei; scientist; fields: nature_study)
    MI (Mizumoto Ikumi; clinician, authority; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), nature_study (relevant)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b20-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b20-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
