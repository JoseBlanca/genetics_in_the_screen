You are tags adjudicator tagadj-b03 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0272880 — Tekken: The Motion Picture — dossier `works/dossiers/tt0272880.md`; enrichment `works/dossiers/tt0272880.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b07-c1/tt0272880.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b04-c1/tt0272880.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 8 BO modify{engineering; disease} → JN | heal)
- tt0279441 — Out of the Unknown "Stranger in the Family" — dossier `works/dossiers/tt0279441.md`; enrichment `works/dossiers/tt0279441.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b01-c1/tt0279441.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b01-c1/tt0279441.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0347016 — In Your Hands — dossier `works/dossiers/tt0347016.md`; enrichment `works/dossiers/tt0347016.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b08-c1/tt0347016.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b05-c1/tt0347016.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 9 AN+FR prevent{none; disease} → FE,AN | not_stated)
    - `mutants`: tagger no, rule yes (basis: action 1 none modify{spontaneous; disease} → FE | not_applicable; participant FE variant_origin new_mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 DR discover{molecular_test; disease} → FE,AN,KN | know,identify; action 3 DR reveal{molecular_test; disease} → AN,FR,KN | inform; action 4 DR discover{molecular_test; disease} → AN,FR,KN | know,identify; action 5 DR reveal{molecular_test; disease} → AN,FR,KN | inform; action 9 AN+FR prevent{none; disease} → FE,AN | not_stated; participant FE genetic_status disease_variant)
- tt0393183 — The Crystal Cube — dossier `works/dossiers/tt0393183.md`; enrichment `works/dossiers/tt0393183.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b03-c1/tt0393183.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b02-c1/tt0393183.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'can genes fix a contented servant class? (Gareth revolts)')
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: class))
    - `human_experimentation`: tagger no, rule yes (basis: action 6 CO+BE use{none; behaviour,ability} → GA,AU | prove,spectacle: subject GA, consent not_stated; action 6 CO+BE use{none; behaviour,ability} → GA,AU | prove,spectacle: subject AU, consent not_stated)
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime exceptional; access imposed)
- tt0432021 — Resident Evil: Extinction — dossier `works/dossiers/tt0432021.md`; enrichment `works/dossiers/tt0432021.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b09-c1/tt0432021.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b05-c1/tt0432021.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `gene_therapy`: tagger no, rule yes (basis: action 14 IS modify{biologic; ability,appearance} → IS | heal)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt0457239 — The Fugitives — dossier `works/dossiers/tt0457239.md`; enrichment `works/dossiers/tt0457239.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b18-c1/tt0457239.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b11-c1/tt0457239.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 EG create{cloning; whole_genome} → CL,J2,JA | shape_heredity)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 2 EG confine{none; whole_genome} → CL,J2 | not_stated (by_heredity))
- tt0500271 — Blake's 7 "The Web" — dossier `works/dossiers/tt0500271.md`; enrichment `works/dossiers/tt0500271.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b02-c1/tt0500271.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b01-c1/tt0500271.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0507201 — Airwolf "X-Virus" — dossier `works/dossiers/tt0507201.md`; enrichment `works/dossiers/tt0507201.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b04-c1/tt0507201.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b03-c1/tt0507201.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 8 AC+SJ halt{engineering; disease} → LB,VI,SA | protect; action 10 AC+SJ halt{engineering; disease} → VI,CR,SA | protect)
- tt0562872 — Doctor Who (1963) "Resurrection of the Daleks" — dossier `works/dossiers/tt0562872.md`; enrichment `works/dossiers/tt0562872.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b04-c1/tt0562872.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b02-c1/tt0562872.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 7 DV argue{not_applicable; none} → LY,RE | shape_heredity,weapon)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'a duplicate made and conditioned to obey, or its own will')
- tt0592582 — The Greatest American Hero "Heaven Is in Your Genes" — dossier `works/dossiers/tt0592582.md`; enrichment `works/dossiers/tt0592582.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b03-c1/tt0592582.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b02-c1/tt0592582.tags.json`
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch2/main/tags_adj/tagadj-b03/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch2/main/tags_adj/tagadj-b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
