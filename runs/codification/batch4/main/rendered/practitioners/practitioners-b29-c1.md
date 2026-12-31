You are practitioner coder practitioners-b29-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt6917250 — Duel — dossier `works/dossiers/tt6917250.md`; enrichment `works/dossiers/tt6917250.enrichment.md`
    SJ (Lee Sung-joon; clinician; units: The Sanyoung clones)
    LY (Lee Yong-seob; scientist, clinician; units: The Sanyoung clones)
    HY (Han Yoo-ra; scientist, clinician, authority; units: The Sanyoung clones)
    PS (Park San-yeong; authority; units: The Sanyoung clones)
    SY (Park Seol-yeong (Seo-ryong), the chairman's son; authority; units: Ahn's cloned daughter)
    RJ (Ryu Jeong-suk; clinician; units: The Sanyoung clones)
    AJ (Ahn Jeong-dong; lay; units: Ahn's cloned daughter)
    - settled storylines (units): The Sanyoung clones (arc: tt7179106, tt7179108, tt7179114, tt7179116, tt7179118, tt7179120, tt7179122, tt7179128, tt7179132, tt7179130, tt7179134, tt7179138, tt7179140, tt7179144, tt7179142); Ahn's cloned daughter (arc: tt7179106, tt7179138)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b29-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b29-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
