You are practitioner coder practitioners-b35-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt11680642 — Pantheon — dossier `works/dossiers/tt11680642.md`; enrichment `works/dossiers/tt11680642.enrichment.md`
    HO (Stephen Holstrom; scientist, engineer, authority; units: Project Caspian)
    PO (Julius Pope; authority; units: Project Caspian)
    RE (Renee; operative; units: Project Caspian)
    CD (Cary Duvall; operative; units: Project Caspian)
    VL (Dr. Karl Van Leuwen; clinician; units: Project Caspian)
    MK (Maddie Kim; engineer; units: Dave's genes and the DNA archive)
    DK (David Kim; engineer; units: Dave's genes and the DNA archive)
    MI (MIST; engineer; units: Dave's genes and the DNA archive)
    WX (Dr. Peter Waxman; scientist, engineer; units: Project Caspian)
    MO (Dr. Moore; authority, clinician; units: Project Caspian)
    - settled storylines (units): Project Caspian (arc: tt11990760, tt11990770, tt11990772, tt11990774, tt11990780, tt29508956, tt29511436, tt29511464, tt29511465, tt29511467); Dave's genes and the DNA archive (arc: tt29511470, tt29511471)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b35-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b35-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
