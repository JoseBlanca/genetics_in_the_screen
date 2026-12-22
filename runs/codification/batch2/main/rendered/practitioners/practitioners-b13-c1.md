You are practitioner coder practitioners-b13-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt6704606 — Madam Secretary "Revelation" — dossier `works/dossiers/tt6704606.md`; enrichment `works/dossiers/tt6704606.enrichment.md`
    ZA (Dr. Bill Zanner; scientist)
    SL (Reverend Andrew Slattery; authority)
    WA (Dr. Warner; scientist)
- tt5981944 — The Invisible Boy: Second Generation — dossier `works/dossiers/tt5981944.md`; enrichment `works/dossiers/tt5981944.enrichment.md`
    YE (Yelena; authority)
    KA (Dr. K (Boris Knyazev); clinician, scientist, engineer)
    ZV (Igor Zavarov; authority)
- tt5258074 — Crossbreed — dossier `works/dossiers/tt5258074.md`; enrichment `works/dossiers/tt5258074.enrichment.md`
    MR (Bruce Miller; scientist, authority)
- tt6034774 — Loophole — dossier `works/dossiers/tt6034774.md`; enrichment `works/dossiers/tt6034774.enrichment.md`
    BA (Dr. Bali; scientist)
    TU (Danel Turel; authority)
    AS (Asael; operative)
- tt11580602 — Coroner "CRISPR SISTR" — dossier `works/dossiers/tt11580602.md`; enrichment `works/dossiers/tt11580602.enrichment.md`
    JE (Jenny Cooper; investigator, clinician)
    SU (Dr. Sue Pham; scientist)
    AM (Dr. Ambrosia Pham; scientist)
    BR (Brad Morton; scientist)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b13-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b13-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
