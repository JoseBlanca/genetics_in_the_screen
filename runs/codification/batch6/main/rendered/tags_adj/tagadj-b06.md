You are tags adjudicator tagadj-b06 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt11946300 — Deep Blue Sea 3 — dossier `works/dossiers/tt11946300.md`; enrichment `works/dossiers/tt11946300.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b14-c1/tt11946300.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b07-c1/tt11946300.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt12057580 — Amityville Island — dossier `works/dossiers/tt12057580.md`; enrichment `works/dossiers/tt12057580.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b15-c1/tt12057580.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b08-c1/tt12057580.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 TY create{cloning; ability} → EM | enhance,shape_heredity; action 5 OR+TY use{not_applicable; none} → KJ,RE | shape_heredity,reproduce,control)
- tt12809988 — Sweet Tooth — dossier `works/dossiers/tt12809988.md`; enrichment `works/dossiers/tt12809988.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b33-c1/tt12809988.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b25-c1/tt12809988.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is Gus what the laboratory made, or the child of those who raised him?')
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 TH transmit{natural_reproduction; disease} → GI | not_applicable; action 6 BI+FS create{engineering; disease,ability} → CK | heal,know; action 11 ML halt{engineering; disease,whole_genome} → PM,FS,BI | contain; action 20 BE use{biologic; disease} → HY,RA | heal,know; action 30 SI use{biologic; disease} → RO,RA | heal; action 33 SI use{biologic; disease} → PE,CK | heal,know; action 45 ZH use{biologic; disease} → CD | know,material; participant GI genetic_status disease_variant; participant TH genetic_status disease_variant)
    - `gene_therapy`: tagger no, rule yes (basis: action 42 AI care{biologic; disease} → AI | heal)
    - `animal_experimentation`: tagger no, rule yes (basis: action 33 SI use{biologic; disease} → PE,CK | heal,know: subject CK, consent no_one)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime exceptional; access imposed)
- tt13323626 — The Bite — dossier `works/dossiers/tt13323626.md`; enrichment `works/dossiers/tt13323626.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b34-c1/tt13323626.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b26-c1/tt13323626.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 12 HO create{engineering; disease} → TX | heal)
    - `hereditary_disease`: tagger no, rule yes (basis: action 12 HO create{engineering; disease} → TX | heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 7 WG+SW use{not_applicable; none} → JU | know,heal: subject JU, consent not_stated; action 8 RB+LL care{not_applicable; none} → BR | heal: subject BR, consent not_stated, harmed; action 25 LL modify{contagion; disease} → LL | know: subject LL, consent agreed, harmed)
- tt13654226 — The Gorge — dossier `works/dossiers/tt13654226.md`; enrichment `works/dossiers/tt13654226.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b16-c1/tt13654226.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b08-c1/tt13654226.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
- tt14636186 — The Venture Bros.: Radiant Is the Blood of the Baboon Heart — dossier `works/dossiers/tt14636186.md`; enrichment `works/dossiers/tt14636186.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b15-c1/tt14636186.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b08-c1/tt14636186.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 12 MA modify{unexplained; ability} → DM | not_applicable (genome changed with no design))
    - `donor_conception`: tagger no, rule yes (basis: action 6 RV create{cloning,assisted_reproduction; whole_genome} → HA,DE,MA | reproduce (third-party source MA))
    - `genetic_discrimination`: tagger no, rule yes (basis: action 8 GU+DM rule{none; kinship} → MO | control (by_heredity))
- tt14759062 — Mobile Suit Gundam SEED Freedom — dossier `works/dossiers/tt14759062.md`; enrichment `works/dossiers/tt14759062.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b16-c1/tt14759062.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b08-c1/tt14759062.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 AU+DU+LM create{engineering; intelligence,ability,behaviour} → AC,LA,OR | enhance,control,shape_heredity; action 18 CO halt{selection; ability,behaviour} → DP,FO | protect (selection for a population))
    - `predictive_testing`: tagger yes, rule no (basis: no molecular test of a trait or risk, no embryo or gamete selection)
- tt14821144 — Episode #2.5 — dossier `works/dossiers/tt14821144.md`; enrichment `works/dossiers/tt14821144.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b15-c1/tt14821144.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b08-c1/tt14821144.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `predictive_testing`: tagger no, rule yes (basis: action 1 LZ discover{molecular_test; behaviour,whole_genome} → KT | know)
- tt1587807 — Mega Piranha — dossier `works/dossiers/tt1587807.md`; enrichment `works/dossiers/tt1587807.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b11-c1/tt1587807.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b06-c1/tt1587807.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `predictive_testing`: tagger no, rule yes (basis: action 6 SM+GO discover{molecular_test; identity,appearance} → PI,KG | identify,know)
    - `dna_identification`: tagger no, rule yes (basis: action 6 SM+GO discover{molecular_test; identity,appearance} → PI,KG | identify,know)
- tt1659175 — Transformers: Prime — dossier `works/dossiers/tt1659175.md`; enrichment `works/dossiers/tt1659175.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b27-c1/tt1659175.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b19-c1/tt1659175.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch6/main/tags_adj/tagadj-b06/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch6/main/tags_adj/tagadj-b06/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
