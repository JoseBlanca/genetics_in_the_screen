You are tags adjudicator tagadj-b06 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt13173144 — Resident Evil: Infinite Darkness — dossier `works/dossiers/tt13173144.md`; enrichment `works/dossiers/tt13173144.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b32-c1/tt13173144.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b24-c1/tt13173144.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt1469217 — Den of the Sleeping Demon — dossier `works/dossiers/tt1469217.md`; enrichment `works/dossiers/tt1469217.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b03-c1/tt1469217.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b02-c1/tt1469217.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt1483013 — Oblivion — dossier `works/dossiers/tt1483013.md`; enrichment `works/dossiers/tt1483013.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b12-c1/tt1483013.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b06-c1/tt1483013.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 14 TT discover{molecular_test; identity} → J49,KB | identify)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime natural_only; access not_applicable)
- tt15360764 — Mutation on Mars — dossier `works/dossiers/tt15360764.md`; enrichment `works/dossiers/tt15360764.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b16-c1/tt15360764.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b08-c1/tt15360764.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt1540486 — Love Blurts — dossier `works/dossiers/tt1540486.md`; enrichment `works/dossiers/tt1540486.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b11-c1/tt1540486.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b06-c1/tt1540486.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether genes decide who should pair and what children are worth')
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 VD discover{molecular_test; disease,whole_genome} → EM,KC | identify,acquire; action 6 PH discover{inference; disease,ancestry} → PH,KP | know)
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person)
- tt15617690 — A Cup of Coffee and New Shoes On — dossier `works/dossiers/tt15617690.md`; enrichment `works/dossiers/tt15617690.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b16-c1/tt15617690.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b08-c1/tt15617690.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 4 OP reveal{molecular_test; disease,kinship} → GZ,KN | inform)
- tt15797200 — Natural Order — dossier `works/dossiers/tt15797200.md`; enrichment `works/dossiers/tt15797200.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b16-c1/tt15797200.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b08-c1/tt15797200.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `predictive_testing`: tagger no, rule yes (basis: action 9 SM discover{molecular_test; disease} → BB,SI,KN | identify,heal)
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
- tt1663662 — Pacific Rim — dossier `works/dossiers/tt1663662.md`; enrichment `works/dossiers/tt1663662.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b12-c1/tt1663662.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b06-c1/tt1663662.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 6 NG discover{inference; origin} → KA,KO,NG | know,prove: subject NG, consent agreed, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 6 NG discover{inference; origin} → KA,KO,NG | know,prove: subject KA, consent no_one; action 8 NG+HG discover{inference; identity} → KI,KG,NG,HG | know,protect: subject KI, consent no_one)
- tt19899752 — The Fortress — dossier `works/dossiers/tt19899752.md`; enrichment `works/dossiers/tt19899752.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b33-c1/tt19899752.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b25-c1/tt19899752.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 EW+SK create{engineering; disease} → HV | heal; action 2 SK+PA create{engineering; disease} → SV | food,protect; action 6 MC discover{molecular_test; disease} → US,KU | identify; action 7 MC reveal{molecular_test; disease} → US,KU | inform; action 8 MC reject{none; disease} → US,CO | not_stated; action 24 EW create{engineering; disease} → PV | protect; participant US genetic_status disease_variant)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)
- tt2000353 — Attack of Mark's Clone — dossier `works/dossiers/tt2000353.md`; enrichment `works/dossiers/tt2000353.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b12-c1/tt2000353.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b06-c1/tt2000353.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access imposed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch4/main/tags_adj/tagadj-b06/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch4/main/tags_adj/tagadj-b06/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
