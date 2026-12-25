You are practitioner coder practitioners-b32-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt8806524 — Star Trek: Picard — dossier `works/dossiers/tt8806524.md`; enrichment `works/dossiers/tt8806524.enrichment.md`
    MX (Bruce Maddox; scientist, authority; units: The flesh-and-blood androids)
    AS (Altan Inigo Soong; scientist, authority; units: The flesh-and-blood androids)
    JU (Agnes Jurati; scientist; units: The flesh-and-blood androids)
    DJ (Dahj Asha; scientist; units: The flesh-and-blood androids)
    SJ (Soji Asha; scientist; units: The flesh-and-blood androids)
    AD (Adam Soong; scientist, authority; units: Adam Soong and Kore)
    WE (Diane Werner; clinician, authority; units: Adam Soong and Kore)
    QQ (Q; lay; units: Adam Soong and Kore)
    BV (Beverly Crusher; clinician, scientist; units: Jack's inheritance, the altered Changelings and the Borg DNA)
    OK (Dr. Ohk; clinician; units: Jack's inheritance, the altered Changelings and the Borg DNA)
    VA (Vadic; operative; units: Jack's inheritance, the altered Changelings and the Borg DNA)
    PS (the Proteus scientist; scientist; units: Jack's inheritance, the altered Changelings and the Borg DNA)
    BQ (the Borg Queen; authority; units: Jack's inheritance, the altered Changelings and the Borg DNA)
    - settled storylines (units): The flesh-and-blood androids (arc: tt9381924, tt10073428, tt10073432); Adam Soong and Kore (arc: tt14435150, tt14435154, tt14440086, tt14435178); Jack's inheritance, the altered Changelings and the Borg DNA (arc: tt22012754, tt22012534, tt22012536, tt22012822, tt22012830)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b32-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b32-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
