You are practitioner coder practitioners-b04-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_b/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt0112173 — Space: Above and Beyond — dossier `runs/shared/run_b/dossiers/tt0112173.md`; enrichment `runs/shared/run_b/dossiers/tt0112173.enrichment.md`
    MQ (T. C. McQueen; operative, authority; fields: medical; units: Ep 19 "R & R")
    LW (Captain Lewelyn; authority, operative; fields: reproductive; units: In Vitroes)
    HY (Diane Hayden; authority; fields: mind_not_stated; units: Ep 6 "Eyes")
    KN (Dr. Kanellos; clinician; fields: psychiatric; units: Ep 10 "Stay with the Dead")
    BU (Colonel Matthew Burke; investigator, authority; fields: psychological; units: Ep 13 "Level of Necessity")
    - fields: In Vitroes: genetic (central), reproductive (central); Ep 6 "Eyes": mind_not_stated (relevant); Ep 10 "Stay with the Dead": medical (mention), psychiatric (central); Ep 13 "Level of Necessity": medical (mention), psychological (central); Ep 15 "The Angriest Angel": genetic (mention), reproductive (mention), medical (relevant); Ep 19 "R & R": genetic (mention), medical (relevant)
    - settled storylines (units): In Vitroes (arc: tt0706368, tt0706365, tt0706362, tt0706380, tt0706361); Ep 6 "Eyes" (episode: tt0706362); Ep 10 "Stay with the Dead" (episode: tt0706372); Ep 13 "Level of Necessity" (episode: tt0706364); Ep 15 "The Angriest Angel" (episode: tt0706374); Ep 19 "R & R" (episode: tt0706369)

**Write**, in `runs/shared/run_b/practitioners/practitioners-b04-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_b/practitioners/practitioners-b04-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
