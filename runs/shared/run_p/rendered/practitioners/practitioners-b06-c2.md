You are practitioner coder practitioners-b06-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0107662 — The Rice People — dossier `runs/shared/run_p/dossiers/tt0107662.md`; enrichment `runs/shared/run_p/dossiers/tt0107662.enrichment.md`
    PO (Poeuv; lay; fields: nature_practice)
    OM (Om; lay; fields: nature_practice)
    SA (Sakha (Sokha); lay; fields: nature_practice)
    HE (the village healer; clinician; fields: medical)
    - fields: medical (relevant), mind_not_stated (relevant), nature_practice (central)
- tt0112908 — Drzewa — dossier `runs/shared/run_p/dossiers/tt0112908.md`; enrichment `runs/shared/run_p/dossiers/tt0112908.enrichment.md`
    EW (Ewa; scientist; fields: nature_study)
    PF (the Professor; scientist; fields: nature_study)
    - fields: nature_study (central)
- tt0114372 — A Season of Hope — dossier `runs/shared/run_p/dossiers/tt0114372.md`; enrichment `runs/shared/run_p/dossiers/tt0114372.enrichment.md`
    MH (Michael Hackett; lay; fields: nature_practice)
    EH (Elizabeth Hackett; lay; fields: nature_practice)
    WP (Wallace Porter; authority; fields: nature_practice)
    PD (Paul Davis; authority, investigator; fields: nature_study, nature_practice)
    WE (Wells; investigator; fields: nature_study)
    CA (Carl; investigator; fields: nature_study)
    - fields: medical (mention), nature_study (relevant), nature_practice (central)
- tt0116329 — Fly Away Home — dossier `runs/shared/run_p/dossiers/tt0116329.md`; enrichment `runs/shared/run_p/dossiers/tt0116329.enrichment.md`
    AM (Amy Alden; lay; fields: nature_practice)
    TH (Thomas Alden; lay, engineer; fields: nature_study, nature_practice)
    SE (Glen Seifert; authority; fields: nature_practice)
    KI (Dr. Killian; scientist; fields: nature_practice)
    - fields: veterinary (mention), nature_study (relevant), nature_practice (central)
- tt0117909 — Earth — dossier `runs/shared/run_p/dossiers/tt0117909.md`; enrichment `runs/shared/run_p/dossiers/tt0117909.enrichment.md`
    AN (Ángel; investigator; fields: nature_practice)
    TS (Tomás; lay; fields: nature_practice)
    - fields: medical (mention), psychiatric (mention), nature_study (mention), nature_practice (relevant)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b06-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b06-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
