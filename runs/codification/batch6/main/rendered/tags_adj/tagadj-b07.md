You are tags adjudicator tagadj-b07 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt1816768 — Dog Day Afternoon — dossier `works/dossiers/tt1816768.md`; enrichment `works/dossiers/tt1816768.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b09-c1/tt1816768.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b05-c1/tt1816768.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `human_experimentation`: tagger no, rule yes (basis: action 5 JE modify{engineering; whole_genome} → OD,KI | heal: subject KI, consent no_one)
- tt1835955 — Errors of the Human Body — dossier `works/dossiers/tt1835955.md`; enrichment `works/dossiers/tt1835955.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b11-c1/tt1835955.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b06-c1/tt1835955.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 19 ME confine{none; disease,ability} → BU | contain,know (by_heredity))
    - `gene_therapy`: tagger no, rule yes (basis: action 4 RE+JA modify{engineering; ability} → AX | know,heal)
- tt18413900 — Mutant Ghost Wargirl — dossier `works/dossiers/tt18413900.md`; enrichment `works/dossiers/tt18413900.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b15-c1/tt18413900.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b08-c1/tt18413900.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `gene_therapy`: tagger no, rule yes (basis: action 10 AM care{biologic; ability} → WQ | heal)
- tt1855325 — Resident Evil: Retribution — dossier `works/dossiers/tt1855325.md`; enrichment `works/dossiers/tt1855325.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b11-c1/tt1855325.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b06-c1/tt1855325.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 14 LE+BA+LU halt{cloning,biologic; whole_genome,disease} → FA,UM,CS | protect)
- tt2034176 — Redcon-1 — dossier `works/dossiers/tt2034176.md`; enrichment `works/dossiers/tt2034176.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b13-c1/tt2034176.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b07-c1/tt2034176.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 JW+not_stated transmit{natural_reproduction; disease} → AL | not_applicable)
- tt2093255 — Dark Medicine — dossier `works/dossiers/tt2093255.md`; enrichment `works/dossiers/tt2093255.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b12-c1/tt2093255.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b06-c1/tt2093255.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 3 EU modify{contagion; whole_genome} → PE | enhance,shape_heredity)
- tt22084616 — Spider-Man: Brand New Day — dossier `works/dossiers/tt22084616.md`; enrichment `works/dossiers/tt22084616.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b16-c1/tt22084616.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b08-c1/tt22084616.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 3 BB modify{engineering; ability,behaviour} → BB | contain; action 11 PP+MJ modify{engineering; ability} → PP | contain; action 14 PP modify{engineering; ability} → JG,BB | contain,protect; action 19 PP halt{engineering; ability} → IH,PP | protect)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether an altered nature makes Peter a monster')
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
- tt2299206 — Blood Glacier — dossier `works/dossiers/tt2299206.md`; enrichment `works/dossiers/tt2299206.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b12-c1/tt2299206.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b06-c1/tt2299206.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt2384811 — Utopia — dossier `works/dossiers/tt2384811.md`; enrichment `works/dossiers/tt2384811.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b28-c1/tt2384811.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b20-c1/tt2384811.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 53 WI discover{molecular_test; fertility,ancestry} → VG,KX | know)
    - `dna_identification`: tagger no, rule yes (basis: action 20 NW conceal{molecular_test; identity} → IA,KI | control; action 53 WI discover{molecular_test; fertility,ancestry} → VG,KX | know)
- tt2500634 — Oedipus Mess — dossier `works/dossiers/tt2500634.md`; enrichment `works/dossiers/tt2500634.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b12-c1/tt2500634.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b06-c1/tt2500634.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 10 WA rule{none; kinship} → JK,BA | bond (by_heredity))

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch6/main/tags_adj/tagadj-b07/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch6/main/tags_adj/tagadj-b07/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
