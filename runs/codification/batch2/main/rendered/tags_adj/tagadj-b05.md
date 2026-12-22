You are tags adjudicator tagadj-b05 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0816711 — World War Z — dossier `works/dossiers/tt0816711.md`; enrichment `works/dossiers/tt0816711.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b11-c1/tt0816711.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b06-c1/tt0816711.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 13 WD create{engineering; disease} → VX | protect)
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe VX (the hybridized vaccine strain): action 13 WD create{engineering; disease} → VX | protect)
    - `human_experimentation`: tagger no, rule yes (basis: action 12 GL use{not_applicable; none} → GL | know,protect,prove: subject GL, consent agreed, harmed)
- tt0826593 — Pandemic — dossier `works/dossiers/tt0826593.md`; enrichment `works/dossiers/tt0826593.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b09-c1/tt0826593.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b05-c1/tt0826593.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 7 none modify{spontaneous; disease} → VI | not_applicable)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
    - `animal_experimentation`: tagger no, rule yes (basis: action 1 AR free{biologic; disease} → TW,LS | know,weapon: subject LS, consent no_one, harmed)
- tt1008150 — CSI: Miami "Born to Kill" — dossier `works/dossiers/tt1008150.md`; enrichment `works/dossiers/tt1008150.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b09-c1/tt1008150.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b05-c1/tt1008150.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 1 RS discover{not_stated; behaviour} → LU,K1 | know: subject LU, consent not_stated)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)
- tt1136608 — District 9 — dossier `works/dossiers/tt1136608.md`; enrichment `works/dossiers/tt1136608.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b10-c1/tt1136608.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b05-c1/tt1136608.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 14 OB use{none; ability} → WI | enhance,weapon)
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime clandestine; access imposed)
- tt11580602 — Coroner "CRISPR SISTR" — dossier `works/dossiers/tt11580602.md`; enrichment `works/dossiers/tt11580602.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b13-c1/tt11580602.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b07-c1/tt11580602.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 11 JE discover{molecular_test; disease} → BR,KD | know)
- tt12327578 — Star Trek: Strange New Worlds — dossier `works/dossiers/tt12327578.md`; enrichment `works/dossiers/tt12327578.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b26-c1/tt12327578.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b19-c1/tt12327578.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 UP modify{engineering; ability,disease} → UN | enhance,preserve; action 11 HC modify{engineering; ability,disease} → HC | acquire)
    - `dna_identification`: tagger yes, rule no (basis: no molecular test of identity, ancestry or kinship)
    - `human_experimentation`: tagger no, rule yes (basis: action 38 CH+KK modify{biologic; whole_genome,ancestry} → SP | heal: subject SP, consent not_stated; action 40 CH+SP care{biologic; disease,ability} → BA,UN | heal: subject BA, consent unaware, harmed; action 46 CH modify{biologic; whole_genome,appearance,behaviour} → PI,UH,LA,CH | evade,protect: subject PI, consent not_stated, harmed; action 46 CH modify{biologic; whole_genome,appearance,behaviour} → PI,UH,LA,CH | evade,protect: subject UH, consent not_stated, harmed; action 46 CH modify{biologic; whole_genome,appearance,behaviour} → PI,UH,LA,CH | evade,protect: subject LA, consent not_stated, harmed; action 46 CH modify{biologic; whole_genome,appearance,behaviour} → PI,UH,LA,CH | evade,protect: subject CH, consent agreed, harmed)
- tt12837488 — World of Tomorrow Episode Three: The Absent Destinations of David Prime — dossier `works/dossiers/tt12837488.md`; enrichment `works/dossiers/tt12837488.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b14-c1/tt12837488.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b08-c1/tt12837488.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `human_experimentation`: tagger no, rule yes (basis: action 13 G3 use{none; whole_genome} → BK | know: subject BK, consent not_stated, harmed)
- tt1321713 — Os Mutantes: Caminhos do Coração — dossier `works/dossiers/tt1321713.md`; enrichment `works/dossiers/tt1321713.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b21-c1/tt1321713.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b14-c1/tt1321713.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'are mutants evil by what they are, or by how they are raised and what they choose')
    - `donor_conception`: tagger no, rule yes (basis: action 3 JU create{assisted_reproduction,engineering; ability} → GO,IR,AR,SU | not_stated (third-party source IR); action 3 JU create{assisted_reproduction,engineering; ability} → GO,IR,AR,SU | not_stated (third-party source AR))
- tt1408101 — Star Trek Into Darkness — dossier `works/dossiers/tt1408101.md`; enrichment `works/dossiers/tt1408101.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b11-c1/tt1408101.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b06-c1/tt1408101.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 17 MC care{biologic; ability} → KI,KH | heal: subject KI, consent no_one; action 17 MC care{biologic; ability} → KI,KH | heal: subject KH, consent not_stated)
- tt15239678 — Dune: Part Two — dossier `works/dossiers/tt15239678.md`; enrichment `works/dossiers/tt15239678.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b15-c1/tt15239678.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b08-c1/tt15239678.tags.json`
    - `dystopia`: tagger yes, rule no (basis: time other_world; regime clandestine; access not_applicable)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch2/main/tags_adj/tagadj-b05/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch2/main/tags_adj/tagadj-b05/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
