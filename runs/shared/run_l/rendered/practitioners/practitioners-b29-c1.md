You are practitioner coder practitioners-b29-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt1740299 — The Man in the High Castle — dossier `runs/shared/run_l/dossiers/tt1740299.md`; enrichment `runs/shared/run_l/dossiers/tt1740299.enrichment.md`
    JS (John Smith; authority; fields: genetic; units: Thomas Smith's inherited disease)
    GA (Dr. Gerald Adler; clinician; fields: genetic, medical; units: Thomas Smith's inherited disease)
    AA (Alice Adler; lay; fields: genetic; units: Thomas Smith's inherited disease)
    RW (George Lincoln Rockwell; authority; fields: genetic; units: Thomas Smith's inherited disease)
    HI (Heinrich Himmler; authority; fields: genetic; units: Lebensborn)
    NU (the nurse who comes to test Jennifer; clinician; fields: genetic; units: Thomas Smith's inherited disease)
    MH (Martin Heusmann; authority; fields: genetic; units: Lebensborn)
    ME (Dr. Josef Mengele; scientist, clinician, authority; fields: none; units: Lebensborn)
    DR (Dr. Daniel Ryan; clinician; fields: psychiatric; units: Helen's analysis with Dr. Ryan)
    - fields: Thomas Smith's inherited disease: genetic (central), medical (relevant); Lebensborn: genetic (relevant), mind_not_stated (mention); Helen's analysis with Dr. Ryan: genetic (mention), psychiatric (central)
    - settled storylines (units): Thomas Smith's inherited disease (arc: tt4845296, tt5646866, tt5673892, tt5880462, tt5880476, tt6039452, tt5952350, tt6386614, tt6386620, tt6386624, tt6386632, tt6386636, tt6386638, tt6386640); Lebensborn (arc: tt5833860, tt5880462, tt6386614, tt6386620, tt6386632, tt6386630, tt6386636); Helen's analysis with Dr. Ryan (arc: tt6386620, tt6386624, tt6386632, tt6386630, tt6386634, tt6386636)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b29-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b29-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
