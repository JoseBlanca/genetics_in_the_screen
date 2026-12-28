You are practitioner coder practitioners-b07-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt13893766 — Bull "Cloak and Beaker" — dossier `runs/shared/run_l/dossiers/tt13893766.md`; enrichment `runs/shared/run_l/dossiers/tt13893766.enrichment.md`
    PR (Dr. Edwin Pruitt; scientist; fields: genetic, medical_research)
    LA (Dr. Alfred Latham; scientist, authority; fields: genetic, medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical_research (central)
- tt1393742 — Jesus Henry Christ — dossier `runs/shared/run_l/dossiers/tt1393742.md`; enrichment `runs/shared/run_l/dossiers/tt1393742.enrichment.md`
    PA (Patricia Herman; lay; fields: reproductive)
    OH (Dr. Slavkin O'Hara; scientist; fields: psychological)
    GF (Dr. Gunter Flowers, the oncologist; clinician; fields: reproductive)
    NU (the male nurse with an adopted son; clinician; fields: none)
    - fields: genetic (relevant; identification: yes), reproductive (central), medical (mention), psychiatric (mention), psychological (relevant)
- tt1427241 — A Pierrot — dossier `runs/shared/run_l/dossiers/tt1427241.md`; enrichment `runs/shared/run_l/dossiers/tt1427241.enrichment.md`
    IZ (Izumi Okuno; scientist; fields: none)
    - fields: genetic (central), medical (mention)
- tt14623762 — Death Valley — dossier `runs/shared/run_l/dossiers/tt14623762.md`; enrichment `runs/shared/run_l/dossiers/tt14623762.enrichment.md`
    CH (Dr. Chloe; scientist; fields: none)
    - fields: genetic (central), reproductive (mention), medical (mention), medical_research (relevant)
- tt1496025 — Underworld: Awakening — dossier `runs/shared/run_l/dossiers/tt1496025.md`; enrichment `runs/shared/run_l/dossiers/tt1496025.enrichment.md`
    LA (Dr. Jacob Lane; scientist, authority; fields: genetic, medical_research)
    LI (Dr. Lida Daniels; scientist; fields: genetic, medical_research)
    CD (the coven doctor; clinician; fields: none)
    - fields: genetic (central), medical (mention), medical_research (central)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b07-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b07-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
