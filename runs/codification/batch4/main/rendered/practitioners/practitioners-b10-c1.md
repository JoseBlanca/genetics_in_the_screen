You are practitioner coder practitioners-b10-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0663234 — Vector — dossier `works/dossiers/tt0663234.md`; enrichment `works/dossiers/tt0663234.enrichment.md`
    WE (Dr. Clarence Weaver; scientist, authority)
    GR (Martin Grolsch; scientist)
    HV (Lt. Havercamp; authority, clinician)
    CH (Charlie Eppes; scientist)
    LA (Larry Fleinhardt; scientist)
    RE (Dr. Renfro; scientist)
- tt0460745 — Chaos Theory — dossier `works/dossiers/tt0460745.md`; enrichment `works/dossiers/tt0460745.enrichment.md`
    DR (the doctor who gives the results; clinician)
- tt0780583 — Flight of the Living Dead: Outbreak on a Plane — dossier `works/dossiers/tt0780583.md`; enrichment `works/dossiers/tt0780583.enrichment.md`
    BE (Dr. Leo Bennett; scientist, authority)
    LU (Dr. Lucas Thorp; scientist)
    KE (Dr. Kelly Thorp; scientist)
    SE (Dr. Sebastian; scientist)
- tt0840304 — Ice Spiders — dossier `works/dossiers/tt0840304.md`; enrichment `works/dossiers/tt0840304.enrichment.md`
    SO (Dr. April Sommers; scientist)
    MA (Professor Marks; scientist, authority)
- tt0964586 — Skin — dossier `works/dossiers/tt0964586.md`; enrichment `works/dossiers/tt0964586.enrichment.md`
    SP (Dr. Sparks; scientist)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b10-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b10-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
