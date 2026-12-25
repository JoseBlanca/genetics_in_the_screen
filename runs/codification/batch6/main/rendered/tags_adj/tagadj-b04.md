You are tags adjudicator tagadj-b04 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0458290 — Star Wars: The Clone Wars — dossier `works/dossiers/tt0458290.md`; enrichment `works/dossiers/tt0458290.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b25-c1/tt0458290.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b17-c1/tt0458290.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 11 PA+JJ+BQ+OB halt{engineering; disease,ability} → BM,VD | protect)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0533431 — Go Fish — dossier `works/dossiers/tt0533431.md`; enrichment `works/dossiers/tt0533431.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b04-c1/tt0533431.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b02-c1/tt0533431.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt0568031 — Loose Ends — dossier `works/dossiers/tt0568031.md`; enrichment `works/dossiers/tt0568031.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b05-c1/tt0568031.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b03-c1/tt0568031.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal)
- tt0684950 — Eat My Cookies/Ren's Bitter Half — dossier `works/dossiers/tt0684950.md`; enrichment `works/dossiers/tt0684950.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b02-c1/tt0684950.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0684950.tags.json`
    - `gene_therapy`: tagger no, rule yes (basis: action 6 EV care{engineering; behaviour} → EV,IN | heal)
- tt0709000 — Tuvix — dossier `works/dossiers/tt0709000.md`; enrichment `works/dossiers/tt0709000.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b03-c1/tt0709000.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b02-c1/tt0709000.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 5 DO modify{engineering; whole_genome} → FL | know,heal; action 8 DO+KI modify{engineering; whole_genome} → FL | know,heal; action 14 JA modify{engineering; whole_genome} → TX,TV,NE,KE,JA | replicate,heal)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `dna_identification`: tagger no, rule yes (basis: action 2 DO discover{molecular_test; identity,whole_genome} → TX,KN | identify)
    - `gene_therapy`: tagger no, rule yes (basis: action 5 DO modify{engineering; whole_genome} → FL | know,heal; action 8 DO+KI modify{engineering; whole_genome} → FL | know,heal; action 14 JA modify{engineering; whole_genome} → TX,TV,NE,KE,JA | replicate,heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 14 JA modify{engineering; whole_genome} → TX,TV,NE,KE,JA | replicate,heal: subject JA, consent not_applicable, harmed)
- tt0713394 — Versus Chiro — dossier `works/dossiers/tt0713394.md`; enrichment `works/dossiers/tt0713394.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b08-c1/tt0713394.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b04-c1/tt0713394.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 11 MA create{cloning,unexplained; ability,whole_genome} → BL,CL | replicate,weapon (super-soldier))
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0723375 — The Tick vs. Dot and Neil's Wedding — dossier `works/dossiers/tt0723375.md`; enrichment `works/dossiers/tt0723375.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b03-c1/tt0723375.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b02-c1/tt0723375.tags.json`
    - `cloning`: tagger no, rule yes (basis: action 1 NL create{cloning; whole_genome} → DT | replicate)
- tt0760437 — Ben 10 — dossier `works/dossiers/tt0760437.md`; enrichment `works/dossiers/tt0760437.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b24-c1/tt0760437.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b16-c1/tt0760437.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 34 AN modify{engineering; whole_genome} → LE | shape_heredity,mastery; action 58 AN modify{evolution; whole_genome} → LE | shape_heredity,punish)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Kevin's son, with a mutant form like his, turns against him')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 20 VI confine{none; none} → BE | acquire,weapon (by_heredity))
    - `gene_therapy`: tagger no, rule yes (basis: action 36 GW modify{engineering; appearance} → MA | heal)
- tt0772145 — Wolverine and the X-Men — dossier `works/dossiers/tt0772145.md`; enrichment `works/dossiers/tt0772145.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b26-c1/tt0772145.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b18-c1/tt0772145.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 SI+MR use{not_stated; ability} → MU | material,shape_heredity; action 2 SI use{not_stated; ability} → JG | material,shape_heredity; action 36 SI use{not_stated; ability} → JG,CY,SI | material,shape_heredity; action 37 SI argue{not_applicable; none} → JG,CY,IDC | shape_heredity)
    - `cloning`: tagger no, rule yes (basis: action 7 PR+WX create{cloning; ability} → X2,WO | replicate,weapon)
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime clandestine; access imposed)
- tt0790746 — Savage Planet — dossier `works/dossiers/tt0790746.md`; enrichment `works/dossiers/tt0790746.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b09-c1/tt0790746.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b05-c1/tt0790746.tags.json`
    - `evolution`: tagger no, rule yes (basis: action 1 none modify{evolution,unexplained; ability,appearance,ancestry} → BE | not_applicable)
    - `human_experimentation`: tagger no, rule yes (basis: action 3 DU use{unexplained; whole_genome} → TE,AL,CN,GR,ST | acquire: subject TE, consent deceived; action 3 DU use{unexplained; whole_genome} → TE,AL,CN,GR,ST | acquire: subject AL, consent deceived; action 3 DU use{unexplained; whole_genome} → TE,AL,CN,GR,ST | acquire: subject CN, consent deceived; action 3 DU use{unexplained; whole_genome} → TE,AL,CN,GR,ST | acquire: subject GR, consent deceived; action 3 DU use{unexplained; whole_genome} → TE,AL,CN,GR,ST | acquire: subject ST, consent deceived, harmed; action 10 AL use{not_applicable; none} → CN,AL | heal,know: subject CN, consent not_stated; action 10 AL use{not_applicable; none} → CN,AL | heal,know: subject AL, consent not_applicable)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch6/main/tags_adj/tagadj-b04/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch6/main/tags_adj/tagadj-b04/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
