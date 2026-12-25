You are practitioner coder practitioners-b28-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt2384811 — Utopia — dossier `works/dossiers/tt2384811.md`; enrichment `works/dossiers/tt2384811.enrichment.md`
    CA (Philip Carvel (Mark Dane, Anton); scientist; units: Janus, Deel's syndrome)
    MI (Milner (Mr Rabbit); authority, operative; units: Janus)
    AS (Letts's Assistant; authority; units: Janus)
    LE (Conran Letts; scientist, authority; units: Janus, Deel's syndrome)
    WI (Wilson Wilson; lay; units: Janus)
    LM (Lane Monroe; scientist, authority; units: Janus)
    BR (Bridget; scientist; units: Janus)
    LG (Leah Gorsand; authority; units: Janus)
    TE (Terrence, the agent sent to release the flu; operative; units: Janus)
    NO (Norton; scientist; units: Deel's syndrome)
    DO (Christian Donaldson; scientist; units: Deel's syndrome)
    TB (Tony Bradley; scientist; units: Deel's syndrome)
    - settled storylines (units): Janus (arc: tt2618234, tt2618232, tt2618238, tt2618240, tt2618242, tt3371724, tt3850852, tt3867850, tt3892828, tt3902654, tt3916922); Deel's syndrome (arc: tt2618234, tt2618240, tt2618242, tt3850852, tt3867850, tt3892828, tt3902654, tt3916922)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b28-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b28-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
