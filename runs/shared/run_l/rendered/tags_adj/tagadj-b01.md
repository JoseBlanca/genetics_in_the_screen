You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0101577 — Chimera — dossier `runs/shared/run_l/dossiers/tt0101577.md`; enrichment `runs/shared/run_l/dossiers/tt0101577.enrichment.md`; facts `runs/shared/run_l/facts/facts-b18-c1/tt0101577.facts.json`; tagger `runs/shared/run_l/tags/tags-b10-c1/tt0101577.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0112682 — The City of Lost Children — dossier `runs/shared/run_l/dossiers/tt0112682.md`; enrichment `runs/shared/run_l/dossiers/tt0112682.enrichment.md`; facts `runs/shared/run_l/facts/facts-b01-c1/tt0112682.facts.json`; tagger `runs/shared/run_l/tags/tags-b01-c1/tt0112682.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'does being made in a laboratory make one a monster, or what one does?')
    - `hereditary_disease`: tagger no, rule yes (basis: action 6 KR use{none; disease,lifespan} → CH,DE | heal; participant KR genetic_status disease_variant; participant CL genetic_status disease_variant)
    - `human_experimentation`: tagger no, rule yes (basis: action 6 KR use{none; disease,lifespan} → CH,DE | heal: subject CH, consent no_one, harmed; action 6 KR use{none; disease,lifespan} → CH,DE | heal: subject DE, consent no_one, harmed)
- tt0121974 — Airborne — dossier `runs/shared/run_l/dossiers/tt0121974.md`; enrichment `runs/shared/run_l/dossiers/tt0121974.enrichment.md`; facts `runs/shared/run_l/facts/facts-b01-c1/tt0121974.facts.json`; tagger `runs/shared/run_l/tags/tags-b01-c1/tt0121974.tags.json`
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt0156205 — Creature — dossier `runs/shared/run_l/dossiers/tt0156205.md`; enrichment `runs/shared/run_l/dossiers/tt0156205.enrichment.md`; facts `runs/shared/run_l/facts/facts-b19-c1/tt0156205.facts.json`; tagger `runs/shared/run_l/tags/tags-b11-c1/tt0156205.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 2 BI+PE create{engineering; ability,ancestry,fertility} → CR,PE | weapon,know (super-soldier))
    - `genetic_discrimination`: tagger no, rule yes (basis: action 7 PE confine{none; kinship} → CR | protect,contain (by_heredity))
    - `human_experimentation`: tagger no, rule yes (basis: action 2 BI+PE create{engineering; ability,ancestry,fertility} → CR,PE | weapon,know: subject PE, consent not_stated)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0164917 — Spriggan — dossier `runs/shared/run_l/dossiers/tt0164917.md`; enrichment `runs/shared/run_l/dossiers/tt0164917.enrichment.md`; facts `runs/shared/run_l/facts/facts-b01-c1/tt0164917.facts.json`; tagger `runs/shared/run_l/tags/tags-b01-c1/tt0164917.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt0192190 — Jonny's Golden Quest — dossier `runs/shared/run_l/dossiers/tt0192190.md`; enrichment `runs/shared/run_l/dossiers/tt0192190.enrichment.md`; facts `runs/shared/run_l/facts/facts-b01-c1/tt0192190.facts.json`; tagger `runs/shared/run_l/tags/tags-b01-c1/tt0192190.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `human_experimentation`: tagger no, rule yes (basis: action 12 ZI care{none; lifespan} → ZC | heal,mastery: subject ZC, consent not_stated)
- tt0264429 — Black Mask 2: City of Masks — dossier `runs/shared/run_l/dossiers/tt0264429.md`; enrichment `runs/shared/run_l/dossiers/tt0264429.enrichment.md`; facts `runs/shared/run_l/facts/facts-b02-c1/tt0264429.facts.json`; tagger `runs/shared/run_l/tags/tags-b01-c1/tt0264429.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 17 LA modify{mutagenesis; whole_genome} → CI | weapon; action 22 KF halt{mutagenesis; whole_genome} → BO | protect)
- tt0318627 — Resident Evil: Apocalypse — dossier `runs/shared/run_l/dossiers/tt0318627.md`; enrichment `runs/shared/run_l/dossiers/tt0318627.enrichment.md`; facts `runs/shared/run_l/facts/facts-b02-c1/tt0318627.facts.json`; tagger `runs/shared/run_l/tags/tags-b01-c1/tt0318627.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt0318913 — Teenage Mutant Ninja Turtles — dossier `runs/shared/run_l/dossiers/tt0318913.md`; enrichment `runs/shared/run_l/dossiers/tt0318913.enrichment.md`; facts `runs/shared/run_l/facts/facts-b20-c1/tt0318913.facts.json`; tagger `runs/shared/run_l/tags/tags-b12-c1/tt0318913.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 79 LH discover{molecular_test; disease} → DO,KI | know; action 102 CO+DO discover{molecular_test; disease} → MI,KX | know)
    - `predictive_testing`: tagger no, rule yes (basis: action 79 LH discover{molecular_test; disease} → DO,KI | know; action 102 CO+DO discover{molecular_test; disease} → MI,KX | know)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt0412412 — Animal — dossier `runs/shared/run_l/dossiers/tt0412412.md`; enrichment `runs/shared/run_l/dossiers/tt0412412.enrichment.md`; facts `runs/shared/run_l/facts/facts-b03-c1/tt0412412.facts.json`; tagger `runs/shared/run_l/tags/tags-b02-c1/tt0412412.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether violence is written in the genes')
    - `predictive_testing`: tagger no, rule yes (basis: action 5 TN use{molecular_test; behaviour} → VI | know)
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 TN use{not_stated; behaviour} → WO | know: subject WO, consent no_one; action 3 TN modify{not_stated; behaviour} → WO | reform,know: subject WO, consent no_one; action 17 TN use{engineering,biologic; behaviour} → GP | know: subject GP, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_l/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_l/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
