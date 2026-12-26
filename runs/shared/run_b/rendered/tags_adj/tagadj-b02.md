You are tags adjudicator tagadj-b02 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_b/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (6), with the tags to decide:**
- tt11539996 — Relay — dossier `runs/shared/run_b/dossiers/tt11539996.md`; enrichment `runs/shared/run_b/dossiers/tt11539996.enrichment.md`; facts `runs/shared/run_b/facts/facts-b03-c1/tt11539996.facts.json`; tagger `runs/shared/run_b/tags/tags-b02-c1/tt11539996.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 SG+WT create{selection,engineering; ability} → WH,EA | food,enhance (selection for a population))
    - `human_enhancement`: tagger no, rule yes (basis: action 1 SG+WT create{selection,engineering; ability} → WH,EA | food,enhance)
    - `human_experimentation`: tagger no, rule yes (basis: action 8 OP use{not_applicable; none} → TT | know: subject TT, consent not_stated, harmed)
- tt2397461 — Clifford the Big Red Dog — dossier `runs/shared/run_b/dossiers/tt2397461.md`; enrichment `runs/shared/run_b/dossiers/tt2397461.enrichment.md`; facts `runs/shared/run_b/facts/facts-b03-c1/tt2397461.facts.json`; tagger `runs/shared/run_b/tags/tags-b02-c1/tt2397461.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what made Clifford big: a mutation, as Tieran claims, or Emily's love')
    - `predictive_testing`: tagger no, rule yes (basis: action 4 AL+LS use{molecular_test; appearance} → CL | know,food)
- tt27331322 — Le début du silence — dossier `runs/shared/run_b/dossiers/tt27331322.md`; enrichment `runs/shared/run_b/dossiers/tt27331322.enrichment.md`; facts `runs/shared/run_b/facts/facts-b03-c1/tt27331322.facts.json`; tagger `runs/shared/run_b/tags/tags-b02-c1/tt27331322.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what made Antoine as he is: a random mutation, not the fall his parents blame')
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 ND discover{molecular_test; disease} → KC,AN | know; action 4 ND reveal{molecular_test; disease} → MA,JU,KC | inform; participant AN genetic_status disease_variant)
    - `predictive_testing`: tagger no, rule yes (basis: action 2 ND discover{molecular_test; disease} → KC,AN | know; action 4 ND reveal{molecular_test; disease} → MA,JU,KC | inform)
- tt6290584 — My Zoe — dossier `runs/shared/run_b/dossiers/tt6290584.md`; enrichment `runs/shared/run_b/dossiers/tt6290584.enrichment.md`; facts `runs/shared/run_b/facts/facts-b03-c1/tt6290584.facts.json`; tagger `runs/shared/run_b/tags/tags-b02-c1/tt6290584.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 TH create{cloning; whole_genome,disease} → DG | replicate; participant DG genetic_status disease_variant)
    - `human_experimentation`: tagger no, rule yes (basis: action 13 TH+AT create{cloning; whole_genome} → EB,ZO,DO,IS | replicate: subject ZO, consent no_one; action 13 TH+AT create{cloning; whole_genome} → EB,ZO,DO,IS | replicate: subject DO, consent not_stated; action 15 TH create{cloning; whole_genome} → ZC,ZO,SU | replicate: subject ZO, consent no_one)
- tt6931938 — Jenny — dossier `runs/shared/run_b/dossiers/tt6931938.md`; enrichment `runs/shared/run_b/dossiers/tt6931938.enrichment.md`; facts `runs/shared/run_b/facts/facts-b03-c1/tt6931938.facts.json`; tagger `runs/shared/run_b/tags/tags-b02-c1/tt6931938.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `human_enhancement`: tagger no, rule yes (basis: action 2 JE+FA create{recombination,engineering; ability} → NV,HV,DE,PH | weapon (super-soldier))
    - `dna_identification`: tagger no, rule yes (basis: action 6 BO+MR discover{molecular_test; identity} → KV,NV | identify)
- tt7020164 — The Fatal Mission — dossier `runs/shared/run_b/dossiers/tt7020164.md`; enrichment `runs/shared/run_b/dossiers/tt7020164.enrichment.md`; facts `runs/shared/run_b/facts/facts-b08-c1/tt7020164.facts.json`; tagger `runs/shared/run_b/tags/tags-b07-c1/tt7020164.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 9 JG use{biologic; disease} → VI,MI,GE | know,weapon: subject MI, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_b/tags_adj/tagadj-b02/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_b/tags_adj/tagadj-b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
