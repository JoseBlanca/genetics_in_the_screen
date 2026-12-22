You are tags adjudicator tagadj-b06 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt1622894 — Murdoch Mysteries "Future Imperfect" — dossier `works/dossiers/tt1622894.md`; enrichment `works/dossiers/tt1622894.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b10-c1/tt1622894.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b06-c1/tt1622894.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is a man's worth fixed by his bloodline?')
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt1798194 — The Moon Child — dossier `works/dossiers/tt1798194.md`; enrichment `works/dossiers/tt1798194.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b10-c1/tt1798194.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b06-c1/tt1798194.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 5 DA modify{engineering; disease} → CE | heal,know)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 3 FA reject{none; disease} → RO,MO | not_stated (by_heredity); social_axis: disability_health)
    - `gene_therapy`: tagger no, rule yes (basis: action 5 DA modify{engineering; disease} → CE | heal,know)
- tt18412256 — Alien: Romulus — dossier `works/dossiers/tt18412256.md`; enrichment `works/dossiers/tt18412256.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b15-c1/tt18412256.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b08-c1/tt18412256.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `human_experimentation`: tagger no, rule yes (basis: action 15 KA modify{biologic; whole_genome} → KA,BB | heal: subject BB, consent no_one, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 4 RO+SC modify{biologic; whole_genome} → RT | know: subject RT, consent no_one, harmed)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime clandestine; access not_applicable)
- tt1972022 — Leyla ile Mecnun "Clone Wars" — dossier `works/dossiers/tt1972022.md`; enrichment `works/dossiers/tt1972022.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b10-c1/tt1972022.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b06-c1/tt1972022.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 4 PF create{cloning,unexplained; behaviour,whole_genome} → MC,ME,AF | replicate,shape_heredity,weapon)
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 11 ME reject{none; identity} → LC | not_stated (by_heredity))
    - `human_experimentation`: tagger no, rule yes (basis: action 3 PF create{cloning; whole_genome} → IC,IS | know,replicate: subject IS, consent not_stated)
- tt2166226 — A Brand New You — dossier `works/dossiers/tt2166226.md`; enrichment `works/dossiers/tt2166226.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b11-c1/tt2166226.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b06-c1/tt2166226.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 6 MU+SA create{cloning,assisted_reproduction; whole_genome} → VC,VI,LA | replicate: subject VI, consent no_one)
- tt2177461 — A Discovery of Witches — dossier `works/dossiers/tt2177461.md`; enrichment `works/dossiers/tt2177461.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b23-c1/tt2177461.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b16-c1/tt2177461.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'does tainted blood make a killer?')
    - `predictive_testing`: tagger no, rule yes (basis: action 9 MA+MI discover{molecular_test; ancestry,ability} → WR,KD | know; action 11 MA+MI discover{molecular_test; fertility} → MC,KD | know; action 12 MA reveal{molecular_test; ancestry,ability} → DI,KD | inform; action 13 MA+MI discover{molecular_test; ability,ancestry} → DI,KW | know; action 15 MA reveal{molecular_test; ability,ancestry} → DI,KW | inform; action 26 CH+MI discover{molecular_test; disease} → MA,JA,YS,RA,KB | know,heal; action 27 MI reveal{molecular_test; disease} → MA,KB | inform; action 36 MI+CH+MA discover{molecular_test; ancestry,disease,fertility,ability} → DI,MA,KD | know; action 37 MI+CH+MA reveal{molecular_test; ancestry,disease,fertility,ability} → DI,KD | inform; action 38 DI reveal{molecular_test; ancestry,fertility,ability} → CO,KD | inform,prove)
    - `dna_identification`: tagger no, rule yes (basis: action 9 MA+MI discover{molecular_test; ancestry,ability} → WR,KD | know; action 12 MA reveal{molecular_test; ancestry,ability} → DI,KD | inform; action 13 MA+MI discover{molecular_test; ability,ancestry} → DI,KW | know; action 15 MA reveal{molecular_test; ability,ancestry} → DI,KW | inform; action 24 MA reveal{molecular_test; ancestry,identity} → ST,KC | inform; action 36 MI+CH+MA discover{molecular_test; ancestry,disease,fertility,ability} → DI,MA,KD | know; action 37 MI+CH+MA reveal{molecular_test; ancestry,disease,fertility,ability} → DI,KD | inform; action 38 DI reveal{molecular_test; ancestry,fertility,ability} → CO,KD | inform,prove)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt2282917 — Platinum Data — dossier `works/dossiers/tt2282917.md`; enrichment `works/dossiers/tt2282917.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b11-c1/tt2282917.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b06-c1/tt2282917.tags.json`
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)
- tt22881862 — NCIS: Los Angeles "Survival of the Fittest" — dossier `works/dossiers/tt22881862.md`; enrichment `works/dossiers/tt22881862.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b14-c1/tt22881862.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b08-c1/tt22881862.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is a person with a genetic defect no more than the defect?')
    - `predictive_testing`: tagger no, rule yes (basis: action 7 DR discover{molecular_test; disease} → HN,KV | identify,heal)
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: disability_health))
- tt28541577 — Sardar 2 — dossier `works/dossiers/tt28541577.md`; enrichment `works/dossiers/tt28541577.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b15-c1/tt28541577.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b08-c1/tt28541577.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 10 FA discover{molecular_test; ability} → KR,SP | know)
- tt29899148 — Jurassic World: Chaos Theory — dossier `works/dossiers/tt29899148.md`; enrichment `works/dossiers/tt29899148.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b27-c1/tt29899148.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b20-c1/tt29899148.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 4 SA+BX damage{not_applicable; none} → CR | enhance)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch2/main/tags_adj/tagadj-b06/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch2/main/tags_adj/tagadj-b06/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
