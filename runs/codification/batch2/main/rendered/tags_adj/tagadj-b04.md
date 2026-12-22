You are tags adjudicator tagadj-b04 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0631314 — Lexx "Love Grows" — dossier `works/dossiers/tt0631314.md`; enrichment `works/dossiers/tt0631314.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b07-c1/tt0631314.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b04-c1/tt0631314.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 6 RH+KA discover{molecular_test; sex,disease} → XE,KV | know,heal)
    - `predictive_testing`: tagger no, rule yes (basis: action 6 RH+KA discover{molecular_test; sex,disease} → XE,KV | know,heal)
- tt0635180 — Lois & Clark: The New Adventures of Superman "Seconds" — dossier `works/dossiers/tt0635180.md`; enrichment `works/dossiers/tt0635180.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0635180.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b04-c1/tt0635180.tags.json`
    - `nature_nurture`: tagger yes, rule no (basis: no AC-H1 entry setting two forces against each other)
- tt0649381 — Mission: Impossible "Deadly Harvest" — dossier `works/dossiers/tt0649381.md`; enrichment `works/dossiers/tt0649381.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b05-c1/tt0649381.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b03-c1/tt0649381.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt0651211 — Mork & Mindy "Mindy, Mindy, Mindy" — dossier `works/dossiers/tt0651211.md`; enrichment `works/dossiers/tt0651211.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b03-c1/tt0651211.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b02-c1/tt0651211.tags.json`
    - `nature_nurture`: tagger yes, rule no (basis: no AC-H1 entry setting two forces against each other)
    - `human_experimentation`: tagger no, rule yes (basis: action 8 EL use{not_applicable; none} → CM | know: subject CM, consent not_stated, harmed)
- tt0706330 — Space: 1999 "Mission of the Darians" — dossier `works/dossiers/tt0706330.md`; enrichment `works/dossiers/tt0706330.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b02-c1/tt0706330.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b01-c1/tt0706330.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 none modify{mutagenesis; disease,appearance} → CR | not_applicable; action 3 CR transmit{natural_reproduction; disease,appearance} → SV | not_applicable; participant SV genetic_status disease_variant; participant DW genetic_status disease_variant)
- tt0708634 — Star Trek: Deep Space Nine "The Quickening" — dossier `works/dossiers/tt0708634.md`; enrichment `works/dossiers/tt0708634.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b07-c1/tt0708634.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b04-c1/tt0708634.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 9 BA+DX modify{mutagenesis; disease} → BL,EP,VO,BA | heal,know)
    - `predictive_testing`: tagger no, rule yes (basis: action 17 BA discover{molecular_test; disease} → KV | heal,know)
    - `human_experimentation`: tagger no, rule yes (basis: action 9 BA+DX modify{mutagenesis; disease} → BL,EP,VO,BA | heal,know: subject BA, consent not_applicable, harmed)
- tt0744056 — War of the Worlds "The Pied Piper" — dossier `works/dossiers/tt0744056.md`; enrichment `works/dossiers/tt0744056.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0744056.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b03-c1/tt0744056.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 DA create{assisted_reproduction,engineering; intelligence,behaviour,appearance} → CH | enhance,shape_heredity; action 2 DA+GH raise{not_applicable; none} → CH | shape_heredity)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether genetic control makes a perfect child')
- tt0756486 — Get Ed — dossier `works/dossiers/tt0756486.md`; enrichment `works/dossiers/tt0756486.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b19-c1/tt0756486.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b12-c1/tt0756486.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 10 BE+DN confine{none; ability} → BU | acquire,know (by_heredity))
- tt0768212 — The Last Mimzy — dossier `works/dossiers/tt0768212.md`; enrichment `works/dossiers/tt0768212.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b09-c1/tt0768212.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b05-c1/tt0768212.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
- tt0805960 — Speed Grapher — dossier `works/dossiers/tt0805960.md`; enrichment `works/dossiers/tt0805960.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b20-c1/tt0805960.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b13-c1/tt0805960.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'are those born or made with the accursed factor doomed by it?')
    - `predictive_testing`: tagger no, rule yes (basis: action 22 NI+RY discover{molecular_test; ability} → SA,KA,KN | know; action 23 NI reveal{molecular_test; ability} → SA,RY,KN | inform)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 26 KM+NI confine{none; ability} → KA,RY | control,acquire (by_heredity); action 32 SU confine{none; ability} → KA | control (by_heredity))
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch2/main/tags_adj/tagadj-b04/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch2/main/tags_adj/tagadj-b04/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
