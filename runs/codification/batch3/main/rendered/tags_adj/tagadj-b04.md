You are tags adjudicator tagadj-b04 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0427392 — The Invasion — dossier `works/dossiers/tt0427392.md`; enrichment `works/dossiers/tt0427392.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b09-c1/tt0427392.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b05-c1/tt0427392.tags.json`
    - `gene_therapy`: tagger no, rule yes (basis: action 18 GA+FT care{biologic; disease,behaviour} → IN,BD,HU,VX | heal,protect)
- tt0610909 — The Beast Within — dossier `works/dossiers/tt0610909.md`; enrichment `works/dossiers/tt0610909.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b03-c1/tt0610909.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b02-c1/tt0610909.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 1 DB modify{mutagenesis; ability,behaviour} → DB | know,enhance)
    - `predictive_testing`: tagger no, rule yes (basis: action 2 CB discover{molecular_test; behaviour} → BR,ID | know)
    - `human_experimentation`: tagger no, rule yes (basis: action 1 DB modify{mutagenesis; ability,behaviour} → DB | know,enhance: subject DB, consent agreed, harmed)
- tt0681826 — Science for Sale — dossier `works/dossiers/tt0681826.md`; enrichment `works/dossiers/tt0681826.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b04-c1/tt0681826.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b02-c1/tt0681826.tags.json`
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 FL use{biologic; disease} → OL | know,heal: subject OL, consent not_stated, harmed; action 5 FL+BI use{biologic; disease} → VO | know,heal: subject VO, consent agreed, harmed)
- tt0698552 — The Gettysburg Virus — dossier `works/dossiers/tt0698552.md`; enrichment `works/dossiers/tt0698552.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b07-c1/tt0698552.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b04-c1/tt0698552.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 13 DEV care{not_applicable; none} → PARKER | heal: subject PARKER, consent not_stated)
- tt0713866 — The Chosen — dossier `works/dossiers/tt0713866.md`; enrichment `works/dossiers/tt0713866.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b02-c1/tt0713866.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b01-c1/tt0713866.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 CM reject{none; behaviour,disease} → DR | protect,shape_heredity)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 1 KE+JO+CM rule{selection; whole_genome} → MB | shape_heredity (by_heredity); action 3 CM reject{none; behaviour,disease} → DR | protect,shape_heredity (by_heredity); social_axis: disability_health)
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime exceptional; access imposed)
- tt0751528 — Send in the Clones — dossier `works/dossiers/tt0751528.md`; enrichment `works/dossiers/tt0751528.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b08-c1/tt0751528.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b04-c1/tt0751528.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 AL+CL+MA+PO create{cloning; whole_genome,identity} → XC,GC,XO,GO | replicate: subject XO, consent no_one; action 2 AL+CL+MA+PO create{cloning; whole_genome,identity} → XC,GC,XO,GO | replicate: subject GO, consent no_one)
- tt0756509 — Kyle XY — dossier `works/dossiers/tt0756509.md`; enrichment `works/dossiers/tt0756509.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b24-c1/tt0756509.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b16-c1/tt0756509.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 64 LA+MC create{cloning,engineering; intelligence,whole_genome} → CL,KY | replicate; action 68 KY+JE+FA+NI+AM+MK halt{cloning,engineering; intelligence,whole_genome} → PL,LA | protect)
    - `donor_conception`: tagger no, rule yes (basis: action 2 AB create{assisted_reproduction,unexplained; intelligence,ability} → KY,AB | enhance,bond (third-party source AB); action 7 BT create{assisted_reproduction,unexplained; intelligence,ability} → JE,SE,BT | enhance (third-party source SE); action 7 BT create{assisted_reproduction,unexplained; intelligence,ability} → JE,SE,BT | enhance (third-party source BT))
- tt0812083 — The Spider-Woman and the Fly — dossier `works/dossiers/tt0812083.md`; enrichment `works/dossiers/tt0812083.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b03-c1/tt0812083.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b02-c1/tt0812083.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `gene_therapy`: tagger no, rule yes (basis: action 3 AD modify{biologic,unexplained; ability} → JD | heal)
- tt0832421 — The Infinite Vulcan — dossier `works/dossiers/tt0832421.md`; enrichment `works/dossiers/tt0832421.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b02-c1/tt0832421.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b01-c1/tt0832421.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 K1 argue{not_applicable; none} → EA,ID | shape_heredity,control; action 8 K5 create{cloning; whole_genome} → S2,SP | replicate,control,shape_heredity; action 9 K5 argue{not_applicable; none} → KI,ID | control,shape_heredity)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is the perfect peacemaker in the specimen's inborn blend or in what he learned?')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 6 K5+PH confine{none; intelligence,behaviour,ability} → SP | acquire (by_heredity))
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0948470 — The Amazing Spider-Man — dossier `works/dossiers/tt0948470.md`; enrichment `works/dossiers/tt0948470.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b12-c1/tt0948470.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b06-c1/tt0948470.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 6 CO+PE use{engineering; ability} → MO | know: subject MO, consent no_one; action 7 CO+PE modify{engineering; ability} → MO | heal,know: subject MO, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch3/main/tags_adj/tagadj-b04/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch3/main/tags_adj/tagadj-b04/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
