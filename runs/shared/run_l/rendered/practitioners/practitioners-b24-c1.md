You are practitioner coder practitioners-b24-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt1190634 — The Boys — dossier `runs/shared/run_l/dossiers/tt1190634.md`; enrichment `runs/shared/run_l/dossiers/tt1190634.enrichment.md`
    FV (Frederick Vought; scientist, clinician, authority; fields: genetic, medical_research; units: Compound V, V1)
    ED (Stan Edgar; authority; fields: genetic, medical_research; units: Compound V, Homelander's making, Temp V)
    HO (Homelander; operative; fields: genetic, medical_research; units: Compound V, V1)
    VG (Jonah Vogelbaum; scientist, clinician, authority; fields: genetic, reproductive, medical_research; units: Compound V, Homelander's making, Ryan)
    SB (Soldier Boy; operative; fields: genetic; units: V1)
    SF (Stormfront; authority, operative; fields: genetic, medical_research; units: Compound V)
    BO (Bombsight; operative; fields: genetic; units: V1)
    AN (Annie January (Starlight); operative; fields: genetic; units: Taking powers away)
    KI (Kimiko Miyashiro; operative; fields: genetic; units: Taking powers away)
    BU (Billy Butcher; operative; fields: genetic, medical_research; units: Ryan, Temp V, Taking powers away, Virus)
    HU (Hughie Campbell; investigator; fields: genetic; units: Temp V)
    FR (Frenchie; scientist, operative; fields: genetic, medical_research; units: Compound V, Taking powers away, Virus, V1)
    AT (A-Train; operative; fields: genetic; units: Compound V)
    AD (A-Train's doctor; clinician; fields: medical; units: A-Train's heart)
    LA (Lamplighter; operative; fields: genetic, medical_research; units: Compound V)
    CB (Dr. Carlton; clinician, scientist; fields: genetic, medical_research; units: Compound V)
    NE (Victoria Neuman; authority; fields: genetic, medical_research; units: Ep 3.4 "Glorious Five Year Plan" (Neuman injects Zoe), Virus)
    BF (Barbara Findley; scientist, authority; fields: genetic, medical_research, psychological; units: Homelander's making)
    PK (Dr. Park; scientist; fields: genetic; units: Ryan)
    BD (Butcher's doctor; clinician; fields: none; units: Temp V)
    CA (Edison Cardosa; scientist; fields: genetic, medical_research; units: Virus)
    SA (Sameer Shah; scientist; fields: genetic, medical_research; units: Virus)
    HE (Henry, Sameer's assistant; scientist; fields: genetic, medical_research; units: Virus)
    SS (Sister Sage; scientist, authority; fields: genetic, medical_research; units: Taking powers away, V1)
    DA (Daphne, Hughie's mother; lay; fields: genetic; units: Hughie's father)
    - fields: Compound V: genetic (central), medical_research (central), psychiatric (mention); Homelander's making: genetic (central), reproductive (relevant), medical_research (relevant), psychological (relevant); Ryan: genetic (central), medical (mention), medical_research (mention); Temp V: genetic (central), medical (mention), medical_research (central); Virus: genetic (central), medical (mention), medical_research (central); V1: genetic (central), medical_research (central); Ep 3.4 "Glorious Five Year Plan" (Neuman injects Zoe): genetic (relevant); Taking powers away: genetic (relevant), medical (mention), medical_research (central); Hughie's father: genetic (relevant), medical (central); A-Train's heart: genetic (mention), medical (relevant)
    - settled storylines (units): Compound V (arc: tt8100950, tt8100952, tt8100954, tt8100956, tt8100958, tt10666364, tt11783338, tt11748808, tt11997262, tt11997264, tt12187284, tt12312450); Homelander's making (arc: tt8100956, tt11997264, tt13609680, tt14246406, tt14268898, tt28429721); Ryan (arc: tt8100956, tt8100958, tt11783338, tt11748808, tt11997264, tt12187284, tt12312450, tt14268898, tt21027866, tt28429719, tt27507018, tt28429723, tt26660301, tt33023420, tt33023431, tt33023494); Temp V (arc: tt12312450, tt13609680, tt14048850, tt14075350, tt14246406, tt14268898, tt21027866, tt28429719, tt28429721, tt28429722, tt28429723, tt26660301); Ep 3.4 "Glorious Five Year Plan" (Neuman injects Zoe) (episode: tt14048850); Taking powers away (arc: tt14048850, tt14075350, tt14246406, tt14268898, tt33023447, tt33023477, tt33023489, tt33023494); Virus (arc: tt21027866, tt27507018, tt28429722, tt28429723, tt26660301, tt33023407, tt33023420, tt33023431, tt33023477, tt33023494); V1 (arc: tt33023420, tt33023431, tt33023447, tt33023477, tt33023494); Hughie's father (arc: tt21027866, tt28429719, tt28429721, tt27507018); A-Train's heart (arc: tt8100956, tt8100958, tt11748808, tt14246406, tt14268898)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b24-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b24-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
