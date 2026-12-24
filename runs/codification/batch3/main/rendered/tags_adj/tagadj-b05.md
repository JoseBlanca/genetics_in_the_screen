You are tags adjudicator tagadj-b05 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0950753 — The Last Man — dossier `works/dossiers/tt0950753.md`; enrichment `works/dossiers/tt0950753.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b10-c1/tt0950753.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b05-c1/tt0950753.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 6 IS damage{none; disease} → DS,LI | contain; action 7 LI+RA damage{none; disease} → DS | contain; action 10 LI create{selection; disease} → HG,FW | reproduce,preserve; action 11 LI damage{none; disease,fertility} → FW,HM | not_stated; participant DS genetic_status disease_variant; participant FW genetic_status disease_variant)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt0963194 — Repo! The Genetic Opera — dossier `works/dossiers/tt0963194.md`; enrichment `works/dossiers/tt0963194.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b10-c1/tt0963194.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b05-c1/tt0963194.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 6 RO reject{none; behaviour} → LA | preserve (by_heredity); social_axis: disability_health)
- tt0965394 — Sanctuary — dossier `works/dossiers/tt0965394.md`; enrichment `works/dossiers/tt0965394.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b25-c1/tt0965394.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b17-c1/tt0965394.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 9 MI6 modify{engineering; disease,whole_genome} → HYB,KEN | shape_heredity; action 110 AFI reject{none; ancestry} → TES | shape_heredity)
    - `hereditary_disease`: tagger no, rule yes (basis: action 9 MI6 modify{engineering; disease,whole_genome} → HYB,KEN | shape_heredity; action 10 MAG halt{engineering; disease,whole_genome} → PRM,MI6 | protect; action 19 MAL use{none; disease} → FOL,AAR | labour,acquire,control; action 31 MAG discover{molecular_test; disease} → KFO,MAL | know; action 56 CAB+CDO free{biologic; disease,behaviour} → ABN,HUM | weapon,know,control)
    - `predictive_testing`: tagger no, rule yes (basis: action 31 MAG discover{molecular_test; disease} → KFO,MAL | know; action 83 MAG discover{molecular_test; whole_genome,ability} → KTV,LAU | know,heal; action 127 TES+MAG discover{molecular_test; ability,origin,whole_genome} → KHE | know,protect)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `animal_experimentation`: tagger no, rule yes (basis: action 123 MAG+DEC modify{biologic; whole_genome,identity} → ABB,CRE | heal: subject CRE, consent not_stated, harmed)
- tt0979137 — Lycoris — dossier `works/dossiers/tt0979137.md`; enrichment `works/dossiers/tt0979137.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b09-c1/tt0979137.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b05-c1/tt0979137.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt1002863 — Now I Know, Don't Be Scared — dossier `works/dossiers/tt1002863.md`; enrichment `works/dossiers/tt1002863.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b10-c1/tt1002863.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b05-c1/tt1002863.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 4 CO discover{inference; disease} → KH,SU,MK | know,protect)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 2 TN reject{none; behaviour} → MK | not_stated (by_heredity))
- tt10207090 — Pandora — dossier `works/dossiers/tt10207090.md`; enrichment `works/dossiers/tt10207090.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b30-c1/tt10207090.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b22-c1/tt10207090.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 32 not_stated halt{engineering; disease} → OP,PX | contain)
    - `donor_conception`: tagger no, rule yes (basis: action 59 ZZ create{cloning,engineering,assisted_reproduction; ability,behaviour,whole_genome} → BL,JX | replicate,protect (third-party source JX))
- tt10483250 — Astra Lost in Space — dossier `works/dossiers/tt10483250.md`; enrichment `works/dossiers/tt10483250.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b31-c1/tt10483250.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b23-c1/tt10483250.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 2 QM+OR create{cloning; sex,whole_genome} → LE,GE | spare_parts,enhance)
- tt1071203 — Reflections — dossier `works/dossiers/tt1071203.md`; enrichment `works/dossiers/tt1071203.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b10-c1/tt1071203.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b05-c1/tt1071203.tags.json`
    - `cloning`: tagger no, rule yes (basis: action 1 CN create{assisted_reproduction,cloning; whole_genome,fertility} → RL,MS,IL | reproduce; action 13 RL halt{assisted_reproduction,cloning; whole_genome,fertility} → BK,CN | relieve)
    - `hereditary_disease`: tagger no, rule yes (basis: action 8 TB+EL+PB use{molecular_test,inference; behaviour,appearance,disease} → MS | identify,know)
    - `predictive_testing`: tagger no, rule yes (basis: action 8 TB+EL+PB use{molecular_test,inference; behaviour,appearance,disease} → MS | identify,know)
    - `human_experimentation`: tagger no, rule yes (basis: action 8 TB+EL+PB use{molecular_test,inference; behaviour,appearance,disease} → MS | identify,know: subject MS, consent agreed, harmed)
- tt11535228 — Emergency Declaration — dossier `works/dossiers/tt11535228.md`; enrichment `works/dossiers/tt11535228.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b16-c1/tt11535228.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b08-c1/tt11535228.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 6 JS use{biologic; disease} → RT,CO | know,weapon: subject CO, consent not_stated, harmed; action 18 IH use{biologic; disease} → IH,VX | know,prove: subject IH, consent agreed, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 6 JS use{biologic; disease} → RT,CO | know,weapon: subject RT, consent no_one, harmed)
- tt1287178 — Two Many Georges — dossier `works/dossiers/tt1287178.md`; enrichment `works/dossiers/tt1287178.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b05-c1/tt1287178.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b03-c1/tt1287178.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 OR create{cloning,engineering; whole_genome,ability,behaviour} → DG,GE | replicate,enhance,labour: subject GE, consent agreed, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 1 OR create{cloning,engineering; whole_genome,intelligence} → CC,CH | replicate,enhance,know: subject CH, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch3/main/tags_adj/tagadj-b05/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch3/main/tags_adj/tagadj-b05/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
