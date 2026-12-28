You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0418879 — Memory — dossier `runs/shared/run_l/dossiers/tt0418879.md`; enrichment `runs/shared/run_l/dossiers/tt0418879.enrichment.md`; facts `runs/shared/run_l/facts/facts-b03-c1/tt0418879.facts.json`; tagger `runs/shared/run_l/tags/tags-b02-c1/tt0418879.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 13 TB+DC use{natural_reproduction; ability} → RM,RL | know: subject RM, consent no_one; action 13 TB+DC use{natural_reproduction; ability} → RM,RL | know: subject RL, consent no_one)
- tt0489279 — Razortooth — dossier `runs/shared/run_l/dossiers/tt0489279.md`; enrichment `runs/shared/run_l/dossiers/tt0489279.enrichment.md`; facts `runs/shared/run_l/facts/facts-b03-c1/tt0489279.facts.json`; tagger `runs/shared/run_l/tags/tags-b02-c1/tt0489279.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt0504733 — Acapulco H.E.A.T. "Code Name: Perfect Specimen" — dossier `runs/shared/run_l/dossiers/tt0504733.md`; enrichment `runs/shared/run_l/dossiers/tt0504733.enrichment.md`; facts `runs/shared/run_l/facts/facts-b04-c1/tt0504733.facts.json`; tagger `runs/shared/run_l/tags/tags-b02-c1/tt0504733.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'the designed killing machine against Montana's soul')
    - `predictive_testing`: tagger no, rule yes (basis: action 9 HT discover{molecular_test; whole_genome,lifespan} → MO,K1 | know)
- tt0519432 — Batman Beyond "Splicers" — dossier `runs/shared/run_l/dossiers/tt0519432.md`; enrichment `runs/shared/run_l/dossiers/tt0519432.enrichment.md`; facts `runs/shared/run_l/facts/facts-b04-c1/tt0519432.facts.json`; tagger `runs/shared/run_l/tags/tags-b02-c1/tt0519432.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt0652156 — Mr. Show with Bob and David "Life Is Precious and God and the Bible" — dossier `runs/shared/run_l/dossiers/tt0652156.md`; enrichment `runs/shared/run_l/dossiers/tt0652156.enrichment.md`; facts `runs/shared/run_l/facts/facts-b04-c1/tt0652156.facts.json`; tagger `runs/shared/run_l/tags/tags-b02-c1/tt0652156.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `nature_nurture`: tagger yes, rule no (basis: no AC-H1 entry setting two forces against each other)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed (genetic))
- tt0678057 — The Pretender "A Virus Among Us" — dossier `runs/shared/run_l/dossiers/tt0678057.md`; enrichment `runs/shared/run_l/dossiers/tt0678057.enrichment.md`; facts `runs/shared/run_l/facts/facts-b05-c1/tt0678057.facts.json`; tagger `runs/shared/run_l/tags/tags-b03-c1/tt0678057.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `mutants`: tagger no, rule yes (basis: action 10 CO reveal{mutagenesis; origin,disease} → K1,JA | inform)
    - `hereditary_disease`: tagger no, rule yes (basis: action 4 GB reveal{engineering; origin,disease} → K1,JF | inform; action 6 JF halt{engineering; disease} → PJ | protect; action 9 GB+BY conceal{engineering; origin,disease} → K1 | evade,preserve; action 10 CO reveal{mutagenesis; origin,disease} → K1,JA | inform)
- tt0831887 — The Spirit — dossier `runs/shared/run_l/dossiers/tt0831887.md`; enrichment `runs/shared/run_l/dossiers/tt0831887.enrichment.md`; facts `runs/shared/run_l/facts/facts-b05-c1/tt0831887.facts.json`; tagger `runs/shared/run_l/tags/tags-b03-c1/tt0831887.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt10324122 — Secret Society of Second-Born Royals — dossier `runs/shared/run_l/dossiers/tt10324122.md`; enrichment `runs/shared/run_l/dossiers/tt10324122.enrichment.md`; facts `runs/shared/run_l/facts/facts-b05-c1/tt10324122.facts.json`; tagger `runs/shared/run_l/tags/tags-b03-c1/tt10324122.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt1043813 — Titans — dossier `runs/shared/run_l/dossiers/tt1043813.md`; enrichment `runs/shared/run_l/dossiers/tt1043813.enrichment.md`; facts `runs/shared/run_l/facts/facts-b22-c1/tt1043813.facts.json`; tagger `runs/shared/run_l/tags/tags-b14-c1/tt1043813.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 99 BER+CON discover{molecular_test; ancestry} → KMU,VIC | identify,know; action 101 CON reveal{molecular_test; ancestry} → KMU,DIC | inform)
- tt10545296 — The Hunger Games: The Ballad of Songbirds & Snakes — dossier `runs/shared/run_l/dossiers/tt10545296.md`; enrichment `runs/shared/run_l/dossiers/tt10545296.enrichment.md`; facts `runs/shared/run_l/facts/facts-b06-c1/tt10545296.facts.json`; tagger `runs/shared/run_l/tags/tags-b03-c1/tt10545296.tags.json`
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime exceptional; access not_applicable)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_l/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_l/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
