You are tags adjudicator tagadj-b04 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_i/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt11006566 — Toxica — dossier `runs/shared/run_i/dossiers/tt11006566.md`; enrichment `runs/shared/run_i/dossiers/tt11006566.enrichment.md`; facts `runs/shared/run_i/facts/facts-b12-c1/tt11006566.facts.json`; tagger `runs/shared/run_i/tags/tags-b06-c1/tt11006566.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 4 SE transmit{natural_reproduction; disease} → ES | not_applicable; action 11 AU use{not_stated; disease} → ES | material,heal; participant ES genetic_status disease_variant)
    - `human_experimentation`: tagger no, rule yes (basis: action 18 SE care{biologic; not_stated} → AU | heal: subject AU, consent not_stated)
- tt1181919 — 20th Century Boys 3: Redemption — dossier `runs/shared/run_i/dossiers/tt1181919.md`; enrichment `runs/shared/run_i/dossiers/tt1181919.enrichment.md`; facts `runs/shared/run_i/facts/facts-b12-c1/tt1181919.facts.json`; tagger `runs/shared/run_i/tags/tags-b06-c1/tt1181919.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether Kanna is the devil's child or Kenji's')
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime [{'field': 'genetic', 'value': 'clandestine'}, {'field': 'medical', 'value': 'normalised'}, {'field': 'medical_research', 'value': 'clandestine'}]; access [{'field': 'genetic', 'value': 'not_applicable'}, {'field': 'medical', 'value': 'unequal'}, {'field': 'medical_research', 'value': 'not_applicable'}])
- tt1281841 — Hare Ram — dossier `runs/shared/run_i/dossiers/tt1281841.md`; enrichment `runs/shared/run_i/dossiers/tt1281841.enrichment.md`; facts `runs/shared/run_i/facts/facts-b13-c1/tt1281841.facts.json`; tagger `runs/shared/run_i/tags/tags-b07-c1/tt1281841.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is Ram what his brain made him, or what love and company make of him?')
- tt1363468 — Zenith — dossier `runs/shared/run_i/dossiers/tt1363468.md`; enrichment `runs/shared/run_i/dossiers/tt1363468.enrichment.md`; facts `runs/shared/run_i/facts/facts-b14-c1/tt1363468.facts.json`; tagger `runs/shared/run_i/tags/tags-b07-c1/tt1363468.tags.json`
    - `cloning`: tagger no, rule yes (basis: action 4 DR care{cloning,engineering; disease} → ED | heal,know; action 5 DR reveal{cloning,engineering; origin} → ED,KN | inform)
    - `hereditary_disease`: tagger no, rule yes (basis: action 4 DR care{cloning,engineering; disease} → ED | heal,know)
    - `human_experimentation`: tagger no, rule yes (basis: action 4 DR care{cloning,engineering; disease} → ED | heal,know: subject ED, consent agreed, harmed)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime [{'field': 'genetic', 'value': 'normalised'}, {'field': 'medical', 'value': 'normalised'}, {'field': 'medical_research', 'value': 'exceptional'}]; access [{'field': 'genetic', 'value': 'universal'}, {'field': 'medical', 'value': 'unequal'}, {'field': 'medical_research', 'value': 'not_applicable'}])
- tt15574988 — Harlem's Renaissance Man — dossier `runs/shared/run_i/dossiers/tt15574988.md`; enrichment `runs/shared/run_i/dossiers/tt15574988.enrichment.md`; facts `runs/shared/run_i/facts/facts-b14-c1/tt15574988.facts.json`; tagger `runs/shared/run_i/tags/tags-b07-c1/tt15574988.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 6 CY care{not_applicable; none} → CY | heal,know: subject CY, consent not_applicable; action 11 AN use{not_applicable; none} → ML | know: subject ML, consent not_stated, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 AN+WE use{not_applicable; none} → RT | know: subject RT, consent no_one, harmed)
- tt1698097 — There's Only One Way to Try a Case — dossier `runs/shared/run_i/dossiers/tt1698097.md`; enrichment `runs/shared/run_i/dossiers/tt1698097.enrichment.md`; facts `runs/shared/run_i/facts/facts-b15-c1/tt1698097.facts.json`; tagger `runs/shared/run_i/tags/tags-b08-c1/tt1698097.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 1 DC use{not_applicable; none} → TS | know: subject TS, consent not_stated, harmed)
- tt1757769 — Painless — dossier `runs/shared/run_i/dossiers/tt1757769.md`; enrichment `runs/shared/run_i/dossiers/tt1757769.enrichment.md`; facts `runs/shared/run_i/facts/facts-b16-c1/tt1757769.facts.json`; tagger `runs/shared/run_i/tags/tags-b08-c1/tt1757769.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (medical))
- tt1798181 — Enemy at the Dead End — dossier `runs/shared/run_i/dossiers/tt1798181.md`; enrichment `runs/shared/run_i/dossiers/tt1798181.enrichment.md`; facts `runs/shared/run_i/facts/facts-b16-c1/tt1798181.facts.json`; tagger `runs/shared/run_i/tags/tags-b08-c1/tt1798181.tags.json`
    - `dna_identification`: tagger yes, rule no (basis: no molecular test of identity, ancestry or kinship)
- tt18988202 — El Justiciero — dossier `runs/shared/run_i/dossiers/tt18988202.md`; enrichment `runs/shared/run_i/dossiers/tt18988202.enrichment.md`; facts `runs/shared/run_i/facts/facts-b16-c1/tt18988202.facts.json`; tagger `runs/shared/run_i/tags/tags-b08-c1/tt18988202.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `genetic_discrimination`: tagger no, rule yes (basis: action 7 BK reject{none; disease} → LU | protect (by_heredity); social_axis: disability_health)
- tt28526239 — Spark: L.I.F.E. — dossier `runs/shared/run_i/dossiers/tt28526239.md`; enrichment `runs/shared/run_i/dossiers/tt28526239.enrichment.md`; facts `runs/shared/run_i/facts/facts-b17-c1/tt28526239.facts.json`; tagger `runs/shared/run_i/tags/tags-b09-c1/tt28526239.tags.json`
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_i/tags_adj/tagadj-b04/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_i/tags_adj/tagadj-b04/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
