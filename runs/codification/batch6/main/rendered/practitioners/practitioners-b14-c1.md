You are practitioner coder practitioners-b14-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt9021332 — When You Take an Unexpected Path — dossier `works/dossiers/tt9021332.md`; enrichment `works/dossiers/tt9021332.enrichment.md`
    MA (María; lay)
    CR (Cris; lay)
    DO (the doctor who does the biopsy; clinician)
- tt9106932 — If You Don't Like My Story, Write Your Own — dossier `works/dossiers/tt9106932.md`; enrichment `works/dossiers/tt9106932.enrichment.md`
    LT (Lady Trieu; authority)
    AV (Adrian Veidt; scientist, authority)
- tt11946300 — Deep Blue Sea 3 — dossier `works/dossiers/tt11946300.md`; enrichment `works/dossiers/tt11946300.enrichment.md`
    EC (Dr. Emma Collins; scientist, authority)
    RL (Dr. Richard Lowell; scientist)
    DU (Carl Durant; authority)
- tt12057580 — Amityville Island — dossier `works/dossiers/tt12057580.md`; enrichment `works/dossiers/tt12057580.enrichment.md`
    OR (Dr. Ormond; scientist)
    TY (Dr. Tyler; scientist)
- tt13944642 — Tickles the Clown — dossier `works/dossiers/tt13944642.md`; enrichment `works/dossiers/tt13944642.enrichment.md`
    KA (Commander Kali Devine; authority, operative)
    JE (Dr. Jekyll; scientist)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b14-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b14-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
