You are practitioner coder practitioners-b27-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt13715982 — Made in Oslo — dossier `runs/shared/run_l/dossiers/tt13715982.md`; enrichment `runs/shared/run_l/dossiers/tt13715982.enrichment.md`
    EL (Elin Merete Moe; clinician, authority; fields: genetic, reproductive; units: Elin's secret IVF, The refused couple, The couple with no sperm, The sibling donor)
    BJ (Bjørn Oscarsson; lay; fields: genetic, reproductive; units: The sibling donor)
    CC (Carl Christian Larsen (CC); clinician, authority; fields: genetic, reproductive; units: Elin's secret IVF, The refused couple, The sibling donor)
    TE (Teresa; clinician; fields: reproductive; units: Elin's secret IVF)
    LI (Lilly; clinician; fields: reproductive; units: Elin's secret IVF, The sibling donor)
    MK (Maiken; clinician; fields: reproductive; units: Elin's secret IVF)
    RE (Renate; lay; fields: genetic, reproductive; units: The sibling donor)
    FD (the couple's family doctor; clinician; fields: none; units: The refused couple)
    EI (Einar, the taxi driver; lay; fields: reproductive; units: The couple with no sperm)
    WI (Einar's wife; lay; fields: reproductive; units: The couple with no sperm)
    RB (Rasmus Bratsberg; clinician; fields: medical; units: The sibling donor)
    TH (Terry Heist; clinician; fields: genetic, reproductive; units: The sibling donor)
    - fields: Elin's secret IVF: reproductive (central), medical (mention); The refused couple: reproductive (central); The couple with no sperm: reproductive (central); The sibling donor: genetic (central), reproductive (central), medical (relevant)
    - settled storylines (units): Elin's secret IVF (arc: tt13721118, tt13721716, tt13721722, tt13721728); The refused couple (episode: tt13721728); The couple with no sperm (episode: tt13721730); The sibling donor (arc: tt13721730, tt13721734, tt13721736, tt13721738)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b27-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b27-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
