You are practitioner coder practitioners-b05-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0233298 — Batman Beyond: Return of the Joker — dossier `works/dossiers/tt0233298.md`; enrichment `works/dossiers/tt0233298.enrichment.md`
    JK (the Joker (the original man); lay)
    JC (the Joker encoded on the chip, living in Tim's body; lay)
    WO (Woof; lay)
- tt0246834 — The Other Me — dossier `works/dossiers/tt0246834.md`; enrichment `works/dossiers/tt0246834.enrichment.md`
    CO (Conrad; scientist, authority)
    VI (Victor; scientist, authority)
    WI (Will Browning; lay)
- tt0251005 — Carnivore — dossier `works/dossiers/tt0251005.md`; enrichment `works/dossiers/tt0251005.enrichment.md`
    WE (Dr. Arden Westmont; scientist)
    DA (Dana Anderson; authority)
- tt0568031 — Loose Ends — dossier `works/dossiers/tt0568031.md`; enrichment `works/dossiers/tt0568031.enrichment.md`
    CH (Dr. Jing-Mei Chen; clinician)
    WV (Dr. Kerry Weaver; clinician)
    RO (Dr. Robert Romano; clinician, authority)
- tt0278675 — Revelation — dossier `works/dossiers/tt0278675.md`; enrichment `works/dossiers/tt0278675.enrichment.md`
    GM (the Grand Master of the Order; authority)
    NW (Isaac Newton; scientist)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b05-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b05-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
