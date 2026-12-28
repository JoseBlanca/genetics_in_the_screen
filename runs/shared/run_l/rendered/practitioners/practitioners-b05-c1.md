You are practitioner coder practitioners-b05-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0678057 — The Pretender "A Virus Among Us" — dossier `runs/shared/run_l/dossiers/tt0678057.md`; enrichment `runs/shared/run_l/dossiers/tt0678057.enrichment.md`
    GB (Dr. Walter Garber; scientist; fields: genetic, medical_research)
    JF (Dr. Jon Florence; scientist; fields: medical_research)
    JA (Jarod; investigator, clinician; fields: medical_research)
    HO (Dr. Lisa Hoffman; scientist; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (mention), medical_research (relevant), psychological (mention)
- tt0796678 — Danny Phantom "Kindred Spirits" — dossier `runs/shared/run_l/dossiers/tt0796678.md`; enrichment `runs/shared/run_l/dossiers/tt0796678.enrichment.md`
    VL (Vlad Plasmius (Vlad Masters); not_stated; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central)
- tt0831887 — The Spirit — dossier `runs/shared/run_l/dossiers/tt0831887.md`; enrichment `runs/shared/run_l/dossiers/tt0831887.enrichment.md`
    OC (the Octopus; scientist; fields: genetic, medical_research)
    FL (Silken Floss; scientist; fields: genetic, medical_research)
    - fields: genetic (central), medical (mention), medical_research (central)
- tt0912597 — L: Change the World — dossier `runs/shared/run_l/dossiers/tt0912597.md`; enrichment `runs/shared/run_l/dossiers/tt0912597.enrichment.md`
    LL (L Lawliet; investigator; fields: medical_research)
    NI (Dr. Kimihiko Nikaido; scientist; fields: genetic, medical_research)
    KU (Dr. Kimiko Kujo (K); scientist, authority; fields: genetic)
    MT (Dr. Koichi Matsudo; scientist, clinician; fields: medical, medical_research)
    MA (Maki Nikaido; lay; fields: genetic)
    - fields: genetic (central), medical (relevant), medical_research (central), nature_study (mention)
- tt10324122 — Secret Society of Second-Born Royals — dossier `runs/shared/run_l/dossiers/tt10324122.md`; enrichment `runs/shared/run_l/dossiers/tt10324122.enrichment.md`
    SM (Princess Sam; lay; fields: genetic)
    JN (January; lay; fields: genetic)
    JM (Professor James Morrow; operative; fields: genetic)
    ED (Edmond (Inmate 34); operative; fields: genetic)
    - fields: genetic (central), medical (mention)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b05-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b05-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
