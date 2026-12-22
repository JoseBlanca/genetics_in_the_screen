You are practitioner coder practitioners-b02-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0706330 — Space: 1999 "Mission of the Darians" — dossier `works/dossiers/tt0706330.md`; enrichment `works/dossiers/tt0706330.enrichment.md`
    NM (Neman, captain of the Daria; authority)
    KA (Kara, Director of Reconstruction; authority)
    HD (Hadin, leader of the Survivors; authority)
    HR (Dr. Helena Russell; clinician)
    BG (Professor Victor Bergman; scientist)
- tt0078404 — Tobi — dossier `works/dossiers/tt0078404.md`; enrichment `works/dossiers/tt0078404.enrichment.md`
    BU (Dr. Burman, director of the Bio-molecular Institute; scientist, authority)
    JU (Doctor Juldain, of the medical centre; clinician)
    SC (a scientist on television; scientist)
- tt0500271 — Blake's 7 "The Web" — dossier `works/dossiers/tt0500271.md`; enrichment `works/dossiers/tt0500271.enrichment.md`
    SY (Saymon, the one body holding the minds of the six exiled scientists (the Lost); scientist, authority)
    NO (Novara; scientist)
    GE (Geela; scientist)
- tt0075859 — The Clones of Bruce Lee — dossier `works/dossiers/tt0075859.md`; enrichment `works/dossiers/tt0075859.enrichment.md`
    LU (Professor Lucas; scientist)
    CO (Colonel Collin of the SBI; authority, investigator)
    NG (Dr. Ngai; scientist, authority)
- tt0081457 — Scared to Death — dossier `works/dossiers/tt0081457.md`; enrichment `works/dossiers/tt0081457.enrichment.md`
    AM (Dr. Ed Amberdine; scientist)
    SH (Sherry Carpenter; scientist)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b02-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
