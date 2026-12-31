You are tags adjudicator tagadj-b08 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt4276624 — Krypton — dossier `works/dossiers/tt4276624.md`; enrichment `works/dossiers/tt4276624.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b30-c1/tt4276624.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b22-c1/tt4276624.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `hereditary_disease`: tagger no, rule yes (basis: action 19 OR discover{molecular_test; disease,behaviour,ability,lifespan,sex} → SE,NY,KF | not_applicable; action 20 OR reveal{molecular_test; disease,behaviour,ability,lifespan,sex} → SE,NY,KF | not_applicable)
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: class))
    - `evolution`: tagger no, rule yes (basis: action 2 WE+VZ use{engineering,evolution; ability} → DX | weapon,protect,know; action 4 WE+VZ use{engineering,evolution; ability} → DX | weapon,protect; action 5 WE+VZ modify{engineering,evolution; ability,lifespan,appearance} → DX | weapon,enhance)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt4520364 — Morgan — dossier `works/dossiers/tt4520364.md`; enrichment `works/dossiers/tt4520364.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b14-c1/tt4520364.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b07-c1/tt4520364.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt4575932 — Fire in the Hole — dossier `works/dossiers/tt4575932.md`; enrichment `works/dossiers/tt4575932.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b13-c1/tt4575932.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b07-c1/tt4575932.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 3 BA use{biologic; disease} → BA | know,heal: subject BA, consent agreed, harmed)
- tt4935110 — Collective Invention — dossier `works/dossiers/tt4935110.md`; enrichment `works/dossiers/tt4935110.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b13-c1/tt4935110.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b07-c1/tt4935110.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 11 PU reject{none; whole_genome} → GU | punish (by_heredity); context social_axis minority_allegory)
- tt5311542 — Never Look Away — dossier `works/dossiers/tt5311542.md`; enrichment `works/dossiers/tt5311542.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b15-c1/tt5311542.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b08-c1/tt5311542.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether heredity decides a person's worth and line: the painter judged of bad stock thrives')
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: disability_health))
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed)
- tt5515212 — Big Hero 6: The Series — dossier `works/dossiers/tt5515212.md`; enrichment `works/dossiers/tt5515212.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b28-c1/tt5515212.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b20-c1/tt5515212.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is Di bound by the purpose she was created for, or could she choose otherwise?')
    - `hereditary_disease`: tagger no, rule yes (basis: action 13 KA modify{engineering,biologic; disease,appearance} → KN | heal)
    - `dna_identification`: tagger no, rule yes (basis: action 8 BX discover{molecular_test; ancestry} → TX,KN | identify; action 35 BX discover{molecular_test; identity,origin} → TK,DI,LI | identify)
- tt6162158 — Jungle Emperor: The Brave Can Change the Future — dossier `works/dossiers/tt6162158.md`; enrichment `works/dossiers/tt6162158.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b11-c1/tt6162158.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b06-c1/tt6162158.tags.json`
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe VI (the laboratory's virus): action 12 VI damage{biologic; disease} → JA | not_applicable)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt6290584 — My Zoe — dossier `works/dossiers/tt6290584.md`; enrichment `works/dossiers/tt6290584.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b15-c1/tt6290584.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b08-c1/tt6290584.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 TF create{cloning; whole_genome,disease} → DG,OD | replicate; participant DG genetic_status disease_variant)
    - `donor_conception`: tagger no, rule yes (basis: action 9 TF+AN create{cloning,assisted_reproduction; whole_genome} → EB,ZO,IS,DW | replicate,reproduce (third-party source ZO); action 9 TF+AN create{cloning,assisted_reproduction; whole_genome} → EB,ZO,IS,DW | replicate,reproduce (third-party source IS); action 9 TF+AN create{cloning,assisted_reproduction; whole_genome} → EB,ZO,IS,DW | replicate,reproduce (third-party source DW))
    - `dna_identification`: tagger no, rule yes (basis: action 6 TF discover{molecular_test; ancestry} → ZO,KC | identify)
    - `human_experimentation`: tagger no, rule yes (basis: action 9 TF+AN create{cloning,assisted_reproduction; whole_genome} → EB,ZO,IS,DW | replicate,reproduce: subject ZO, consent no_one; action 9 TF+AN create{cloning,assisted_reproduction; whole_genome} → EB,ZO,IS,DW | replicate,reproduce: subject DW, consent not_stated; action 14 TF use{cloning,assisted_reproduction; whole_genome} → IS,EB | replicate,reproduce,know: subject EB, consent no_one, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 TF create{cloning; whole_genome,disease} → DG,OD | replicate: subject OD, consent no_one)
- tt6917250 — Duel — dossier `works/dossiers/tt6917250.md`; enrichment `works/dossiers/tt6917250.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b29-c1/tt6917250.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b21-c1/tt6917250.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 14 SY+SA create{cloning,engineering,assisted_reproduction; whole_genome,disease} → FC,HJ,SU | replicate,shape_heredity; action 15 AJ prevent{none; disease,whole_genome} → FC,SU | shape_heredity)
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 HY create{cloning; whole_genome,disease,lifespan} → SJ,SH,LY,KH | material,know; action 9 PS+SA use{none; disease,lifespan} → SH | know,material; action 14 SY+SA create{cloning,engineering,assisted_reproduction; whole_genome,disease} → FC,HJ,SU | replicate,shape_heredity; action 15 AJ prevent{none; disease,whole_genome} → FC,SU | shape_heredity; action 43 CJ halt{cloning; whole_genome,disease} → CP,SA,SE,SY | punish)
    - `donor_conception`: tagger no, rule yes (basis: action 14 SY+SA create{cloning,engineering,assisted_reproduction; whole_genome,disease} → FC,HJ,SU | replicate,shape_heredity (third-party source HJ))
- tt6931938 — Jenny — dossier `works/dossiers/tt6931938.md`; enrichment `works/dossiers/tt6931938.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b14-c1/tt6931938.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b07-c1/tt6931938.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 BO discover{molecular_test; disease,origin} → NV,KP | identify)
    - `predictive_testing`: tagger no, rule yes (basis: action 5 BO discover{molecular_test; disease,origin} → NV,KP | identify)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch4/main/tags_adj/tagadj-b08/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch4/main/tags_adj/tagadj-b08/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
