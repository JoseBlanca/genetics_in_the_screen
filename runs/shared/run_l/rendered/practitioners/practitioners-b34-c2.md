You are practitioner coder practitioners-b34-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt6135682 — Marvel's Spider-Man — dossier `runs/shared/run_l/dossiers/tt6135682.md`; enrichment `runs/shared/run_l/dossiers/tt6135682.enrichment.md`
    PP (Peter Parker / Spider-Man; scientist, clinician; fields: genetic, medical, medical_research; units: Jackal's spider army, Rhino, Ep S1E11 "Halloween Moon", Lizard, Hobgoblin, Ep S2E5 "School of Hard Knocks", Synthetic symbiote and Dark Goblin)
    JA (Raymond Warren / the Jackal; scientist; fields: genetic, medical_research; units: Jackal's spider army, Rhino, Synthetic symbiote and Dark Goblin)
    NO (Norman Osborn; authority; fields: genetic, medical, medical_research; units: Jackal's spider army, Ep S1E11 "Halloween Moon", Lizard, Synthetic symbiote and Dark Goblin)
    MI (Miles Morales; scientist, clinician; fields: genetic, medical, medical_research; units: Jackal's spider army, Rhino, Lizard, Synthetic symbiote and Dark Goblin)
    GW (Gwen Stacy; scientist, clinician; fields: genetic, medical, medical_research; units: Jackal's spider army, Rhino, Ep S1E11 "Halloween Moon", Synthetic symbiote and Dark Goblin)
    AN (Anya Corazon; scientist, clinician; fields: genetic, medical, medical_research; units: Jackal's spider army, Rhino, Synthetic symbiote and Dark Goblin)
    HA (Harry Osborn; scientist, clinician; fields: genetic, medical, medical_research; units: Jackal's spider army, Ep S1E11 "Halloween Moon", Hobgoblin, Synthetic symbiote and Dark Goblin)
    OT (Otto Octavius; scientist, clinician; fields: genetic, medical, medical_research; units: Jackal's spider army, Rhino, Lizard, Ep S2E18 "Cloak and Dagger")
    MX (Max Modell; scientist, authority, clinician; fields: genetic, medical, medical_research; units: Rhino, Synthetic symbiote and Dark Goblin)
    SW (Swarm; operative; fields: genetic; units: Rhino)
    JJ (John Jameson / Man-Wolf; scientist; fields: genetic, medical_research; units: Ep S1E11 "Halloween Moon")
    BA (Bruce Banner / the Hulk; scientist, clinician; fields: genetic, medical; units: Ep S1E11 "Halloween Moon")
    CC (Curt Connors / the Lizard; scientist; fields: genetic, medical_research; units: Lizard, Synthetic symbiote and Dark Goblin)
    RA (Monica Rappaccini; scientist, authority; fields: genetic, medical_research; units: Ep S2E5 "School of Hard Knocks")
    GR (Grady Scraps; scientist; fields: genetic, medical_research; units: Ep S2E5 "School of Hard Knocks", Synthetic symbiote and Dark Goblin)
    TS (Tiberius Stone; authority, scientist; fields: medical_research; units: Ep S2E18 "Cloak and Dagger")
    AM (Anna Maria Marconi; scientist; fields: none; units: Ep S2E18 "Cloak and Dagger")
    - fields: Jackal's spider army: genetic (central), medical (relevant), medical_research (relevant); Rhino: genetic (central), medical (relevant), medical_research (relevant), nature_study (mention); Ep S1E11 "Halloween Moon": genetic (central), medical (relevant), medical_research (relevant); Lizard: genetic (central), medical (relevant), medical_research (relevant); Hobgoblin: genetic (relevant), medical (relevant), medical_research (central); Ep S2E5 "School of Hard Knocks": genetic (relevant), medical_research (central); Ep S2E18 "Cloak and Dagger": medical_research (relevant); Synthetic symbiote and Dark Goblin: genetic (central), medical (relevant), medical_research (relevant)
    - settled storylines (units): Jackal's spider army (arc: tt7082912, tt7275002, tt7275008, tt7772376, tt7772378, tt7866166, tt7866168, tt7866174, tt7866178, tt7866180); Rhino (arc: tt7274994, tt7274992, tt7772376, tt8539594, tt12810280); Ep S1E11 "Halloween Moon" (episode: tt7287124); Lizard (arc: tt7772374, tt12935760); Hobgoblin (arc: tt7866182, tt7866184); Ep S2E5 "School of Hard Knocks" (episode: tt8592028); Ep S2E18 "Cloak and Dagger" (episode: tt11000944); Synthetic symbiote and Dark Goblin (arc: tt12128334, tt12360828, tt12810280, tt12935760)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b34-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b34-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
