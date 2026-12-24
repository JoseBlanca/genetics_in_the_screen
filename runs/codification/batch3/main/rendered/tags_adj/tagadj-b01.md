You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0065842 — Mr. Superinvisible — dossier `works/dossiers/tt0065842.md`; enrichment `works/dossiers/tt0065842.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b01-c1/tt0065842.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b01-c1/tt0065842.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 PD+IN use{biologic; disease} → CZ | know: subject CZ, consent no_one, harmed)
- tt0070707 — Sleeper — dossier `works/dossiers/tt0070707.md`; enrichment `works/dossiers/tt0070707.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b01-c1/tt0070707.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b01-c1/tt0070707.tags.json`
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime clandestine; access not_applicable)
- tt0073754 — Strange New World — dossier `works/dossiers/tt0073754.md`; enrichment `works/dossiers/tt0073754.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b02-c1/tt0073754.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b01-c1/tt0073754.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `hereditary_disease`: tagger no, rule yes (basis: action 10 SU use{cloning; disease} → VI,CR | know,material)
- tt0074292 — The Cassandra Crossing — dossier `works/dossiers/tt0074292.md`; enrichment `works/dossiers/tt0074292.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b02-c1/tt0074292.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b01-c1/tt0074292.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 9 none modify{spontaneous; disease} → PL,DG | not_applicable)
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe PL (the plague strain): action 1 US create{not_stated; disease} → PL | weapon; action 5 PL damage{biologic; disease} → EK,PA,DG | not_applicable)
- tt0075035 — Panic — dossier `works/dossiers/tt0075035.md`; enrichment `works/dossiers/tt0075035.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b04-c1/tt0075035.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b02-c1/tt0075035.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 AD modify{biologic; appearance,behaviour} → GP | know: subject GP, consent no_one)
- tt0076649 — SS Hell Camp — dossier `works/dossiers/tt0076649.md`; enrichment `works/dossiers/tt0076649.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b02-c1/tt0076649.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b01-c1/tt0076649.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 KR+AD modify{not_stated; sexuality,behaviour,appearance} → BE | weapon,shape_heredity; action 6 GN argue{not_applicable; none} → KR,PR | shape_heredity,weapon)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt0077877 — The Lucifer Complex — dossier `works/dossiers/tt0077877.md`; enrichment `works/dossiers/tt0077877.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b03-c1/tt0077877.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b02-c1/tt0077877.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
- tt0079758 — Prophecy — dossier `works/dossiers/tt0079758.md`; enrichment `works/dossiers/tt0079758.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b03-c1/tt0079758.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b02-c1/tt0079758.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 12 MG prevent{none; disease} → FT | not_stated)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 ML modify{mutagenesis,evolution; appearance,disease,behaviour} → KT,CU,FB,WI,OC | not_stated; action 5 HG modify{mutagenesis; appearance,disease} → FT,MG | not_applicable; action 12 MG prevent{none; disease} → FT | not_stated; participant OC genetic_status disease_variant)
    - `evolution`: tagger no, rule yes (basis: action 1 ML modify{mutagenesis,evolution; appearance,disease,behaviour} → KT,CU,FB,WI,OC | not_stated)
- tt0080806 — Golem — dossier `works/dossiers/tt0080806.md`; enrichment `works/dossiers/tt0080806.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b03-c1/tt0080806.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b02-c1/tt0080806.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `human_enhancement`: tagger no, rule yes (basis: action 1 DC+HO create{cloning,unexplained; whole_genome,intelligence,behaviour} → PN,PO | replicate,enhance,know; action 12 HO create{unexplained; whole_genome} → GO | mastery,enhance)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 9 HO reject{none; whole_genome} → ST,RZ | not_stated (by_heredity))
    - `dna_identification`: tagger no, rule yes (basis: action 15 IN discover{molecular_test; identity,kinship} → KB,HO,PN | identify)
    - `dystopia`: tagger yes, rule no (basis: time other_world; regime clandestine; access imposed)
- tt0084726 — Star Trek II: The Wrath of Khan — dossier `works/dossiers/tt0084726.md`; enrichment `works/dossiers/tt0084726.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b04-c1/tt0084726.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b02-c1/tt0084726.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether an engineered intellect makes Khan superior')

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch3/main/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch3/main/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
