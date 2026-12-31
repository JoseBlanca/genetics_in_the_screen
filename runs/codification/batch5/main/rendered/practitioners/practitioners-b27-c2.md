You are practitioner coder practitioners-b27-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt2758950 — Helix — dossier `works/dossiers/tt2758950.md`; enrichment `works/dossiers/tt2758950.enrichment.md`
    HT (Hiroshi Hatake; scientist, clinician, authority; units: Ilaria, St. Germain)
    JW (Julia Walker; scientist; units: Ilaria, St. Germain)
    AF (Alan Farragut; scientist, clinician, authority; units: Ilaria, St. Germain)
    SJ (Sarah Jordan; scientist, clinician; units: Ilaria, St. Germain)
    PF (Peter Farragut; scientist, clinician; units: Ilaria, St. Germain)
    DB (Doreen Boyle; scientist, clinician; units: Ilaria)
    CS (Constance Sutton; authority; units: Ilaria)
    JA (Jane Walker; scientist; units: Ilaria)
    GM (Gunnar Mikaelsson; scientist; units: Ilaria)
    MI (Brother Michael; scientist, authority; units: St. Germain)
    AG (Sister Agnes; clinician, scientist; units: St. Germain)
    AN (Sister Anne; scientist, authority; units: St. Germain)
    AM (Sister Amy; scientist, authority; units: St. Germain)
    KS (Kyle Sommer; scientist, clinician, investigator; units: St. Germain)
    - settled storylines (units): Ilaria (arc: tt3077620, tt3199326, tt3258804, tt3156214, tt3348266, tt3348268, tt3348270, tt3362048, tt3348272, tt3326192, tt3326196, tt3400024, tt3631420, tt3735772, tt3735774, tt3735778, tt3735780, tt3735782, tt3735784, tt3735786, tt3735788, tt3735790, tt3735792, tt3735794); St. Germain (arc: tt3631420, tt3735772, tt3735774, tt3735778, tt3735780, tt3735782, tt3735784, tt3735786, tt3735788, tt3735790, tt3735792, tt3735794)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b27-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b27-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
