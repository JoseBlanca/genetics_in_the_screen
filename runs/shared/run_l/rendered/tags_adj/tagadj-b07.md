You are tags adjudicator tagadj-b07 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt5950044 — Superman — dossier `runs/shared/run_l/dossiers/tt5950044.md`; enrichment `runs/shared/run_l/dossiers/tt5950044.enrichment.md`; facts `runs/shared/run_l/facts/facts-b14-c1/tt5950044.facts.json`; tagger `runs/shared/run_l/tags/tags-b07-c1/tt5950044.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `dna_identification`: tagger no, rule yes (basis: action 6 LX use{molecular_test; identity} → UL | acquire; action 12 MT discover{molecular_test; identity} → SU,KW | identify,protect)
- tt6135682 — Marvel's Spider-Man — dossier `runs/shared/run_l/dossiers/tt6135682.md`; enrichment `runs/shared/run_l/dossiers/tt6135682.enrichment.md`; facts `runs/shared/run_l/facts/facts-b34-c1/tt6135682.facts.json`; tagger `runs/shared/run_l/tags/tags-b26-c1/tt6135682.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 77 RA+GR use{molecular_test,not_stated; ability} → HE,SD | weapon,enhance,know; action 99 AN+GW+MI+PP modify{biologic,molecular_test; ability,appearance} → BO | heal)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 21 KR confine{none; ability} → PP,MI | spectacle,acquire (by_heredity); action 58 JA confine{none; ability} → MI,PP | contain (by_heredity))
- tt6156584 — Snowpiercer — dossier `runs/shared/run_l/dossiers/tt6156584.md`; enrichment `runs/shared/run_l/dossiers/tt6156584.enrichment.md`; facts `runs/shared/run_l/facts/facts-b35-c1/tt6156584.facts.json`; tagger `runs/shared/run_l/tags/tags-b27-c1/tt6156584.tags.json`
    - `donor_conception`: tagger yes, rule no (basis: no assisted reproduction with a third-party donor)
    - `animal_experimentation`: tagger no, rule yes (basis: action 8 not_stated use{not_applicable; none} → LB | know: subject LB, consent no_one, harmed)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime [{'field': 'genetic', 'value': 'clandestine'}, {'field': 'reproductive', 'value': 'normalised'}, {'field': 'medical', 'value': 'normalised'}, {'field': 'medical_research', 'value': 'clandestine'}, {'field': 'mind_not_stated', 'value': 'normalised'}]; access [{'field': 'genetic', 'value': 'imposed'}, {'field': 'reproductive', 'value': 'not_stated'}, {'field': 'medical', 'value': 'universal'}, {'field': 'medical_research', 'value': 'imposed'}, {'field': 'mind_not_stated', 'value': 'not_stated'}])
- tt6462750 — Glass Garden — dossier `runs/shared/run_l/dossiers/tt6462750.md`; enrichment `runs/shared/run_l/dossiers/tt6462750.enrichment.md`; facts `runs/shared/run_l/facts/facts-b15-c1/tt6462750.facts.json`; tagger `runs/shared/run_l/tags/tags-b08-c1/tt6462750.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `hereditary_disease`: tagger no, rule yes (basis: participant JH genetic_status disease_variant)
    - `gene_therapy`: tagger no, rule yes (basis: action 8 JY care{biologic; ability} → JU | heal,prove)
    - `human_experimentation`: tagger no, rule yes (basis: action 8 JY care{biologic; ability} → JU | heal,prove: subject JU, consent not_stated; action 9 JY modify{biologic,unexplained; ability,appearance} → JY | not_stated: subject JY, consent not_stated)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 JY use{biologic; ability} → ZF | know: subject ZF, consent no_one, harmed)
- tt6522668 — Diamantino — dossier `runs/shared/run_l/dossiers/tt6522668.md`; enrichment `runs/shared/run_l/dossiers/tt6522668.enrichment.md`; facts `runs/shared/run_l/facts/facts-b15-c1/tt6522668.facts.json`; tagger `runs/shared/run_l/tags/tags-b08-c1/tt6522668.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 3 LA use{molecular_test; ability} → DI | know,replicate)
- tt6855372 — Unit 42 "Connectée" — dossier `runs/shared/run_l/dossiers/tt6855372.md`; enrichment `runs/shared/run_l/dossiers/tt6855372.enrichment.md`; facts `runs/shared/run_l/facts/facts-b15-c1/tt6855372.facts.json`; tagger `runs/shared/run_l/tags/tags-b08-c1/tt6855372.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `genetic_engineering`: tagger no, rule yes (basis: action 2 FA discover{engineering; disease} → KG | know,heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 7 BB use{not_applicable; none} → TP | know,heal: subject TP, consent not_stated; action 9 BO+FA care{not_applicable; none} → SA | heal,know,prove: subject SA, consent agreed, harmed)
- tt7400998 — LX 2048 — dossier `runs/shared/run_l/dossiers/tt7400998.md`; enrichment `runs/shared/run_l/dossiers/tt7400998.enrichment.md`; facts `runs/shared/run_l/facts/facts-b15-c1/tt7400998.facts.json`; tagger `runs/shared/run_l/tags/tags-b08-c1/tt7400998.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 8 RH care{cloning; disease} → AB | heal)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `human_experimentation`: tagger no, rule yes (basis: action 17 ST use{not_applicable; none} → MA | know: subject MA, consent not_stated)
- tt7638994 — Corporate Prey — dossier `runs/shared/run_l/dossiers/tt7638994.md`; enrichment `runs/shared/run_l/dossiers/tt7638994.enrichment.md`; facts `runs/shared/run_l/facts/facts-b15-c1/tt7638994.facts.json`; tagger `runs/shared/run_l/tags/tags-b08-c1/tt7638994.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt7904182 — Jurassic Thunder — dossier `runs/shared/run_l/dossiers/tt7904182.md`; enrichment `runs/shared/run_l/dossiers/tt7904182.enrichment.md`; facts `runs/shared/run_l/facts/facts-b16-c1/tt7904182.facts.json`; tagger `runs/shared/run_l/tags/tags-b08-c1/tt7904182.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt8198494 — Archie's Weird Mysteries "Monster in the Night" — dossier `runs/shared/run_l/dossiers/tt8198494.md`; enrichment `runs/shared/run_l/dossiers/tt8198494.enrichment.md`; facts `runs/shared/run_l/facts/facts-b16-c1/tt8198494.facts.json`; tagger `runs/shared/run_l/tags/tags-b08-c1/tt8198494.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 1 ZC modify{mutagenesis; appearance,ability} → ST,AR | acquire,know: subject ST, consent unaware, harmed; action 1 ZC modify{mutagenesis; appearance,ability} → ST,AR | acquire,know: subject AR, consent unaware, harmed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_l/tags_adj/tagadj-b07/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_l/tags_adj/tagadj-b07/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
