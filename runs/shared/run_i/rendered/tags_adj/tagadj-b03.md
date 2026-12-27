You are tags adjudicator tagadj-b03 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_i/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0706806 — Raven's Revenge — dossier `runs/shared/run_i/dossiers/tt0706806.md`; enrichment `runs/shared/run_i/dossiers/tt0706806.enrichment.md`; facts `runs/shared/run_i/facts/facts-b10-c1/tt0706806.facts.json`; tagger `runs/shared/run_i/tags/tags-b05-c1/tt0706806.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime [{'field': 'genetic', 'value': 'clandestine'}, {'field': 'medical', 'value': 'clandestine'}]; access [{'field': 'genetic', 'value': 'not_applicable'}, {'field': 'medical', 'value': 'unequal'}])
- tt0742251 — Cradle of the Deep — dossier `runs/shared/run_i/dossiers/tt0742251.md`; enrichment `runs/shared/run_i/dossiers/tt0742251.enrichment.md`; facts `runs/shared/run_i/facts/facts-b10-c1/tt0742251.facts.json`; tagger `runs/shared/run_i/tags/tags-b05-c1/tt0742251.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe SP (the specimen): action 7 SP damage{not_applicable; none} → CW,MO | not_applicable; action 13 SP damage{not_applicable; none} → JA | not_applicable)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0816711 — World War Z — dossier `runs/shared/run_i/dossiers/tt0816711.md`; enrichment `runs/shared/run_i/dossiers/tt0816711.enrichment.md`; facts `runs/shared/run_i/facts/facts-b10-c1/tt0816711.facts.json`; tagger `runs/shared/run_i/tags/tags-b05-c1/tt0816711.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 15 WD+WO create{engineering,biologic; disease} → VC | protect)
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe VC (the camouflage vaccine): action 15 WD+WO create{engineering,biologic; disease} → VC | protect)
    - `human_experimentation`: tagger no, rule yes (basis: action 13 GL use{not_applicable; none} → GL | know,protect: subject GL, consent agreed, harmed)
- tt0818418 — The Thin White Line — dossier `runs/shared/run_i/dossiers/tt0818418.md`; enrichment `runs/shared/run_i/dossiers/tt0818418.enrichment.md`; facts `runs/shared/run_i/facts/facts-b10-c1/tt0818418.facts.json`; tagger `runs/shared/run_i/tags/tags-b05-c1/tt0818418.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_experimentation`: tagger no, rule yes (basis: action 1 AN+FW use{not_applicable; none} → RY,FW,AN | know: subject RY, consent agreed, harmed; action 1 AN+FW use{not_applicable; none} → RY,FW,AN | know: subject FW, consent agreed, harmed; action 1 AN+FW use{not_applicable; none} → RY,FW,AN | know: subject AN, consent agreed, harmed)
- tt0909544 — The Very Beginning — dossier `runs/shared/run_i/dossiers/tt0909544.md`; enrichment `runs/shared/run_i/dossiers/tt0909544.enrichment.md`; facts `runs/shared/run_i/facts/facts-b11-c1/tt0909544.facts.json`; tagger `runs/shared/run_i/tags/tags-b06-c1/tt0909544.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `eugenics`: tagger no, rule yes (basis: action 16 DK argue{not_applicable; none} → KU,I2 | shape_heredity)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is the horned girl a killer by birth, or made one by cruelty')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 1 OR reject{none; appearance} → LU | not_stated (by_heredity); context social_axis minority_allegory)
    - `human_experimentation`: tagger no, rule yes (basis: action 4 PK+IN use{none; not_stated} → LU,NA | know: subject LU, consent not_stated, harmed; action 4 PK+IN use{none; not_stated} → LU,NA | know: subject NA, consent not_stated, harmed)
- tt0951357 — Devil Species — dossier `runs/shared/run_i/dossiers/tt0951357.md`; enrichment `runs/shared/run_i/dossiers/tt0951357.enrichment.md`; facts `runs/shared/run_i/facts/facts-b11-c1/tt0951357.facts.json`; tagger `runs/shared/run_i/tags/tags-b06-c1/tt0951357.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `gene_therapy`: tagger no, rule yes (basis: action 2 CA modify{biologic; appearance,behaviour} → BC | heal; action 6 RU modify{biologic; appearance,behaviour} → RU | heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 CA modify{biologic; appearance,behaviour} → BC | heal: subject BC, consent not_stated, harmed; action 6 RU modify{biologic; appearance,behaviour} → RU | heal: subject RU, consent agreed, harmed)
- tt10231326 — Lie Detector — dossier `runs/shared/run_i/dossiers/tt10231326.md`; enrichment `runs/shared/run_i/dossiers/tt10231326.enrichment.md`; facts `runs/shared/run_i/facts/facts-b11-c1/tt10231326.facts.json`; tagger `runs/shared/run_i/tags/tags-b06-c1/tt10231326.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 LI care{not_applicable; none} → RL | heal,know: subject RL, consent not_stated)
- tt10247678 — Sensation — dossier `runs/shared/run_i/dossiers/tt10247678.md`; enrichment `runs/shared/run_i/dossiers/tt10247678.enrichment.md`; facts `runs/shared/run_i/facts/facts-b11-c1/tt10247678.facts.json`; tagger `runs/shared/run_i/tags/tags-b06-c1/tt10247678.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 7 MR confine{none; ability} → AN | acquire (by_heredity))
- tt1054832 — Chapter Eleven 'Powerless' — dossier `runs/shared/run_i/dossiers/tt1054832.md`; enrichment `runs/shared/run_i/dossiers/tt1054832.enrichment.md`; facts `runs/shared/run_i/facts/facts-b12-c1/tt1054832.facts.json`; tagger `runs/shared/run_i/tags/tags-b06-c1/tt1054832.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt1065036 — Jane 113 — dossier `runs/shared/run_i/dossiers/tt1065036.md`; enrichment `runs/shared/run_i/dossiers/tt1065036.enrichment.md`; facts `runs/shared/run_i/facts/facts-b12-c1/tt1065036.facts.json`; tagger `runs/shared/run_i/tags/tags-b06-c1/tt1065036.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `eugenics`: tagger no, rule yes (basis: action 3 RO modify{not_stated; ability,disease} → NE | enhance,shape_heredity,know; action 4 RO modify{not_stated; ability,disease,lifespan} → HY,RO | enhance,shape_heredity,know; action 5 RO modify{not_stated; ability,disease,lifespan} → JA | enhance,shape_heredity,know; action 15 RO argue{not_applicable; none} → JA,ID | shape_heredity,prove)
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether being altered makes Jane one of Roberts's own')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 6 RO confine{none; ability} → NE | not_stated (by_heredity); context social_axis minority_allegory)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_i/tags_adj/tagadj-b03/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_i/tags_adj/tagadj-b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
