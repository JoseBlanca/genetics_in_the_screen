You are practitioner coder practitioners-b08-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0278089 — Terror of Prehistoric Bloody Monster from Space — dossier `runs/shared/run_k/dossiers/tt0278089.md`; enrichment `runs/shared/run_k/dossiers/tt0278089.enrichment.md`
    RA (Professor Jules Rassic; scientist; fields: nature_study)
    DI (Dino, Rassic's assistant; lay; fields: nature_study)
    SB (Sabrina; scientist; fields: nature_study)
    KA (Katia; scientist; fields: nature_study)
    ST (Steven, helper at the dig; lay; fields: nature_study)
    DM (Dimitri Prioux; scientist; fields: genetic, medical_research)
    - fields: genetic (relevant), medical (mention), medical_research (relevant), mind_not_stated (mention), nature_study (relevant)
- tt0282120 — The Wild Thornberrys Movie — dossier `runs/shared/run_k/dossiers/tt0282120.md`; enrichment `runs/shared/run_k/dossiers/tt0282120.enrichment.md`
    EL (Eliza Thornberry; lay; fields: nature_study)
    NI (Nigel Thornberry; lay; fields: nature_study)
    MA (Marianne Thornberry; lay; fields: nature_study)
    - fields: genetic (mention), veterinary (mention), nature_study (relevant)
- tt0282123 — A Ring of Endless Light — dossier `runs/shared/run_k/dossiers/tt0282123.md`; enrichment `runs/shared/run_k/dossiers/tt0282123.enrichment.md`
    VI (Vicky Austin; lay; fields: nature_study)
    AD (Adam Eddington; scientist; fields: nature_study)
    ZA (Dr. Zand; scientist, clinician; fields: veterinary, nature_study)
    RO (Rob Austin; lay; fields: nature_study)
    - fields: genetic (mention), medical (mention), psychological (mention), veterinary (relevant), nature_study (central)
- tt0293346 — Legend of the Chupacabra — dossier `runs/shared/run_k/dossiers/tt0293346.md`; enrichment `runs/shared/run_k/dossiers/tt0293346.enrichment.md`
    ME (Maria Esperanza; scientist; fields: genetic, nature_study)
    HD (Dr. Hernandez; scientist; fields: genetic, nature_study)
    - fields: genetic (relevant), medical (mention), nature_study (central)
- tt0302739 — The Lost World — dossier `runs/shared/run_k/dossiers/tt0302739.md`; enrichment `runs/shared/run_k/dossiers/tt0302739.enrichment.md`
    CH (Professor George Challenger; scientist; fields: nature_study)
    SU (Professor Leo Summerlee; scientist; fields: nature_study)
    MA (Edward Malone; lay; fields: nature_study)
    RX (Lord John Roxton; lay; fields: nature_study)
    AG (Agnes Cluny; lay; fields: nature_study)
    - fields: medical (mention), nature_study (central)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b08-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b08-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
