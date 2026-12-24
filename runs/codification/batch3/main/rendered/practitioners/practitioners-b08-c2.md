You are practitioner coder practitioners-b08-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0751528 — Send in the Clones — dossier `works/dossiers/tt0751528.md`; enrichment `works/dossiers/tt0751528.enrichment.md`
    AL (Alti, posing as the scientist Alexis Los Alamos; scientist)
    CL (Clea; lay)
    MA (Mac; engineer)
    PO (Polly; not_stated)
- tt0348124 — Stitch! The Movie — dossier `works/dossiers/tt0348124.md`; enrichment `works/dossiers/tt0348124.enrichment.md`
    JU (Dr. Jumba Jookiba; scientist)
    HA (Dr. Jacques von Hämsterviel; scientist, authority)
- tt0389912 — Deep Evil — dossier `works/dossiers/tt0389912.md`; enrichment `works/dossiers/tt0389912.enrichment.md`
    LA (Peter Lang (Peter Langdon); scientist)
    CO (Dr. Cole; scientist, operative)
    HR (Colonel Harrison; authority)
- tt0402022 — Æon Flux — dossier `works/dossiers/tt0402022.md`; enrichment `works/dossiers/tt0402022.enrichment.md`
    TV (Trevor Goodchild; scientist, authority)
    OR (Oren Goodchild; authority)
    KE (Keeper; clinician)
    CL (Claudius; scientist)
- tt0448090 — The Proud Family Movie — dossier `works/dossiers/tt0448090.md`; enrichment `works/dossiers/tt0448090.enrichment.md`
    RC (Dr. Carver, the original; scientist)
    CV (Dr. Carver II, the peanut clone; scientist, authority)

**Write**, in `runs/codification/batch3/main/practitioners/practitioners-b08-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch3/main/practitioners/practitioners-b08-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
