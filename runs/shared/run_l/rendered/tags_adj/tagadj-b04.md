You are tags adjudicator tagadj-b04 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt1496025 — Underworld: Awakening — dossier `runs/shared/run_l/dossiers/tt1496025.md`; enrichment `runs/shared/run_l/dossiers/tt1496025.enrichment.md`; facts `runs/shared/run_l/facts/facts-b07-c1/tt1496025.facts.json`; tagger `runs/shared/run_l/tags/tags-b04-c1/tt1496025.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime [{'field': 'genetic', 'value': 'clandestine'}, {'field': 'medical_research', 'value': 'clandestine'}]; access [{'field': 'genetic', 'value': 'not_applicable'}, {'field': 'medical_research', 'value': 'not_applicable'}])
- tt1516009 — Alleged — dossier `runs/shared/run_l/dossiers/tt1516009.md`; enrichment `runs/shared/run_l/dossiers/tt1516009.enrichment.md`; facts `runs/shared/run_l/facts/facts-b08-c1/tt1516009.facts.json`; tagger `runs/shared/run_l/tags/tags-b04-c1/tt1516009.tags.json`
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: disability_health))
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `dystopia`: tagger no, rule yes (basis: time past; regime normalised, access imposed (genetic); time past; regime normalised, access imposed (medical); time past; regime normalised, access imposed (mind_not_stated))
    - `based_on_true_story`: tagger yes, rule no (basis: based_on_real_events real_setting)
- tt15745084 — V for Vengeance — dossier `runs/shared/run_l/dossiers/tt15745084.md`; enrichment `runs/shared/run_l/dossiers/tt15745084.enrichment.md`; facts `runs/shared/run_l/facts/facts-b08-c1/tt15745084.facts.json`; tagger `runs/shared/run_l/tags/tags-b04-c1/tt15745084.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 9 KA discover{molecular_test; ability} → KB,EM | know)
    - `gene_therapy`: tagger no, rule yes (basis: action 12 TA care{biologic; disease} → TA | heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 11 KA use{not_applicable; none} → KR,BE | know: subject BE, consent agreed, harmed)
- tt1640751 — American Dad! "Son of Stan" — dossier `runs/shared/run_l/dossiers/tt1640751.md`; enrichment `runs/shared/run_l/dossiers/tt1640751.enrichment.md`; facts `runs/shared/run_l/facts/facts-b08-c1/tt1640751.facts.json`; tagger `runs/shared/run_l/tags/tags-b04-c1/tt1640751.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `nature_nurture`: tagger yes, rule no (basis: no AC-H1 entry setting two forces against each other)
- tt1644808 — Midsomer Murders "Master Class" — dossier `runs/shared/run_l/dossiers/tt1644808.md`; enrichment `runs/shared/run_l/dossiers/tt1644808.enrichment.md`; facts `runs/shared/run_l/facts/facts-b08-c1/tt1644808.facts.json`; tagger `runs/shared/run_l/tags/tags-b04-c1/tt1644808.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is musical talent in the genes?')
- tt1697793 — Outcasts — dossier `runs/shared/run_l/dossiers/tt1697793.md`; enrichment `runs/shared/run_l/dossiers/tt1697793.enrichment.md`; facts `runs/shared/run_l/facts/facts-b28-c1/tt1697793.facts.json`; tagger `runs/shared/run_l/tags/tags-b20-c1/tt1697793.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `hereditary_disease`: tagger no, rule yes (basis: action 13 TA damage{none; disease} → AC | contain,protect)
    - `predictive_testing`: tagger no, rule yes (basis: action 26 TA discover{molecular_test; fertility} → KR,BB | know)
    - `dna_identification`: tagger no, rule yes (basis: action 59 ST discover{molecular_test; identity,whole_genome} → KH,HF,TI | know,protect)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt1740299 — The Man in the High Castle — dossier `runs/shared/run_l/dossiers/tt1740299.md`; enrichment `runs/shared/run_l/dossiers/tt1740299.enrichment.md`; facts `runs/shared/run_l/facts/facts-b29-c1/tt1740299.facts.json`; tagger `runs/shared/run_l/tags/tags-b21-c1/tt1740299.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether a hereditary defect settles what a person is'; AC-H1 'whether being bred in Lebensborn makes Joe and the others an elite with a destiny')
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: disability_health, race_ethnicity))
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt1772984 — My Best Bodyguard — dossier `runs/shared/run_l/dossiers/tt1772984.md`; enrichment `runs/shared/run_l/dossiers/tt1772984.enrichment.md`; facts `runs/shared/run_l/facts/facts-b09-c1/tt1772984.facts.json`; tagger `runs/shared/run_l/tags/tags-b05-c1/tt1772984.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 11 SS discover{molecular_test; origin,disease} → HV,KH | know,contain)
    - `predictive_testing`: tagger no, rule yes (basis: action 11 SS discover{molecular_test; origin,disease} → HV,KH | know,contain)
- tt1779872 — Aidan 5 — dossier `runs/shared/run_l/dossiers/tt1779872.md`; enrichment `runs/shared/run_l/dossiers/tt1779872.enrichment.md`; facts `runs/shared/run_l/facts/facts-b30-c1/tt1779872.facts.json`; tagger `runs/shared/run_l/tags/tags-b22-c1/tt1779872.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 4 IN modify{engineering; identity} → FC | contain,preserve)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Riley, created for a brothel, makes herself a detective')
- tt1856101 — Blade Runner 2049 — dossier `runs/shared/run_l/dossiers/tt1856101.md`; enrichment `runs/shared/run_l/dossiers/tt1856101.enrichment.md`; facts `runs/shared/run_l/facts/facts-b09-c1/tt1856101.facts.json`; tagger `runs/shared/run_l/tags/tags-b05-c1/tt1856101.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether being born or what he chooses makes K someone')

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_l/tags_adj/tagadj-b04/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_l/tags_adj/tagadj-b04/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
