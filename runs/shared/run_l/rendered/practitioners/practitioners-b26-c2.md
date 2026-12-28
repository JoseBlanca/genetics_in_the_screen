You are practitioner coder practitioners-b26-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt13159924 — Gen V — dossier `runs/shared/run_l/dossiers/tt13159924.md`; enrichment `runs/shared/run_l/dossiers/tt13159924.enrichment.md`
    JR (Janet Riordan, Sam's mother; lay; fields: genetic; units: The Woods and its virus)
    BR (Richard Brinkerhoff; scientist; fields: medical_research; units: The Woods and its virus)
    CA (Dr. Edison Cardosa; scientist, clinician; fields: genetic, medical_research; units: The Woods and its virus)
    SH (Indira Shetty; scientist, clinician, authority; fields: genetic, medical_research, psychological; units: The Woods and its virus, Shetty, Marie and Cate)
    VN (Victoria Neuman; authority; fields: genetic; units: The Woods and its virus)
    NE (the neurologist; clinician; fields: medical; units: Polarity and Andre)
    GO (Thomas Godolkin, also as Dean Cipher and Dr. Gold; scientist, clinician, authority; fields: genetic, reproductive, medical_research; units: Polarity and Andre, Project Odessa)
    - fields: The Woods and its virus: genetic (central), medical (mention), medical_research (central), psychiatric (mention); Shetty, Marie and Cate: psychological (central); Polarity and Andre: medical (relevant), medical_research (mention); Project Odessa: genetic (central), reproductive (relevant), medical_research (central)
    - settled storylines (units): The Woods and its virus (arc: tt13186092, tt28485900, tt28485898, tt28485903, tt28485904, tt28485906, tt28485908, tt28485909); Shetty, Marie and Cate (arc: tt28485900, tt28485904, tt28485906, tt28485908, tt28485909); Polarity and Andre (arc: tt28485908, tt28485909, tt29571844, tt37156972, tt37157011, tt37157061); Project Odessa (arc: tt29550655, tt29571844, tt37138961, tt37156972, tt37157011, tt37157061, tt37157097)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b26-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b26-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
