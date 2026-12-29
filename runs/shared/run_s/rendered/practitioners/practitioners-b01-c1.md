You are practitioner coder practitioners-b01-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_s/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (2), each with the people to code (id, name, expertise, fields, units):**
- tt0108530 — Web of Deception — dossier `runs/shared/run_s/dossiers/tt0108530.md`; enrichment `runs/shared/run_s/dossiers/tt0108530.enrichment.md`
    BE (Philip Benesch; clinician; fields: psychiatric)
    CL (Dr. Clarke; clinician, authority; fields: psychiatric)
    DA (Mike Dann; clinician; fields: psychiatric)
    SA (Dr. Sanford; clinician; fields: psychiatric)
    - fields: psychiatric (relevant)
- tt0349995 — The Soul Keeper — dossier `runs/shared/run_s/dossiers/tt0349995.md`; enrichment `runs/shared/run_s/dossiers/tt0349995.enrichment.md`
    SP (Sabina Spielrein; lay; fields: psychological)
    JU (Carl Gustav Jung; clinician; fields: psychiatric)
    BL (Professor Bleuler; clinician, authority; fields: psychiatric)
    FR (Freud; clinician; fields: none)
    - fields: medical (mention), psychiatric (central), psychological (relevant)

**Write**, in `runs/shared/run_s/practitioners/practitioners-b01-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_s/practitioners/practitioners-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
