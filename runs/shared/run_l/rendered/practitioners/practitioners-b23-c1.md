You are practitioner coder practitioners-b23-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt10872880 — Lego Jurassic World: Legend of Isla Nublar — dossier `runs/shared/run_l/dossiers/tt10872880.md`; enrichment `runs/shared/run_l/dossiers/tt10872880.enrichment.md`
    WU (Dr. Henry Wu; scientist; fields: genetic; units: The laboratory, Ep 5 "The Hybrid Horror!", Ep 11 "Blown Away!", Double Trouble)
    AL (Dr. Allison Miles; scientist; fields: genetic; units: The laboratory, Ep 5 "The Hybrid Horror!", Ep 11 "Blown Away!")
    MS (Simon Masrani; authority; fields: genetic, nature_study; units: The laboratory, Ep 5 "The Hybrid Horror!", Ep 11 "Blown Away!")
    DN (Danny Nedermeyer; engineer; fields: genetic; units: The laboratory)
    OW (Owen Grady; scientist, operative; fields: nature_study; units: The laboratory, Ep 5 "The Hybrid Horror!", Ep 10 "Fish Story!", Ep 11 "Blown Away!", Ep 12 "The Haunted and the Hunted!", Ep 13 "To the Extreme!", Ep 14 "Symptoms!")
    ST (Dr. Stella Hernandez; clinician; fields: veterinary; units: Ep 10 "Fish Story!", Ep 13 "To the Extreme!")
    GR (Dr. Alan Grant; scientist; fields: nature_study; units: Ep 11 "Blown Away!")
    - fields: The laboratory: genetic (central); Ep 5 "The Hybrid Horror!": genetic (central); Ep 10 "Fish Story!": veterinary (relevant); Ep 11 "Blown Away!": genetic (mention), nature_study (relevant); Ep 12 "The Haunted and the Hunted!": genetic (central); Ep 13 "To the Extreme!": veterinary (relevant); Ep 14 "Symptoms!": medical (central); Double Trouble: genetic (relevant)
    - settled storylines (units): The laboratory (arc: tt31530097, tt10912512, tt10912516, tt10912520, tt11512490, tt11639606, tt11669176, tt11669182); Ep 5 "The Hybrid Horror!" (episode: tt10912520); Ep 10 "Fish Story!" (episode: tt11062008); Ep 11 "Blown Away!" (episode: tt11289462); Ep 12 "The Haunted and the Hunted!" (episode: tt11512490); Ep 13 "To the Extreme!" (episode: tt11639606); Ep 14 "Symptoms!" (episode: tt11669176); Double Trouble (arc: tt12786916, tt12832952)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b23-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b23-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
